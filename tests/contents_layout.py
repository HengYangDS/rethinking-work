"""Read a contents page of the built PDF: its lines, its entries and the steps between them.

The contents fills the text block in the columns the layout declares, `gutter` pt apart. A row of
words whose feet lie within 4 pt is one line. An entry starts with a line that ends at its column's
page number; a line without one, set at a title indent, continues the entry above it (a wrapped
title)."""

import edition


def contents_rows(page, columns, text_width, gutter):
    """A contents page's lines, column by column and top to bottom: for each column its left and
    right edges and its lines, each a list of words in reading order."""
    width = (text_width - (columns - 1) * gutter) / columns
    words = page.findall(".//pdf:word", edition.NS)
    left = min(float(word.get("xMin")) for word in words)
    for index in range(columns):
        edge = left + index * (width + gutter)
        band = sorted(
            (word for word in words if edge - 2 <= float(word.get("xMin")) < edge + width),
            key=lambda word: (float(word.get("yMax")), float(word.get("xMin"))),
        )
        rows = []
        for word in band:
            foot = float(word.get("yMax"))
            if not rows or foot - rows[-1][0] > 4:
                rows.append([foot, [word]])
            else:
                rows[-1][1].append(word)
        yield (
            edge,
            edge + width,
            [sorted(row, key=lambda word: float(word.get("xMin"))) for _, row in rows],
        )


def contents_text(page, columns, text_width, gutter):
    """A contents page's text, read column by column: each column's words joined line by line,
    top to bottom, so that an entry's text and its page stand next to each other."""
    text = ""
    for _, _, rows in contents_rows(page, columns, text_width, gutter):
        for row in rows:
            text += "".join(word.text or "" for word in row)
    return text.replace(" ", "")


def contents_entries(page, declared, groups):
    """A contents page's entries, column by column: each entry gives its kind, the top and foot
    of its title's ink and the gap its first line leaves before its page number.

    An entry is a chapter when its number stands in the number column, a section when its title
    starts at the section indent, a part's row when its text is a group title the layout
    declares, and a chapter otherwise (a chapter with no number, or the preface's opener). The
    top and foot are the bounds of the title's words set at either contents size; a line whose
    words all set taller ink (a quoted title, a lone Latin word) has none, and the steps beside
    it are left unchecked."""
    size = declared["contents size"]
    section_size = declared["contents section size"]
    gap = declared["contents gap"]
    number = declared["contents number width"]
    indent = declared["contents indent"]
    groups = ["".join(title.split()) for title in groups]
    columns = []
    for edge, right, rows in contents_rows(
        page, declared["contents columns"], declared["text width"], declared["contents gutter"]
    ):
        chapter_x = edge + number + gap
        entries = []
        for row in rows:
            marks = [
                word
                for word in row
                if (word.text or "").strip().isdigit() and abs(float(word.get("xMax")) - right) < 1
            ]
            title = [word for word in row if word not in marks]
            if not title:
                continue
            boxed = [
                word
                for word in title
                if abs(float(word.get("yMax")) - float(word.get("yMin")) - size) < 0.3
                or abs(float(word.get("yMax")) - float(word.get("yMin")) - section_size) < 0.3
            ]
            top = min(float(word.get("yMin")) for word in boxed) if boxed else None
            foot = max(float(word.get("yMax")) for word in boxed) if boxed else None
            text = "".join(word.text or "" for word in row)
            if marks:
                starts = min(float(word.get("xMin")) for word in title)
                flat = "".join(text.split())
                if any(abs(float(word.get("xMin")) - edge) < 1 for word in title):
                    kind = "chapter"
                # An opening quote hangs left of the title's indent by half a character.
                elif abs(starts - (chapter_x + indent)) < 6:
                    kind = "section"
                elif any(flat.startswith(group) for group in groups):
                    kind = "part"
                else:
                    kind = "chapter"
                page_x = min(float(word.get("xMin")) for word in marks)
                entries.append(
                    {
                        "kind": kind,
                        "top": top,
                        "foot": foot,
                        "page gap": page_x - max(float(word.get("xMax")) for word in title),
                        "text": text,
                    }
                )
            elif entries and float(title[0].get("xMin")) >= chapter_x - 1:
                if top is None or entries[-1]["foot"] is None:
                    entries[-1]["foot"] = None
                else:
                    entries[-1]["foot"] = max(entries[-1]["foot"], foot)
        columns.append(entries)
    return columns
