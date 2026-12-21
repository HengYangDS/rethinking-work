"""The layout rules' checks: each reads one `Layout` package and returns what it finds.

The rule table pairs each check with the inputs it reads and the line the report prints; it lives
in `layout_rules.py`.
"""

import math
import re
from collections import Counter, defaultdict
from itertools import pairwise

from publication.diagnostics.pdf_pages import (
    IDEOGRAPHS,
    NS,
    body_lines,
    body_range,
    foot,
    lowest,
    normalized,
)


def alone(layout):
    """Lines that hold one Han character alone, with any closing marks, set directly under a line
    that starts at the same left edge: a paragraph, table cell or sample box wrapped to leave it
    there. A cell that holds one character has no such line above it. A line that begins with an
    opening mark hangs that mark's blank half, at most half an em, past the edge. `lines` as
    page_lines."""
    lines, declared = layout.lines, layout.declared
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


def opened(layout):
    """Justified lines that open the space between two Chinese characters of the body text past the
    declared bound, past which a line reads as letter-spaced. Each ideograph is one em wide, so a
    run of them gives the opening by its width, and two words that meet at ideographs give it by
    their gap. Body text is told by its size; code keeps its spaces."""
    pages, declared = layout.pages, layout.declared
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
    return math.ceil(declared["split least"] / declared["line bound"])


def split_code(layout):
    """Code blocks split across pages: those with fewer printed lines than the least part on
    either page, or with no more lines than the declared whole lines, which the layout keeps
    whole, as (page, lines above, lines below) at each boundary where that holds, and those
    parted inside a command, as (page, the command's line on the first page). `text` is the PDF's
    text, one string per page. A block's lines are found in order where the printed lines read
    them: a printed line starts its block line, and a wrapped line continues on the lines below
    it, the printed lines together reading the block line. The first line is looked for after the
    last printed line of the block before it on that page, and the rest from there to the end of
    the first page's body, then from the top of each following page's body to its last printed
    line. A page's body is its non-empty lines after the running head, with a final all-digit
    page number dropped."""
    raws, text, declared = layout.facts["raws"], layout.text, layout.declared
    least = least_lines(declared)
    pages = [[normalized(line) for line in page.splitlines()] for page in text]
    bodies = [body_range(page) for page in pages]

    def find(body, lines, start, want):
        """The first and last printed body lines that read `want`, from line `start` on, or None.
        A printed line starts the block line it prints; a shorter one is a wrapped line that goes
        on below it, and the printed lines together read the block line."""
        for position, index in enumerate(body):
            if index < start or not want.startswith(lines[index]):
                continue
            acc, end = lines[index], position
            while acc != want and end + 1 < len(body):
                following = lines[body[end + 1]]
                joined = next(
                    (
                        acc + separator + following
                        for separator in (" ", "")
                        if want.startswith(acc + separator + following)
                    ),
                    None,
                )
                if joined is None:
                    break
                acc, end = joined, end + 1
            if acc == want:
                return index, body[end]
        return None

    thin, parted = [], []
    seen = {}
    for raw in raws:
        if not raw["block"]:
            continue
        commands = [line for line in raw["text"].split("\n") if line.strip()]
        wanted = [normalized(line) for line in commands]
        if not wanted:
            continue
        whole = len(raw["text"].split("\n")) <= declared["whole lines"]
        page = raw["page"]
        if not 1 <= page <= len(pages):
            continue
        lines = pages[page - 1]
        hit = find(bodies[page - 1], lines, seen.get(page - 1, 0), wanted[0])
        if hit is None:
            continue
        first, at = hit
        # The block is whole on its first page when its lines follow in order among its body
        # lines. A line is not looked for from a fixed place below the first: a heredoc's first
        # line names its closing word too, and the printed page sets blank lines between the
        # code's lines. A block starts after the last printed line of the block before it on its
        # page, so an earlier block opening alike is not its anchor.
        left = wanted[1:]
        for number, want in enumerate(left):
            hit = find(bodies[page - 1], lines, at + 1, want)
            if hit is None:
                left = left[number:]
                break
            at = hit[1]
        else:
            left = []
        seen[page - 1] = at + 1
        if not left:
            continue
        # A block parts inside a command when the last line it holds on its first page ends in a
        # continuation (\), which leaves the rest of that command on the next page.
        foot = commands[len(wanted) - len(left) - 1]
        if foot.rstrip().endswith("\\"):
            parted.append((page, foot.strip()))
        # A split block goes on among the following pages' body lines, where the lines left follow
        # in order; each page's part runs from the top of its body to its last printed line, and a
        # boundary whose smaller part is thin is reported.
        above, current, rest = (
            len([index for index in bodies[page - 1] if index >= first]),
            page,
            left,
        )
        while rest and current < len(pages):
            last = None
            for number, want in enumerate(rest):
                hit = find(bodies[current], pages[current], 0 if last is None else last + 1, want)
                if hit is None:
                    rest = rest[number:]
                    break
                last = hit[1]
            else:
                rest = []
            if last is None:
                break
            seen[current] = last + 1
            below = len([index for index in bodies[current] if index <= last])
            if whole or min(above, below) < least:
                thin.append((current, above, below))
            above, current = below, current + 1
    return thin, parted


