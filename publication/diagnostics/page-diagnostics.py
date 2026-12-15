"""Page diagnostics of a built edition: the pages each chapter takes, the room a page has left,
the paragraph tails that would give up a line, and five of the layout rules, read before a layout
ticket. Not a substitute for tests/test_layout.py.

    page-diagnostics.py ledger PDF [--baseline TSV]
        one row per chapter; against a baseline, what changed
    page-diagnostics.py slack PDF LEDGER [--each] [CHAPTER...]
        free body lines on a chapter's last page
    page-diagnostics.py tails PDF FIRST LAST [MOST]
        each page's free lines and its short paragraph tails
    page-diagnostics.py check PDF
        the five rules, one line each
    page-diagnostics.py all PDF
        the ledger and the five rules in one invocation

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
IDEOGRAPHS = "一-鿿"
QUIET = {
    "stdin": subprocess.DEVNULL,
    "capture_output": True,
    "text": True,
}


def run(*command, cwd=None):
    """A tool's output; a failing tool stops the report with its name and its own message."""
    try:
        return subprocess.run(command, cwd=cwd, check=True, **QUIET).stdout
    except subprocess.CalledProcessError as failed:
        message = (failed.stderr or "").strip().splitlines()
        raise SystemExit(
            f"page-diagnostics: {command[0]} failed (exit {failed.returncode})"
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

    DECLARED = (
        "line: body-line.pt(), bound: (body-line + space).pt(), space: space.pt(),"
        " closing: closing-marks, size: body-size.pt(), open: open-most.em,"
        " split: split-least.pt(), whole: whole-allowance.pt()"
    )

    def declarations(self):
        """The layout's declared lengths and marks: from the book's own evaluation when it ran, else
        alone, without laying the book out."""
        if self._declarations is None and self._facts is not None:
            self._declarations = self._facts["declared"]
        if self._declarations is None:
            expression = '{ import "/' + self.style + '": *; (' + self.DECLARED + ") }"
            self._declarations = self.evaluate(expression)
        return self._declarations

    def facts(self):
        """Every document fact the reports read, from one evaluation and one layout of the book."""
        if self._facts is None:
            expression = (
                '{ import "/' + self.style + '": *; { let place(it) = (page: it.location().page(),'
                " y: it.location().position().y.pt()); ("
                " declared: (" + self.DECLARED + "),"
                " chapters: query(<chapter-navigation>).map(it => it.location().page()),"
                " raws: query(raw).map(it => (text: it.text, block: it.block,"
                " page: it.location().page())),"
                " starts: query(<block-start>).map(place),"
                " ends: query(<block-end>).map(place),"
                " breaks: (query(heading) + query(figure) + query(raw.where(block: true))"
                " + query(table) + query(<closing-block>) + query(<card-title>)).map(place),"
                " blocks: (query(table) + query(<sample-box>) + query(<card>) + query(<lead-in>))"
                ".map(place),"
                " turns: query(<page-turn>).map(it => it.location().page())"
                ") } }"
            )
            self._facts = self.evaluate(expression, within=self.main)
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
                f"page-diagnostics: {self.pdf} reads {boxes} page boxes and {total} pages of text;"
                " the reads disagree and the rows below them would be shifted"
            )
        return total

    def bbox_lines(self, number):
        """One page's lines, top to bottom, as (text, left, top, bottom)."""
        return sorted(
            (
                (
                    "".join(word.text or "" for word in line.findall("pdf:word", NS)),
                    float(line.get("xMin")),
                    float(line.get("yMin")),
                    float(line.get("yMax")),
                )
                for line in self.pages()[number - 1].findall(".//pdf:line", NS)
            ),
            key=lambda item: item[2],
        )

    def body_lines(self, number):
        """One page's body as (text, top, bottom): lines after the running head, number dropped."""
        lines = [line for line in self.bbox_lines(number) if line[0].strip()]
        if lines and lines[-1][0].strip().isdigit():
            lines = lines[:-1]
        return [(text, top, bottom) for text, _, top, bottom in lines[1:]]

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
            self._feet = {
                number: max(bottom for _, _, bottom in self.body_lines(number))
                for number in range(1, len(self.pages()) + 1)
                if self.body_lines(number)
            }
        return self._feet

    def foot(self, number):
        """One page's lowest body line, refusing a page that has none by name: a free-lines figure
        for such a page would be meaningless, and the retired scripts answered 0 or a traceback."""
        feet = self.feet()
        if number not in feet:
            raise SystemExit(
                f"page-diagnostics: page {number} of {self.pdf} has no body line, so it has no foot"
            )
        return feet[number]

    def lowest(self):
        """The lowest body line on any page, which is the body's bottom edge."""
        feet = self.feet()
        if not feet:
            raise SystemExit(f"page-diagnostics: {self.pdf} has a body line on no page")
        return max(feet.values())


