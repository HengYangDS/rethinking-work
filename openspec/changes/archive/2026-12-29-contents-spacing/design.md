# Design: contents spacing

## Context

The contents is drawn by `publication/layout/front.typ` (`contents-entry`, `contents-section`,
`contents-group`, `contents`) over two columns whose count and gutter are declared in
`publication/layout/style.typ` (`contents-columns`, `contents-gutter`). Each entry is a block holding a grid of
(number, title, page). Sections are indented inside the same grid. The measured spacing of the 1.0.11 PDF:

| between                           | top to top | ink gap | source                                             |
| --------------------------------- | ---------- | ------- | -------------------------------------------------- |
| two section entries               | 14.5 pt    | 6.0 pt  | `contents-section` below `1.5 * space`             |
| chapter and its first section     | 22.7 pt    | 12.2 pt | `contents-entry` below `3 * space`                 |
| last section and the next chapter | 14.3 pt    | 5.8 pt  | no space above a chapter; the section's below wins |
| part row and its first chapter    | 16.9 pt    | 7.9 pt  | `contents-group` below `2 * space`                 |

## Goals / Non-Goals

**Goals**

- A reader sees at a glance which entries belong to a chapter and which belong to a part.
- Every entry's title keeps a clear gap from its page number; a title that fills its column wraps there.
- The contents' sizes, steps and gap are declared once in the layout and the checks read them.

**Non-Goals**

- No change to the entries, their order, their links or the contents' heading.
- No change to the book's body layout, header or index.

## Decisions

Declare the contents' steps once in `style.typ` as `contents-step`, a dictionary of lengths, and the gap before
page numbers as `contents-gap`. `front.typ` reads them:

| role                  | name            | value          | ink gap |
| --------------------- | --------------- | -------------- | ------- |
| under a section entry | `section`       | `0.75 * space` | 3 pt    |
| above a chapter entry | `chapter-above` | `3 * space`    | 12 pt   |
| under a chapter entry | `chapter-below` | `1.5 * space`  | 6 pt    |
| above a part's row    | `group-above`   | `4 * space`    | 16 pt   |
| under a part's row    | `group-below`   | `2 * space`    | 8 pt    |

Spacing between adjacent blocks is the larger of the two, so the visible gaps are 3 pt between sections, 6 pt
under a chapter before its first section, 12 pt above a chapter (also under a part row), and 16 pt above a part
row: each level stands clear of the level beside it, and a chapter sits nearer its own sections than to the
chapter above it.

- **Sizes.** The chapter entry's title and page number take `type-size.contents` (9 pt), so a chapter page prints
  in the declared contents size; the section entry stays at `type-size.contents-section` (8.5 pt). The part row
  is set in the bold sans face the index letters use.
- **Gap before the page number.** Each entry's grid gets `column-gutter: contents-gap` (8 pt), so a title that
  fills its column wraps there and keeps its gap from the page number.
- **Column gutter.** The gap between the two columns widens from `4 * space` to `8 * space`, so the left
  column's page numbers stand clear of the right column's numbers.
- **Rejected: keep the chapter at body size and only move the spacing.** Leaves chapter page numbers larger than
  section page numbers and ignores the declared `contents` size.
- **Rejected: set chapters bold.** Heavier than the book's other front matter and the part rows; the size, ink and
  the number column already separate a chapter from its sections.
- **Rejected: one column.** Doubles the contents' length past the four pages it takes now; the two-column contents
  was the owner's choice in `closing-and-contents`.

## Risks / Trade-offs

- Tighter sections may shorten the contents by a page; page numbers of every chapter are read from the built PDF
  and follow the layout, and the edition stays within its ceiling.
- A wrapped section title takes a second line; its step inside one entry uses the text's leading, which stays
  inside the block.

## Checks

`tests/test_publication.py` reads the contents pages' words by column and asserts, against the values declared in
`style.typ`:

- each section entry stands `section` above the next section entry in its column;
- a chapter entry stands `chapter-above` under the entry above it and `chapter-below` above its first section;
- a part's row stands `group-above` under the entry above it;
- no entry's title comes nearer than `contents-gap` to its page number.

The existing contents test still holds the entries, their order and their links.