def body_top(facts):
    """The body's top edge: the highest place a heading, figure, table or block is set."""
    if not facts["breaks"]:
        raise SystemExit(
            "layout_rules: the evaluation marks no heading, figure, table or block, so the body's"
            " top edge is unknown"
        )
    return min(item["y"] for item in facts["breaks"])


def opening_blocks(facts):
    """The pages that a table, sample box, card or introducing paragraph opens."""
    top = body_top(facts)
    return {block["page"] for block in facts["blocks"] if block["y"] - top < 1}


def short_pages(layout):
    """Pages left short before a page that a block opens, by more than the layout declares for a
    block that moved whole, as {page: {"pt": pt left, "free_lines": body lines left}}. A short
    table, sample box or card moves to the next page whole, and a tall one continues there; a
    paragraph that introduces a block moves with it. The rule holds no number of its own. A
    chapter never opens with such a block."""
    facts, feet, declared = layout.facts, layout.feet, layout.declared
    bottom = lowest(feet)
    step = declared["body line"]
    return {
        number - 1: {"pt": left, "free_lines": round(left / step, 1)}
        for number in sorted(opening_blocks(facts))
        if number - 1 in feet and (left := bottom - feet[number - 1]) > declared["whole allowance"]
    }


def split_blocks(layout):
    """Marked blocks that continue on the next page with a part below the declared least, as (page,
    pt): from the start mark to the lowest body line of its page, and from the top of the next page
    to the end mark."""
    facts, feet, declared = layout.facts, layout.feet, layout.declared
    top = body_top(facts)
    return sorted(
        (start["page"], round(part))
        for start, end in zip(facts["block starts"], facts["block ends"], strict=True)
        if start["page"] != end["page"]
        for part in (foot(feet, start["page"]) - start["y"], end["y"] - top)
        if part < declared["split least"]
    )


def code_lines_not_whole(layout):
    """Lines of code blocks with a declared language that do not print whole on one line.

    A PDF viewer copies a visual line break as a newline, so such a line cannot be copied as
    printed. A line counts as whole when it appears on one line of its page, or of the next page,
    where a block may continue; each printed line answers for one source line only, matched in
    order, so an intact copy elsewhere on the page does not answer for a wrapped one.
    """
    pages = [[normalized(line) for line in page.splitlines()] for page in layout.text]
    used, found = set(), []
    for raw in layout.facts["raws"]:
        if not raw["block"] or not raw["lang"]:
            continue
        page = raw["page"]
        window = [
            (number, index, printed)
            for number in (page, page + 1)
            if 1 <= number <= len(pages)
            for index, printed in enumerate(pages[number - 1])
        ]
        cursor = (page, 0)
        for line in filter(str.strip, raw["text"].split("\n")):
            want = normalized(line)
            match = next(
                (
                    (number, index)
                    for number, index, printed in window
                    if (number, index) >= cursor and (number, index) not in used and want in printed
                ),
                None,
            )
            if match is None:
                found.append((page, line))
            else:
                used.add(match)
                cursor = (match[0], match[1] + 1)
    return found


