"""Page diagnostics of a built edition: the pages each chapter takes, the room a page has left,
the paragraph tails that would give up a line, and five of the layout rules, read before a layout
ticket.

    page_diagnostics.py ledger PDF [--baseline TSV]
        one row per chapter; against a baseline, what changed
    page_diagnostics.py slack PDF LEDGER [--each] [CHAPTER...]
        free body lines on a chapter's last page
    page_diagnostics.py tails PDF FIRST LAST [MOST]
        each page's free lines and its short paragraph tails
    page_diagnostics.py check PDF
        the five rules, one line each
    page_diagnostics.py all PDF
        the ledger and the five rules in one invocation

The five rules are written once, as the functions below that tests/test_layout.py also calls on
its own build, with the document facts (FACTS) and the declarations (DECLARED) named here, which
tests/edition.py evaluates with its own. `check` applies them to a PDF already built: it compiles
no PDF, though its evaluation of the book's facts lays the book out once, so the manuscript and the
inputs must be those the PDF was built from. It is not a substitute for the test, which holds more
rules than these five.

`row N` is the ledger's row: the practice chapters, the closing and the appendices count. It is
not the printed chapter number.

Every invocation evaluates the book at most once and reads the PDF at most once for its page
boxes and once for its text. Every layout number comes from the module that `--style` names,
`publication/layout/style.typ` by default; the manuscript is `--main`, `book/main.typ`; the
repository root is `--root`, the module's own repository. `--input NAME=VALUE` passes what the
build received. A tool that fails stops the report with the tool's own message.

The PDF read has limits that the rules inherit: a line is one PDF line, and a page's body is every
line after the running head with a final all-digit line (the page number) dropped. A two-line
running head therefore counts as one more body line than it is.
"""

import argparse
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from itertools import pairwise
from pathlib import Path

NS = {"pdf": "http://www.w3.org/1999/xhtml"}
# The Han characters the rules count as ideographs: the CJK Unified Ideographs block.
IDEOGRAPHS = "\u4e00-\u9fff"
# Where an element is set: its page, and its place on that page in pt from the top-left corner.
PLACE = (
    "(page:it.location().page(), x:it.location().position().x.pt(),"
    " y:it.location().position().y.pt())"
)

# The document facts the rules and the reports read, by name, from one evaluation of the book.
FACTS = {
    "chapter pages": "query(<chapter-navigation>).map(it => it.location().page())",
    # The pages that stand outside every chapter: a part's title page and the colophon.
    "own pages": "(query(<part-opening>) + query(<colophon>)).map(it => it.location().page())",
    "raws": "query(raw).map(it => (text:it.text, lang:it.lang, block:it.block,"
    " page:it.location().page()))",
    # Whatever stands at the top of a page when a page opens with it; the highest is the body's top.
    "breaks": "(query(heading) + query(figure) + query(raw.where(block: true))"
    f" + query(table) + query(<closing-block>) + query(<card-title>)).map(it => {PLACE})",
    # The blocks that move to the next page whole when they do not fit, with the paragraph that
    # introduces them.
    "blocks": "(query(table) + query(<sample-box>) + query(<card>) + query(<lead-in>))"
    f".map(it => {PLACE})",
    **{f"block {end}s": f"query(<block-{end}>).map(it => {PLACE})" for end in ("start", "end")},
}

# What the layout declares for the rules, by name: lengths in pt, the justification's opening in em.
DECLARED = {
    "body size": "body-size.pt()",
    "body line": "body-line.pt()",
    # The farthest one line of a block is set below the one above it: a body line and one unit of
    # space, which a sample box's looser leading takes.
    "line bound": "(body-line + space).pt()",
    # The most a page is left short by a block that moved whole.
    "whole allowance": "whole-allowance.pt()",
    "split least": "split-least.pt()",
    "open most": "open-most.em",
    "closing marks": "closing-marks",
    "opening marks": "opening-marks",
}
QUIET = {
    "stdin": subprocess.DEVNULL,
    "capture_output": True,
    "text": True,
}


def typst_dictionary(entries):
    """A Typst dictionary of named expressions, each under its name."""
    return "(" + ", ".join(f"{json.dumps(name)}: {value}" for name, value in entries.items()) + ")"