def ledger_rows(book):
    """One row per chapter: its ledger number, its title as the page opens, its first and last
    page, its pages and the body lines on its last page."""
    marks = book.facts()["chapters"]
    if not marks:
        raise SystemExit(
            f"page-diagnostics: {book.main} has no <chapter-navigation> mark, so no ledger row"
        )
    total = book.page_total()
    rows = []
    for index, first in enumerate(marks):
        last = (marks[index + 1] - 1) if index + 1 < len(marks) else total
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
                f"page-diagnostics: {path} line {number} is not a ledger row"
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
    step = book.declarations()["line"]
    rows = [(int(cells[0]), int(cells[2]), int(cells[3])) for cells in read_rows(ledger)]
    floor = book.lowest()
    for chapter, first, last in rows:
        if wanted and chapter not in wanted:
            continue
        if each:
            for number in range(first, last + 1):
                body = book.body_lines(number)
                print(
                    f"  p.{number}\tfree {(floor - book.foot(number)) / step:.1f} lines"
                    f"\tlast line: {body[-1][0][:28] if body else ''}"
                )
        body = book.body_lines(last)
        print(
            f"ch#{chapter}\tp.{first}-{last}\tfree {(floor - book.foot(last)) / step:.1f} lines"
            f"\tlast line: {body[-1][0][:28] if body else ''}"
        )
    print(f"body line {step} pt; text bottom {floor:.1f}")