# A full-width colon closes the paragraph that introduces what follows it.
LEAD_IN = "\uff1a"


def lead_ins(layout):
    """Lines level with a page's last body line that end with a colon: a paragraph that ends with
    one introduces what follows it, so the layout keeps it with that block, and no page ends with
    it. Every line at that height is read, since the cells of a table's last row stand level."""
    found = []
    for number, page in enumerate(layout.pages, 1):
        body = body_lines(page)
        if not body:
            continue
        found += [
            (number, text.strip()[-16:])
            for text, top, _ in body
            if abs(top - body[-1][1]) < 1 and text.strip().endswith(LEAD_IN)
        ]
    return found


def figure_sections(layout):
    """Figures set in the section that calls them: below that section's heading and above the next
    heading. A figure is found by its caption line, 图 and its number before the caption's opening
    words."""
    found = []
    for number, figure in enumerate(layout.facts["figure sections"], 1):
        words = re.sub(r"\s+", "", figure["caption"])[:6]
        set_at = [
            (page, top)
            for page, text, _, top in layout.lines
            if text.startswith(f"图{number}{words}")
        ]
        heading = (figure["heading"]["page"], figure["heading"]["y"])
        following = (figure["next"]["page"], figure["next"]["y"])
        if len(set_at) != 1 or not heading < set_at[0] < following:
            found.append((number, set_at, heading, following))
    return found


def off_centre_figures(layout):
    """Figures set centred in the text column, with their captions centred under them: each
    caption's first line, found as above, is centred between the body's margins. The right margin
    is where most lines end, since a justified line runs to it. A caption line that ends with a
    full-width mark, whose right half is blank, measures a quarter em (about 2pt) off its centre; a
    figure set flush left is off by tens of points."""
    figures = layout.facts["figure sections"]
    if not figures:
        return []
    lines = [
        (
            number,
            "".join(word.text or "" for word in line.findall("pdf:word", NS)),
            float(line.get("xMin")),
            float(line.get("xMax")),
        )
        for number, page in enumerate(layout.pages, 1)
        for line in page.findall(".//pdf:line", NS)
    ]
    right = Counter(round(end, 1) for *_, end in lines).most_common(1)[0][0]
    off = []
    for number, figure in enumerate(figures, 1):
        words = re.sub(r"\s+", "", figure["caption"])[:6]
        for page, text, start, end in lines:
            shift = (start + end - layout.margin - right) / 2
            if text.startswith(f"图{number}{words}") and abs(shift) > 3:
                off.append((number, page, round(shift, 1)))
    return off


def closing_marks_opening(layout):
    """Chinese typesetting never opens a line with a closing mark. A short inline command is set
    whole in a box, and a box may break on either side, so the layout must keep the mark that
    follows it on the same line. Lines flush with the text block are body lines."""
    marks = layout.declared["closing marks"]
    return [
        (page, text[:20])
        for page, text, left, _ in layout.lines
        if abs(left - layout.margin) < 0.6 and text and text[0] in marks
    ]