def run(*command, cwd=None):
    """A tool's output; a failing tool stops the report with its name and its own message."""
    try:
        return subprocess.run(command, cwd=cwd, check=True, **QUIET).stdout
    except subprocess.CalledProcessError as failed:
        message = (failed.stderr or "").strip().splitlines()
        raise SystemExit(
            f"page_diagnostics: {command[0]} failed (exit {failed.returncode})"
            + (":\n" + "\n".join(message[-12:]) if message else "")
        ) from None


class Book:
    """One edition as a run reports it, and what the run has read of it so far."""

    def __init__(self, root, main, style, inputs, pdf):
        self.root = Path(root).resolve()
        self.main = main
        self.style = style
        self.inputs = inputs
        self.pdf = pdf if pdf is None else Path(pdf).resolve()
        self._declarations = None
        self._facts = None
        self._feet = None
        self._pages = None
        self._text = None

    # --- the two source reads

    def evaluate(self, expression, within=None):
        command = ["typst", "eval", "--root", str(self.root)]
        for name, value in self.inputs:
            command += ["--input", f"{name}={value}"]
        if within:
            command += ["--in", str(self.root / within)]
        return json.loads(run(*command, expression, cwd=self.root))

    def declarations(self):
        """The layout's declared lengths and marks: from the book's own evaluation when it ran, else
        alone, without laying the book out."""
        if self._declarations is None and self._facts is not None:
            self._declarations = self._facts["declared"]
        if self._declarations is None:
            expression = typst_dictionary(DECLARED)
            self._declarations = self.evaluate(
                '{ import "/' + self.style + '": *; ' + expression + " }"
            )
        return self._declarations

    def facts(self):
        """Every document fact the reports read, from one evaluation and one layout of the book."""
        if self._facts is None:
            expression = typst_dictionary({**FACTS, "declared": typst_dictionary(DECLARED)})
            self._facts = self.evaluate(
                '{ import "/' + self.style + '": *; ' + expression + " }", within=self.main
            )
        return self._facts

    # --- the PDF reads

    def pages(self):
        """Every page of the PDF, as `pdftotext -bbox-layout` gives it."""
        if self._pages is None:
            self._pages = ET.fromstring(
                run("pdftotext", "-bbox-layout", str(self.pdf), "-")
            ).findall(".//pdf:page", NS)
        return self._pages

    def text(self):
        """The PDF's text, one string per page, as `pdftotext -layout` reads it."""
        if self._text is None:
            self._text = run("pdftotext", "-layout", str(self.pdf), "-").split("\f")
        return self._text

    def page_total(self):
        """The PDF's page count, from its text read, and the boxes' own count beside it: the two
        disagree when a read is short, and every row after a short read is shifted."""
        text = self.text()
        total = len(text) - 1 if not text[-1].strip() else len(text)
        boxes = len(self.pages())
        if total != boxes:
            raise SystemExit(
                f"page_diagnostics: {self.pdf} reads {boxes} page boxes and {total} pages of text;"
                " the reads disagree and the rows below them would be shifted"
            )
        return total

    def text_lines(self, number):
        """One page's text lines as `pdftotext -layout` prints them: head and number dropped."""
        lines = [line for line in self.text()[number - 1].splitlines() if line.strip()]
        if lines and lines[-1].strip().isdigit():
            lines = lines[:-1]
        return lines[1:] if lines else lines

    def feet(self):
        """The lowest body line's bottom on each page with one, computed once: one invocation
        reads the page boxes once, however many pages and chapters it reports."""
        if self._feet is None:
            self._feet = feet_of(self.pages())
        return self._feet


# --- one page of the PDF, as `pdftotext -bbox-layout` gives it


def bbox_lines(page):
    """One page's lines, top to bottom, as (text, left, top, bottom)."""
    return sorted(
        (
            (
                "".join(word.text or "" for word in line.findall("pdf:word", NS)),
                float(line.get("xMin")),
                float(line.get("yMin")),
                float(line.get("yMax")),
            )
            for line in page.findall(".//pdf:line", NS)
        ),
        key=lambda item: item[2],
    )


def page_lines(pages):
    """Every line of the pages as (page, text, left, top), the first page numbered 1."""
    return [
        (number, text, left, top)
        for number, page in enumerate(pages, 1)
        for text, left, top, _ in bbox_lines(page)
    ]


def body_lines(page):
    """One page's body as (text, top, bottom): lines after the running head, number dropped."""
    lines = [line for line in bbox_lines(page) if line[0].strip()]
    if lines and lines[-1][0].strip().isdigit():
        lines = lines[:-1]
    return [(text, top, bottom) for text, _, top, bottom in lines[1:]]


