# The contents' spacing by level

## Why

The owner said on 2026-12-29 at 16:30 that the two-column contents' spacing is still wrong and reads poorly
(「目录部分（两栏），文字的间距还是不对，视觉效果很差」). The contents grew section entries in the
`closing-and-contents` Change (1.0.11) and took the column and gutter declarations, but not a spacing hierarchy.
Measured on the released 1.0.11 PDF (`build/evidence/release-1-0-11/`):

- a chapter entry stands 5.8 pt under the last section of the chapter before it and 12.2 pt above its own first
  section, so it groups with the chapter before it rather than with the sections it heads;
- a chapter's title and page number inherit the body size (10.5 pt) while the layout declares the contents at 9 pt,
  so chapter page numbers print larger than section page numbers beside them;
- the 16 pt column gutter leaves the left column's page numbers close to the right column's chapter numbers;
- a section title as wide as its column runs into its page number: on page 6 「练习三：写一条评审意见，分析一个分歧185」
  is printed as one word.

## What Changes

- `publication/layout/style.typ`: declare the contents' steps and the gap before its page numbers once, beside the
  contents' columns and gutter; widen the gutter.
- `publication/layout/front.typ`: set the part rows, chapter entries and section entries at the declared sizes and
  steps, so that a level stands clear of the entries around it and a title wraps before its page number.
- `tests/edition.py`, `tests/contents_layout.py`, `tests/test_contents.py`, `tests/test_publication.py`: read the declared steps; check on the built PDF that the entries
  stand apart by level, a part's row stands farthest from what is above it, and no entry's title reaches its page
  number.
- `CHANGELOG.md`: one Unreleased entry.

No chapter text, heading, numbering, reference or page target changes. The contents' entries, their order and their
links stay as they are.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `layout`: the contents sets its entries apart by level and keeps each title clear of its page number.

## Impact

The book source and its tests only; no command, API, configuration or dependency changes. The contents is
re-typeset, so its page count and the page numbers the contents prints follow the rebuild.