def report_tails(book, first, last, most):
    """Each page's free lines and every multi-line paragraph whose last line is short: removing more
    characters than that line holds gives the paragraph up a line."""
    step = book.declarations()["line"]
    total = book.page_total()
    if not 1 <= first <= last <= total:
        raise SystemExit(f"page-diagnostics: pages {first}-{last} are not within 1-{total}")
    floor = book.lowest()
    for number in range(first, last + 1):
        body = book.body_lines(number)
        print(f"p.{number}: {len(body)} lines, free {(floor - book.foot(number)) / step:.1f}")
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
    """Five rules of tests/test_layout.py, one line each. Not a substitute for the test."""
    book.page_total()
    facts = book.facts()
    declared = book.declarations()
    bound, closing, size = declared["bound"], declared["closing"], declared["size"]
    most, least_pt = declared["open"], declared["split"]
    pages = book.pages()
    lines = [
        (number, text, left, top)
        for number in range(1, len(pages) + 1)
        for text, left, top, _ in book.bbox_lines(number)
    ]

    # One character alone on a line, after a line that leaves it there.
    alone = re.compile(f"[{IDEOGRAPHS}][{re.escape(closing)}]*")
    print(
        "alone:",
        sorted(
            (page, text)
            for page, text, left, top in lines
            if alone.fullmatch(text)
            and any(
                other == page and abs(x - left) < 1 and 0 < top - y <= bound
                for other, _, x, y in lines
            )
        ),
    )

    # A justified line whose gaps open past the declared bound.
    ideographs = re.compile(f"[{IDEOGRAPHS}]+")
    # The class is the book's punctuation, quotation marks included, as the printed line gives it.
    setting_marks = re.compile(f"[{IDEOGRAPHS}\u3000-\u303f\uff00-\uffef\u201c\u201d\u2018\u2019]+")
    opened_found = []
    for number, page in enumerate(pages, 1):
        for line in page.findall(".//pdf:line", NS):
            words = [
                (float(word.get("xMin")), float(word.get("xMax")), word.text or "")
                if abs(float(word.get("yMax")) - float(word.get("yMin")) - size) < 0.1
                else (0, 0, "")
                for word in line.findall("pdf:word", NS)
            ]
            gaps = [
                (end - start - size) / (len(text) - 1) - size
                for start, end, text in words
                if len(text) > 2
                and setting_marks.fullmatch(text)
                and len(ideographs.findall(text)) > 1
            ]
            gaps += [
                following - before
                for (_, before, text), (following, _, other) in pairwise(words)
                if ideographs.match(other) and ideographs.match(text[-1:])
            ]
            if gaps and max(gaps) > most * size:
                opened_found.append((number, "".join(word[-1] for word in words)[:24]))
    print("opened:", opened_found)

    # A code block split so that fewer than the least part stands on one of its pages.
    least = round(least_pt / bound + 0.5)

    def normalize(line):
        return re.sub(r"\s+", " ", line).strip()

    text = book.text()
    printed = [[normalize(line) for line in page.splitlines()] for page in text]
    bodies = [[index for index, line in enumerate(page) if line] for page in printed]
    thin = []
    for raw in facts["raws"]:
        if not raw["block"]:
            continue
        wanted = [normalize(line)[:24] for line in raw["text"].split("\n") if line.strip()]
        start_page = printed[raw["page"] - 1]
        next_page = printed[raw["page"]] if raw["page"] < len(printed) else []
        first = next((index for index, line in enumerate(start_page) if wanted[0] in line), None)
        if first is None or any(wanted[-1] in line for line in start_page[first:]):
            continue
        last = next((index for index, line in enumerate(next_page) if wanted[-1] in line), None)
        if last is None:
            continue
        kept = text[raw["page"]].splitlines()
        while (
            last + 1 < len(kept)
            and kept[last + 1].startswith("  ")
            and not kept[last + 1].strip().isdigit()
        ):
            last += 1
        above = len([index for index in bodies[raw["page"] - 1] if index >= first]) - 1
        below = len([index for index in bodies[raw["page"]] if index <= last]) - 1
        if min(above, below) < least:
            thin.append((raw["page"], above, below))
    print("thin:", thin, "least", least)

    # Every marked block split below the least part, from each mark to the body edge of its page.
    feet = book.feet()
    if not facts["breaks"]:
        raise SystemExit(
            "page-diagnostics: the evaluation marks no heading, figure, table or block, so the"
            " body's top edge is unknown"
        )
    top = min(item["y"] for item in facts["breaks"])
    split = sorted(
        (start["page"], round(part))
        for start, end in zip(facts["starts"], facts["ends"], strict=True)
        if start["page"] != end["page"]
        for part in (book.foot(start["page"]) - start["y"], end["y"] - top)
        if part < least_pt
    )
    print("split blocks:", split, "least", round(least_pt), "pt")

    # A page left short before a block that opens the next page, where the manuscript does not
    # end it on purpose.
    allowed, space = declared["whole"], declared["space"]
    opened_pages = {block["page"] for block in facts["blocks"] if block["y"] - top < 1}
    bottom = book.lowest()
    short = {
        number - 1: round((bottom - feet[number - 1]) / (bound - space), 1)
        for number in sorted(opened_pages)
        if number - 1 in feet
        and number - 1 not in facts["turns"]
        and bottom - feet[number - 1] > allowed
    }
    print("short pages (free lines):", short, "allowed", round(allowed), "pt")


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
        prog="page-diagnostics.py",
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