def feet_of(pages):
    """The bottom of the lowest body line on each page that has one, by page number."""
    return {
        number: max(bottom for _, _, bottom in body)
        for number, page in enumerate(pages, 1)
        if (body := body_lines(page))
    }


def foot(feet, page):
    """One page's lowest body line from feet_of's map, refusing a page that has none by name: a
    figure measured from it would be meaningless, and the retired scripts answered 0 or a
    traceback."""
    if page not in feet:
        raise SystemExit(f"page_diagnostics: page {page} has no body line, so it has no foot")
    return feet[page]


def lowest(feet):
    """The lowest body line on any page, which is the body's bottom edge."""
    if not feet:
        raise SystemExit("page_diagnostics: no page has a body line")
    return max(feet.values())


def normalized(line):
    return re.sub(r"\s+", " ", line).strip()


# --- the five rules: each returns what breaks it, and nothing when the edition holds it


def alone(lines, declared):
    """Lines that hold one Han character alone, with any closing marks, set directly under a line
    that starts at the same left edge: a paragraph, table cell or sample box wrapped to leave it
    there. A cell that holds one character has no such line above it. A line that begins with an
    opening mark hangs that mark's blank half, at most half an em, past the edge. `lines` as
    page_lines."""
    bound = declared["line bound"]
    single = re.compile(f"[{IDEOGRAPHS}][{re.escape(declared['closing marks'])}]*")
    opening = tuple(declared["opening marks"])

    def same_edge(text, x, left):
        hang = declared["body size"] / 2 if text.startswith(opening) else 0
        return left - hang - 1 < x < left + 1

    return sorted(
        (page, text)
        for page, text, left, top in lines
        if single.fullmatch(text)
        and any(
            other == page and same_edge(above, x, left) and 0 < top - y <= bound
            for other, above, x, y in lines
        )
    )


def opened(pages, declared):
    """Justified lines that open the space between two Chinese characters of the body text past the
    declared bound, past which a line reads as letter-spaced. Each ideograph is one em wide, so a
    run of them gives the opening by its width, and two words that meet at ideographs give it by
    their gap. Body text is told by its size; code keeps its spaces."""
    size = declared["body size"]
    ideographs = re.compile(f"[{IDEOGRAPHS}]+")
    # The class is the book's punctuation, quotation marks included, as the printed line gives it.
    setting_marks = re.compile(f"[{IDEOGRAPHS}\u3000-\u303f\uff00-\uffef\u201c\u201d\u2018\u2019]+")
    found = []
    for number, page in enumerate(pages, 1):
        for line in page.findall(".//pdf:line", NS):
            words = [
                (float(word.get("xMin")), float(word.get("xMax")), word.text or "")
                if abs(float(word.get("yMax")) - float(word.get("yMin")) - size) < 0.1
                else (0, 0, "")
                for word in line.findall("pdf:word", NS)
            ]
            # A word of ideographs and Chinese punctuation is set one em per character, or less
            # where punctuation is compressed, so its width bounds the opening from below. A word
            # is measured once it holds more than one ideograph, in one run or in several.
            gaps = [
                (end - start - size) / (len(text) - 1) - size
                for start, end, text in words
                if setting_marks.fullmatch(text)
                and sum(len(run) for run in ideographs.findall(text)) > 1
            ]
            gaps += [
                following - before
                for (_, before, text), (following, _, other) in pairwise(words)
                if ideographs.match(other) and ideographs.match(text[-1:])
            ]
            if gaps and max(gaps) > declared["open most"] * size:
                found.append((number, "".join(word[-1] for word in words)[:24]))
    return found


def least_lines(declared):
    """The least part a split block keeps on each page, in printed lines."""
    return round(declared["split least"] / declared["line bound"] + 0.5)


