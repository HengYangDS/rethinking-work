"""One page of the PDF as `pdftotext -bbox-layout` prints it, and the body lines the rules read."""

import re

NS = {"pdf": "http://www.w3.org/1999/xhtml"}
# The Han characters the rules count as ideographs: the CJK Unified Ideographs block.
IDEOGRAPHS = "\u4e00-\u9fff"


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


def body_range(lines):
    """The indexes of one page's body lines: its non-empty lines after the running head, with a
    final all-digit page number dropped."""
    kept = [index for index, line in enumerate(lines) if line.strip()]
    if kept and lines[kept[-1]].strip().isdigit():
        kept = kept[:-1]
    return kept[1:]


def body_lines(page):
    """One page's body as (text, top, bottom): lines after the running head, number dropped."""
    lines = bbox_lines(page)
    return [
        (lines[i][0], lines[i][2], lines[i][3]) for i in body_range([line[0] for line in lines])
    ]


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
