"""The book and the reports of `page_diagnostics.py`: the pages each chapter takes, the room a page
has left, the paragraph tails that would give up a line, and the layout rules, read from a built
edition.

The rules are written once, in `layout_rules.py` beside this module, with the facts, declarations
and package they read; tests/test_layout.py runs the same table on its own build, and the page
read is in `pdf_pages.py`. The document facts (FACTS) and the declarations (DECLARED) are named
here, and tests/edition.py evaluates them with its own. `check` applies the rules to a PDF
already built: it compiles no PDF, though its evaluation of the book's facts lays the book out
once, so the manuscript and the inputs must be those the PDF was built from. It is not a
substitute for the test, which holds more checks beside these rules.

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

import json
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

from publication import presentation
from publication.diagnostics.layout_rules import Layout, run_rules
from publication.diagnostics.pdf_pages import (
    NS,
    body_lines,
    body_range,
    feet_of,
    foot,
    lowest,
)


def refuse(title, evidence, impact, fix):
    """One refusal of this command, as the presentation module renders it."""
    return presentation.Refused(presentation.Problem(title, evidence, impact, fix))


def reported(verb, fields):
    """One successful result of this command."""
    return presentation.Result(command=f"page_diagnostics.py {verb}", ok=True, fields=fields)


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
    "paragraphs": f"query(par).map(it => {PLACE})",
    "openings": f"query(heading.where(level: 1)).map(it => {PLACE})",
    # Each table's columns, its cells as text without the title row, and the horizontal alignment
    # given to each column.
    "tables": '{ import "/publication/layout/style.typ": plain-text;'
    " query(table).map(t => (columns: t.columns.len(),"
    " cells: t.children"
    ".map(c => if c.func() == table.header { c.children } else { (c,) }).flatten()"
    '.filter(c => c.at("colspan", default: 1) == 1)'
    ".map(c => plain-text(c.body).trim()),"
    " align: range(t.columns.len()).map(x => repr((t.align)(x, 1).x)))) }",
    # Each figure's caption, in order, and the places of the headings nearest before and after
    # it: the heading of the section that calls it and the next one.
    "figure sections": '{ import "/publication/layout/style.typ": plain-text;'
    " let place(h) = (page:h.location().page(), y:h.location().position().y.pt());"
    " query(figure.where(kind: image)).map(it => (caption: plain-text(it.caption.body),"
    " heading: place(query(selector(heading).before(it.location())).last()),"
    " next: place(query(selector(heading).after(it.location())).first()))) }",
    # Each chapter in reading order, with its page and height on it, its title, the name of the
    # part it is in and whether that part is numbered.
    "chapter marks": '{ import "/publication/layout/style.typ":'
    " book-part, chapter-label, plain-text;"
    " query(<chapter-navigation>).map(it => (chapter:chapter-label(it),"
    " page:it.location().page(), y:it.location().position().y.pt(),"
    " part:book-part.at(it.location()).name,"
    " numbered:book-part.at(it.location()).number != none,"
    " title:plain-text(query(heading.where(level: 1).before(it.location())).last().body))) }",
}

# What the layout declares for the rules, by name: lengths in pt, the justification's opening in em.
DECLARED = {
    "body size": "body-size.pt()",
    "body line": "body-line.pt()",
    # The farthest one line of a block is set below the one above it: a body line and one unit of
    # space, which a sample box's looser leading takes.
    "line bound": "(body-line + space).pt()",
    # The most a page is left short by a block that moved whole, and the most lines such a block
    # has: a code block of at most that many lines is never split.
    "whole allowance": "whole-allowance.pt()",
    "whole lines": "whole-lines",
    "split least": "split-least.pt()",
    "open most": "open-most.em",
    "closing marks": "closing-marks",
    "opening marks": "opening-marks",
    "number pattern": "number-pattern",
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
        raise refuse(
            title=f"{command[0]} failed",
            evidence=f"{command[0]} exited {failed.returncode}"
            + (":\n" + "\n".join(message[-12:]) if message else ""),
            impact="the report was not printed",
            fix=f"fix what {command[0]} reports, then run the command again",
        ) from None
    except OSError as failed:
        raise refuse(
            title=f"cannot run {command[0]}",
            evidence=f"cannot run {command[0]}: {failed}",
            impact="the report was not printed",
            fix=f"have {command[0]} installed and on the PATH, then run the command again",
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
            raise refuse(
                title="the PDF reads disagree",
                evidence=f"{self.pdf} reads {boxes} page boxes and {total} pages of text",
                impact="the rows below them would be shifted, so nothing was reported",
                fix="rebuild the PDF and run the command again",
            )
        return total

    def text_lines(self, number):
        """One page's text lines as `pdftotext -layout` prints them: head and number dropped."""
        total = self.page_total()
        if not 1 <= number <= total:
            raise refuse(
                title="a page is outside the PDF",
                evidence=f"{self.pdf} has {total} pages; page {number} cannot be read",
                impact="the chapter ledger cannot be read, so nothing was reported",
                fix="rebuild the PDF from the same manuscript and run the command again",
            )
        lines = self.text()[number - 1].splitlines()
        return [lines[index] for index in body_range(lines)]

    def feet(self):
        """The lowest body line's bottom on each page with one, computed once: one invocation
        reads the page boxes once, however many pages and chapters it reports."""
        if self._feet is None:
            self._feet = feet_of(self.pages())
        return self._feet

    def layout(self):
        """The rules' package: the facts, declarations, pages and text read once, with their feet,
        lines and the text block's left edge."""
        return Layout.of(self.facts(), self.declarations(), self.pages(), self.text(), self.feet())