def split_code(raws, text, declared):
    """Code blocks split across two pages: those with fewer printed lines than the least part on
    either page, as (page, lines above, lines below), and those parted inside a command, as (page,
    the command's line on the first page). `text` is the PDF's text, one string per page. A
    block's lines are found in order where the printed line starts them, since an output line may
    wrap: from its first line, looked for after the last line of the block before it on that
    page, to the end of its first page's body, and from the top of the next body to its last line.
    A page's body is its non-empty lines after the running head, with a final all-digit page
    number dropped."""
    least = least_lines(declared)
    pages = [[normalized(line) for line in page.splitlines()] for page in text]
    bodies = []
    for page in pages:
        lines = [index for index, line in enumerate(page) if line]
        bodies.append(lines[1:-1] if lines and page[lines[-1]].strip().isdigit() else lines[1:])

    def starts(want, printed):
        return want.startswith(printed)

    def seek(body, first, want, lines):
        return next((i for i in body if i >= first and starts(want, lines[i])), None)

    thin, parted = [], []
    seen = {}
    for raw in raws:
        if not raw["block"]:
            continue
        wanted = [normalized(line) for line in raw["text"].split("\n") if line.strip()]
        page = raw["page"]
        start = pages[page - 1]
        first = seek(bodies[page - 1], seen.get(page - 1, 0), wanted[0], start)
        if first is None:
            continue
        # The block is whole on its first page when its lines follow in order among its body
        # lines. A line is not looked for from a fixed place below the first: a heredoc's first
        # line names its closing word too, and the printed page sets blank lines between the
        # code's lines. A block starts after the last line of the block before it on its page,
        # so an earlier block opening alike is not its anchor.
        at, left = first, wanted[1:]
        for number, want in enumerate(left):
            found = seek(bodies[page - 1], at + 1, want, start)
            if found is None:
                left = left[number:]
                break
            at = found
        seen[page - 1] = at + 1
        if not left:
            continue
        # A split block goes on among the next page's body lines, where the lines left follow in
        # order; the last of them is the block's last line.
        if page == len(pages):
            continue
        after = pages[page]
        last = None
        for want in left:
            last = seek(bodies[page], 0 if last is None else last + 1, want, after)
            if last is None:
                break
        if last is None:
            continue
        # A last line that wraps continues on the lines below it, set further in.
        kept = text[page].splitlines()
        while (
            last + 1 < len(kept)
            and kept[last + 1].startswith("  ")
            and not kept[last + 1].strip().isdigit()
        ):
            last += 1
        seen[page] = last + 1
        above = len([index for index in bodies[page - 1] if index >= first])
        below = len([index for index in bodies[page] if index <= last])
        if min(above, below) < least:
            thin.append((page, above, below))
        # A block parts inside a command: the last line on its first page ends in a continuation
        # (\), which leaves the rest of that command on the next page.
        at, foot = first, ""
        for command in filter(str.strip, raw["text"].split("\n")):
            found = seek(bodies[page - 1], at, normalized(command), start)
            if found is None:
                break
            at, foot = found + 1, command
        if foot.rstrip().endswith("\\"):
            parted.append((page, foot.strip()))
    return thin, parted


def body_top(facts):
    """The body's top edge: the highest place a heading, figure, table or block is set."""
    return min(item["y"] for item in facts["breaks"])


def opening_blocks(facts):
    """The pages that a table, sample box, card or introducing paragraph opens."""
    top = body_top(facts)
    return {block["page"] for block in facts["blocks"] if block["y"] - top < 1}


def short_pages(facts, feet, declared):
    """Pages left short before a page that a block opens, by more than the layout declares for a
    block that moved whole, as {page: pt left}. A short table, sample box or card moves to the next
    page whole, and a tall one continues there; a paragraph that introduces a block moves with it.
    The rule holds no number of its own. A chapter never opens with such a block."""
    bottom = lowest(feet)
    return {
        number - 1: bottom - feet[number - 1]
        for number in sorted(opening_blocks(facts))
        if number - 1 in feet and bottom - feet[number - 1] > declared["whole allowance"]
    }


def split_blocks(facts, feet, declared):
    """Marked blocks that continue on the next page with a part below the declared least, as (page,
    pt): from the start mark to the lowest body line of its page, and from the top of the next page
    to the end mark."""
    top = body_top(facts)
    return sorted(
        (start["page"], round(part))
        for start, end in zip(facts["block starts"], facts["block ends"], strict=True)
        if start["page"] != end["page"]
        for part in (foot(feet, start["page"]) - start["y"], end["y"] - top)
        if part < declared["split least"]
    )


