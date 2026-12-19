"""The five layout rules: each returns what breaks it, and nothing when the edition holds it.

`tests/test_layout.py` calls them on its own build, and `page_diagnostics.py check` applies them to
a PDF already built.
"""

import math
import re
from itertools import pairwise

from publication.diagnostics.pdf_pages import (
    IDEOGRAPHS,
    NS,
    body_range,
    foot,
    lowest,
    normalized,
)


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
    return math.ceil(declared["split least"] / declared["line bound"])


def split_code(raws, text, declared):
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