def paragraph_starts(layout):
    """Every body paragraph, located natively, starts flush with the text block; lines within a
    paragraph step one body line and adjacent paragraphs two, as the layout declares. Chapter
    openings and the cover carry their own apparatus and are left to the page review."""
    facts, declared, margin, pages = layout.facts, layout.declared, layout.margin, layout.pages
    paragraphs, breaks = facts["paragraphs"], facts["breaks"]
    openings = {item["page"] for item in facts["openings"]}
    if not openings:
        raise SystemExit(
            "layout_rules: the edition marks no chapter opening, so the front matter's end is"
            " unknown"
        )
    front = min(openings)

    def ideograph(text):
        return re.match(f"[{IDEOGRAPHS}]", text) is not None

    def top(line):
        # The top of the line's first word that opens with an ideograph and is set at the body
        # size. An ideograph inside an inline command is set smaller in the code face and sits
        # lower, and a word joined to a Latin quotation mark stands taller; either one would
        # misplace the line (a line opening with 「echo … >> 文件」, 2026-12-03).
        size = declared["body size"]
        return next(
            (
                float(w.get("yMin"))
                for w in line.findall("pdf:word", NS)
                if ideograph(w.text or "")
                and abs(float(w.get("yMax")) - float(w.get("yMin")) - size) < 0.5
            ),
            None,
        )

    def flush(line):
        # A line that opens with an opening mark keeps only the half cell the mark sits in, at
        # the margin or hung outside it (clreq 6.3.2.3); any other line starts at the margin.
        words = line.findall("pdf:word", NS)
        opening = (words[0].text or "")[:1] in declared["opening marks"] if words else False
        half = declared["body size"] / 2 if opening else 0
        return -half - 0.6 < float(line.get("xMin")) - margin < (half or 0.6)

    starts = defaultdict(list)
    for item in paragraphs + breaks:
        starts[item["page"]].append(item["y"])
    indented, line_steps, paragraph_steps = [], [], []
    for index, paragraph in enumerate(paragraphs):
        page = paragraph["page"]
        if page in openings or page < front or abs(paragraph["x"] - margin) > 0.01:
            continue
        lines = pages[page - 1].findall(".//pdf:line", NS)
        candidates = [
            (abs(top(line) - paragraph["y"]), position)
            for position, line in enumerate(lines)
            if top(line) is not None
        ]
        if not candidates or min(candidates)[0] > 8:
            continue
        position = min(candidates)[1]
        first = lines[position]
        first_top = top(first)
        if first_top is None:
            continue
        if not flush(first):
            indented.append(page)
        bound = min((y for y in starts[page] if y > paragraph["y"] + 1), default=float("inf"))
        if position + 1 < len(lines):
            following = lines[position + 1]
            words = following.findall("pdf:word", NS)
            following_top = top(following)
            if (
                words
                and ideograph(words[0].text or "")
                and flush(following)
                and following_top is not None
                and following_top < bound - 4
            ):
                line_steps.append((page, following_top - first_top))
        previous = paragraphs[index - 1] if index else None
        previous_top = top(lines[position - 1]) if position else None
        if (
            previous
            and previous["page"] == page
            and abs(previous["x"] - margin) < 0.01
            and not any(
                item["page"] == page and previous["y"] < item["y"] < paragraph["y"]
                for item in breaks
            )
            and previous_top is not None
        ):
            paragraph_steps.append((page, first_top - previous_top))
    findings: list[tuple] = [("indented start", page) for page in indented]
    # A reader that lost a whole chapter's paragraphs would still find steps elsewhere. A
    # numbered chapter is mainly prose and runs past its opening page, so each must show both
    # kinds; practices and appendices are partly lists and tables, and the closing and the
    # afterword are short.
    marks = facts["chapter marks"]

    def chapter(page):
        return next((m["chapter"] for m in reversed(marks) if m["page"] <= page), None)

    numbered = {mark["chapter"] for mark in marks if mark["chapter"].isdigit()}
    for kind, steps in (("line", line_steps), ("paragraph", paragraph_steps)):
        for missing in sorted(numbered - {chapter(page) for page, _ in steps}):
            findings.append(("no step seen", kind, missing))
    line = declared["body line"]
    for page, step in line_steps:
        if abs(step - line) > 0.5:
            findings.append(("line step", page, round(step, 2)))
    for page, step in paragraph_steps:
        if abs(step - 2 * line) > 0.5:
            findings.append(("paragraph step", page, round(step, 2)))
    return findings


def table_alignment(layout):
    """CY/T 170—2019 7.2.2: the first column names its rows and is set flush left; any other
    column whose body cells all hold numbers is set flush right, on the units digit; every other
    column is set flush left. Nothing is centred. A number is digits with their separators, sign
    and percent, or a count of a total (5 / 6); a range, a unit or words make a cell text."""
    number = re.compile(layout.declared["number pattern"])
    found = []
    for index, table in enumerate(layout.facts["tables"]):
        columns = table["columns"]
        body = table["cells"][columns:]
        for column in range(columns):
            filled = [cell for cell in body[column::columns] if cell]
            wanted = (
                "right"
                if column and filled and all(number.match(cell) for cell in filled)
                else "left"
            )
            if table["align"][column] != wanted:
                found.append((index, column, table["align"][column], wanted, filled[:3]))
    return found