def ledger_rows(book):
    """One row per chapter: its ledger number, its title as the page opens, its first and last
    page, its pages and the body lines on its last page. A chapter ends before the next chapter,
    part title page or colophon begins, so those pages count in no row."""
    facts = book.facts()
    marks = facts["chapter pages"]
    if not marks:
        raise SystemExit(
            f"page_diagnostics: {book.main} has no <chapter-navigation> mark, so no ledger row"
        )
    total = book.page_total()
    starts = sorted({*marks, *facts["own pages"]})
    rows = []
    for index, first in enumerate(marks):
        last = next((start for start in starts if start > first), total + 1) - 1
        opening = book.text_lines(first)
        name = (opening[0].strip() if opening else "?")[:16]
        rows.append((index + 1, name, first, last, last - first + 1, len(book.text_lines(last))))
    return total, rows


def read_rows(path):
    """A ledger file's rows, every one checked to be a ledger row and a bad one refused by name: a
    row read wrongly would be reported as a change in pages."""
    rows = []
    for number, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        if not (line and line[0].isdigit()):
            continue
        cells = line.split("\t")
        if len(cells) != 6 or not all(cells[at].isdigit() for at in (0, 2, 3, 4, 5)):
            raise SystemExit(
                f"page_diagnostics: {path} line {number} is not a ledger row"
                " (row, name, first, last, pages, lines)"
            )
        rows.append(cells)
    return rows


def report_ledger(book, baseline):
    total, rows = ledger_rows(book)
    print(f"total pages {total}")
    if baseline is None:
        for row in rows:
            print("\t".join(str(cell) for cell in row))
        return
    known = {cells[0]: cells for cells in read_rows(baseline)}
    for row in rows:
        before = known.get(str(row[0]))
        if before and before[1] != row[1]:
            # A row is found by its number; after a chapter moves, that number names another.
            raise SystemExit(
                f"page_diagnostics: {baseline} row {row[0]} is {before[1]}, which this build sets"
                f" as {row[1]}; save a new baseline after chapters move"
            )
        if before and (int(before[4]) != row[4] or int(before[5]) != row[5]):
            print(
                f"  row {row[0]} {row[1]}: pages {before[4]} -> {row[4]},"
                f" last-page lines {before[5]} -> {row[5]} (p. {row[2]}-{row[3]})"
            )


def report_slack(book, ledger, each, wanted):
    """Free body lines on each chosen chapter's last page, against the lowest line on any page.
    A chapter is numbered by the ledger row's own number, not by its place in the file: a
    baseline holds only the rows whose pages changed, and counting those would renumber every
    chapter after a missing one."""
    book.page_total()
    step = book.declarations()["body line"]
    rows = [(int(cells[0]), int(cells[2]), int(cells[3])) for cells in read_rows(ledger)]
    feet = book.feet()
    floor = lowest(feet)
    for chapter, first, last in rows:
        if wanted and chapter not in wanted:
            continue
        if each:
            for number in range(first, last + 1):
                body = body_lines(book.pages()[number - 1])
                print(
                    f"  p.{number}\tfree {(floor - foot(feet, number)) / step:.1f} lines"
                    f"\tlast line: {body[-1][0][:28] if body else ''}"
                )
        body = body_lines(book.pages()[last - 1])
        print(
            f"ch#{chapter}\tp.{first}-{last}\tfree {(floor - foot(feet, last)) / step:.1f} lines"
            f"\tlast line: {body[-1][0][:28] if body else ''}"
        )
    print(f"body line {step} pt; text bottom {floor:.1f}")


def report_tails(book, first, last, most):
    """Each page's free lines and every multi-line paragraph whose last line is short: removing more
    characters than that line holds gives the paragraph up a line."""
    step = book.declarations()["body line"]
    total = book.page_total()
    if not 1 <= first <= last <= total:
        raise SystemExit(f"page_diagnostics: pages {first}-{last} are not within 1-{total}")
    floor = lowest(book.feet())
    for number in range(first, last + 1):
        body = body_lines(book.pages()[number - 1])
        print(
            f"p.{number}: {len(body)} lines, free {(floor - foot(book.feet(), number)) / step:.1f}"
        )
        start = 0
        for index, (text, top, _) in enumerate(body):
            ends = index + 1 == len(body) or body[index + 1][1] - top > step * 1.15
            if not ends:
                continue
            size, start = index - start + 1, index + 1
            if size > 1 and len(text) <= most:
                print(
                    f"   {len(text):2d} chars ends a paragraph of {size} lines:"
                    f" …{body[index - 1][0][-14:]} / {text}"
                )