def ledger_rows(book):
    """One row per chapter: its ledger number, its title as the page opens, its first and last
    page, its pages and the body lines on its last page. A chapter ends before the next chapter,
    part title page or colophon begins, so those pages count in no row."""
    facts = book.facts()
    marks = facts["chapter pages"]
    if not marks:
        raise refuse(
            title="the manuscript has no chapter marks",
            evidence=f"{book.main} has no <chapter-navigation> mark, so no ledger row",
            impact="no ledger row can be reported",
            fix="pass the book's own manuscript with --main",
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
    row read wrongly would be reported as a change in pages. A blank line, the ledger frame's
    header, its `total pages` field, its section labels and the earlier bare `total pages N` header
    stand outside the rows; every other line must be one. The frame indents its rows two spaces.
    A comparison frame, which lists changed rows only under `changed:`, and a file with no row are
    refused: as a baseline it would omit the rows the chapter measurements need. Two rows with the
    same number are refused: one would silently replace the other."""
    try:
        content = Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as bad:
        raise refuse(
            title="a ledger file cannot be read",
            evidence=f"{path} cannot be read as UTF-8 text: {bad}",
            impact="no ledger row was read or compared",
            fix="pass a ledger file, saved by the ledger command, that can be read",
        ) from None
    if re.search(r"(?m)^[ \t]*changed:[ \t]*$", content):
        raise refuse(
            title="a ledger file is a comparison, not a ledger",
            evidence=f"{path} lists changed rows only, not every chapter's row",
            impact="a comparison omits the rows it did not change, so it has no measurements"
            " for those chapters",
            fix="save the full ledger without --baseline and pass that file",
        )
    rows, seen = [], set()
    for line_number, line in enumerate(content.splitlines(), 1):
        text = line[2:] if line.startswith("  ") else line
        stripped = text.strip()
        if not stripped or LEDGER_STANDING.fullmatch(stripped):
            continue
        cells = text.split("\t")
        numeric = len(cells) == 6 and all(cells[at].isdigit() for at in (0, 2, 3, 4, 5))
        numbers = row_numbers(cells) if numeric else None
        if numbers is None:
            raise refuse(
                title="a ledger file is not a ledger",
                evidence=f"{path} line {line_number} is not a ledger row"
                " (row, name, first, last, pages, lines)",
                impact="the row would be reported as a change in pages",
                fix="save the ledger again with the ledger command",
            )
        if numbers[0] in seen:
            raise refuse(
                title="a ledger file repeats a row number",
                evidence=f"{path} line {line_number} is chapter {numbers[0]} again",
                impact="one of the two rows would silently replace the other",
                fix="save the ledger again with the ledger command",
            )
        seen.add(numbers[0])
        rows.append(cells)
    if not rows:
        raise refuse(
            title="a ledger file has no rows",
            evidence=f"{path} holds no ledger row",
            impact="no chapter could be compared, so every chapter would seem unchanged",
            fix="save the ledger again with the ledger command",
        )
    return rows


def row_numbers(cells):
    """The numeric cells of a ledger row as ints, or None when one does not convert: a superscript
    digit passes isdigit and fails int."""
    try:
        return [int(cells[at]) for at in (0, 2, 3, 4, 5)]
    except ValueError, IndexError:
        return None


LEDGER_STANDING = re.compile(
    r"total[ _]pages:? \d+"
    r"|page_diagnostics\.py [a-z]+: (?:ok|failed|refused)"
    r"|(?:rows|changed):"
)


def ledger_fields(total, rows):
    """The ledger's fields: its page total and a section of six-cell rows."""
    cells = [list(row) for row in rows]
    return (
        ("total_pages", total),
        (
            "rows",
            presentation.Section(
                "rows",
                tuple(cells),
                tuple("\t".join(str(cell) for cell in row) for row in cells),
            ),
        ),
    )


def report_ledger(book, baseline):
    total, rows = ledger_rows(book)
    if baseline is None:
        return reported("ledger", ledger_fields(total, rows))
    known = {row_numbers(cells)[0]: cells for cells in read_rows(baseline)}
    changed = []
    for row in rows:
        before = known.get(row[0])
        if before and before[1] != row[1]:
            # A row is found by its number; after a chapter moves, that number names another.
            raise refuse(
                title="the baseline names another chapter",
                evidence=f"{baseline} row {row[0]} is {before[1]}, which this build sets"
                f" as {row[1]}",
                impact="the comparison would be reported against another chapter",
                fix="save a new baseline after chapters move",
            )
        if before and (int(before[4]) != row[4] or int(before[5]) != row[5]):
            changed.append(
                {
                    "row": row[0],
                    "title": row[1],
                    "pages": [int(before[4]), row[4]],
                    "last_page_lines": [int(before[5]), row[5]],
                    "span": [row[2], row[3]],
                }
            )
    lines = tuple(
        f"row {item['row']} {item['title']}: pages {item['pages'][0]} -> {item['pages'][1]},"
        f" last-page lines {item['last_page_lines'][0]} -> {item['last_page_lines'][1]}"
        f" (p. {item['span'][0]}-{item['span'][1]})"
        for item in changed
    )
    return reported(
        "ledger",
        (
            ("total_pages", total),
            ("changed", presentation.Section("changed", tuple(changed), lines)),
        ),
    )


def measured_feet(book, pages):
    """The feet of a report's pages, refusing a page with no body line as a problem instead of an
    exit: a blank page has no foot to measure free lines from."""
    feet = book.feet()
    missing = sorted({number for number in pages if number not in feet})
    if missing:
        raise refuse(
            title="a page has no body line",
            evidence=f"{book.pdf}: page {', '.join(map(str, missing))} has no body line",
            impact="the free lines of those pages cannot be measured, so nothing was reported",
            fix="give pages that hold text, or rebuild the PDF and run the command again",
        )
    return feet


def report_slack(book, ledger, each, wanted):
    """Free body lines on each chosen chapter's last page, against the lowest line on any page.
    A chapter is numbered by the ledger row's own number, not by its place in the file: a ledger
    file may hold only some chapters (a manually filtered six-column ledger), and counting rows
    would renumber every chapter after a missing one."""
    total = book.page_total()
    step = book.declarations()["body line"]
    rows = [(int(cells[0]), int(cells[2]), int(cells[3])) for cells in read_rows(ledger)]
    for chapter, first, last in rows:
        if not 1 <= first <= last <= total:
            raise refuse(
                title="a ledger row is outside the PDF",
                evidence=f"{ledger} row {chapter} pages {first}-{last} are not within 1-{total}",
                impact="the free lines of that chapter cannot be computed",
                fix="save the ledger again against this PDF",
            )
    unknown = sorted(wanted - {chapter for chapter, _, _ in rows})
    if unknown:
        raise refuse(
            title="the ledger has no such chapter",
            evidence=f"{ledger} has no chapter {', '.join(map(str, unknown))}",
            impact="no row was reported for it",
            fix="name chapters the ledger holds",
        )
    selected = [row for row in rows if not wanted or row[0] in wanted]
    needed = [
        page
        for _, first, last in selected
        for page in (range(first, last + 1) if each else (last,))
    ]
    feet = measured_feet(book, needed)
    floor = lowest(feet)
    chapters = []
    lines = []
    for chapter, first, last in selected:
        body = body_lines(book.pages()[last - 1])
        free = round((floor - foot(feet, last)) / step, 1)
        tail = body[-1][0][:28] if body else ""
        entry = {"chapter": chapter, "pages": [first, last], "free_lines": free, "last_line": tail}
        lines.append(f"ch#{chapter}\tp.{first}-{last}\tfree {free:.1f} lines\tlast line: {tail}")
        if each:
            pages = []
            for number in range(first, last + 1):
                page_body = body_lines(book.pages()[number - 1])
                page_free = round((floor - foot(feet, number)) / step, 1)
                page_tail = page_body[-1][0][:28] if page_body else ""
                pages.append({"page": number, "free_lines": page_free, "last_line": page_tail})
                lines.append(f"  p.{number}\tfree {page_free:.1f} lines\tlast line: {page_tail}")
            entry["each"] = pages
        chapters.append(entry)
    return reported(
        "slack",
        (
            ("body_line", step),
            ("text_bottom", round(floor, 1)),
            ("chapters", presentation.Section("chapters", tuple(chapters), tuple(lines))),
        ),
    )


def report_tails(book, first, last, most):
    """Each page's free lines and every multi-line paragraph whose last line is short: removing more
    characters than that line holds gives the paragraph up a line."""
    step = book.declarations()["body line"]
    total = book.page_total()
    if not 1 <= first <= last <= total:
        raise refuse(
            title="the page range is outside the PDF",
            evidence=f"pages {first}-{last} are not within 1-{total}",
            impact="no page was reported",
            fix=f"give a first and last page within 1-{total}",
        )
    feet = measured_feet(book, range(first, last + 1))
    floor = lowest(feet)
    pages = []
    lines = []
    for number in range(first, last + 1):
        body = body_lines(book.pages()[number - 1])
        free = round((floor - foot(feet, number)) / step, 1)
        lines.append(f"p.{number}: {len(body)} lines, free {free:.1f}")
        tails = []
        start = 0
        for index, (text, top, _) in enumerate(body):
            ends = index + 1 == len(body) or body[index + 1][1] - top > step * 1.15
            if not ends:
                continue
            size, start = index - start + 1, index + 1
            if size > 1 and len(text) <= most:
                before = body[index - 1][0][-14:]
                tails.append(
                    {"chars": len(text), "paragraph_lines": size, "before": before, "text": text}
                )
                lines.append(
                    f"  {len(text)} chars ends a paragraph of {size} lines: …{before} / {text}"
                )
        pages.append({"page": number, "lines": len(body), "free_lines": free, "tails": tails})
    return reported(
        "tails", (("pages", presentation.Section("pages", tuple(pages), tuple(lines))),)
    )


def rules_section(book):
    """Every layout rule, one row each, on the PDF already built. Not a substitute for the test."""
    book.page_total()
    package = book.layout()
    rows = []
    lines = []
    try:
        outcomes = list(run_rules(package))
    except SystemExit as stopped:
        raise refuse(
            title="a rule cannot be measured on this PDF",
            evidence=str(stopped),
            impact="no layout rule was reported",
            fix="give a PDF whose pages hold body text, or rebuild it and run the command again",
        ) from None
    for rule, findings in outcomes:
        declared = {name: package.declared[name] for name in rule.declared}
        rows.append({"rule": rule.name, "findings": findings, "declared": declared})
        lines.append(f"{rule.name}: {rule.show(package, findings)}")
    return presentation.Section("rules", tuple(rows), tuple(lines))


def report_check(book):
    return reported("check", (("rules", rules_section(book)),))


def report_all(book):
    total, rows = ledger_rows(book)
    return reported("all", (*ledger_fields(total, rows), ("rules", rules_section(book))))