def report_check(book):
    """The five rules, one line each, on the PDF already built. Not a substitute for the test."""
    book.page_total()
    facts, declared, pages = book.facts(), book.declarations(), book.pages()
    print("alone:", alone(page_lines(pages), declared))
    print("opened:", opened(pages, declared))
    thin, parted = split_code(facts["raws"], book.text(), declared)
    print("thin:", thin, "parted:", parted, "least", least_lines(declared))
    if not facts["breaks"]:
        raise SystemExit(
            "page_diagnostics: the evaluation marks no heading, figure, table or block, so the"
            " body's top edge is unknown"
        )
    print(
        "split blocks:",
        split_blocks(facts, book.feet(), declared),
        "least",
        round(declared["split least"]),
        "pt",
    )
    short = short_pages(facts, book.feet(), declared)
    lines = {page: round(left / declared["body line"], 1) for page, left in short.items()}
    print("short pages (free lines):", lines, "allowed", round(declared["whole allowance"]), "pt")


def typst_input(text):
    """One `--input NAME=VALUE`, as Typst takes it."""
    name, equals, value = text.partition("=")
    if not (name and equals):
        raise argparse.ArgumentTypeError(f"{text!r} is not NAME=VALUE")
    return (name, value)


def main(argv=None):
    # A global option may stand before or after the command: the same declaration serves both, with
    # no default, and the defaults are filled after parsing, so a value given before the command
    # survives the subcommand's own parse.
    shared = argparse.ArgumentParser(add_help=False)
    shared.add_argument(
        "--root",
        default=argparse.SUPPRESS,
        help="the repository root (default: this module's repository)",
    )
    shared.add_argument(
        "--main",
        default=argparse.SUPPRESS,
        help="the manuscript the book is built from (book/main.typ)",
    )
    shared.add_argument(
        "--style",
        default=argparse.SUPPRESS,
        help="the module declaring the layout (publication/layout/style.typ)",
    )
    shared.add_argument(
        "--input",
        action="append",
        type=typst_input,
        default=argparse.SUPPRESS,
        metavar="NAME=VALUE",
        help="a Typst input, as the build received it",
    )
    parser = argparse.ArgumentParser(
        prog="page_diagnostics.py",
        description="The pages of a built edition: chapter pages, free lines, tails, layout rules.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        parents=[shared],
    )
    commands = parser.add_subparsers(dest="command", required=True)

    ledger = commands.add_parser(
        "ledger",
        parents=[shared],
        help="one row per chapter, or only what a baseline's pages changed",
    )
    ledger.add_argument("pdf")
    ledger.add_argument("--baseline", default=None)

    slack = commands.add_parser(
        "slack", parents=[shared], help="free body lines on a chapter's last page"
    )
    slack.add_argument("pdf")
    slack.add_argument("ledger")
    slack.add_argument("--each", action="store_true")
    slack.add_argument("chapters", nargs="*", type=int)

    tails = commands.add_parser(
        "tails",
        parents=[shared],
        help="a page range's free lines and short paragraph tails",
    )
    tails.add_argument("pdf")
    tails.add_argument("first", type=int)
    tails.add_argument("last", type=int)
    tails.add_argument("most", nargs="?", type=int, default=14)

    check = commands.add_parser("check", parents=[shared], help="five layout rules, one line each")
    check.add_argument("pdf")

    everything = commands.add_parser(
        "all", parents=[shared], help="the ledger and the five rules in one invocation"
    )
    everything.add_argument("pdf")

    options = parser.parse_args(argv)
    for name, value in (
        ("root", None),
        ("main", "book/main.typ"),
        ("style", "publication/layout/style.typ"),
        ("input", []),
    ):
        if not hasattr(options, name):
            setattr(options, name, value)
    named = [options.pdf, getattr(options, "baseline", None), getattr(options, "ledger", None)]
    for path in filter(None, named):
        if not Path(path).is_file():
            parser.error(f"{path} is not a file")
    root = options.root or Path(__file__).resolve().parents[2]
    book = Book(root, options.main, options.style, options.input, options.pdf)

    if options.command == "ledger":
        report_ledger(book, options.baseline)
    elif options.command == "slack":
        report_slack(book, options.ledger, options.each, set(options.chapters))
    elif options.command == "tails":
        report_tails(book, options.first, options.last, options.most)
    elif options.command == "check":
        report_check(book)
    else:
        report_ledger(book, None)
        report_check(book)


if __name__ == "__main__":
    sys.exit(main())
