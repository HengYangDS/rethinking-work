## Why

The book has no index, its 47 tables carry neither a number nor a title, and its running head names the chapter
without the number the contents and the cross-references use. A reader who meets 「第十四章」 or 「附录 B」 in the text, or
who wants the page where a term or a tool is explained, has to leaf through the book. CY/T 170—2019 asks that every
table have a number and a title set above it (4.2.1, 4.2.2, 7.2.1) and that a table continued on the next page repeat
its header under 「表××（续）」 (7.4.2.2).

## What Changes

- The running head names the chapter, practice, appendix or closing section a page belongs to with the label the
  contents give it (「17　从头到尾做一遍」, 「练三　交与收的练习」, 「A　随书练习」); the pages before the first chapter keep
  their head.
- Every table is numbered through the book in reading order (表 1, 表 2, …) and takes a short title; the number and
  title stand centred above the table's top line, and a table that continues on the next page repeats its header under
  「表 N（续）」. A table without a title fails the build.
- An index closes the book: the terms the book explains, its named lists, the tools and the practice cards, each with
  the pages where the text explains it. Entries and pages are taken in the compile from marks placed in the text, and
  the order from sort keys declared once beside the index.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `manuscript-structure`: one requirement is added, on running heads, table numbers and the index derived from the
  manuscript.

## Impact

`publication/layout/style.typ` (the running head, `matrix`, the index), the 47 tables' titles and the index marks in
`book/`, the index in `book/back-matter.typ` and its keys in `book/index.typ`, the document facts the checks read (`tests/edition.py`), new
checks in `tests/test_publication.py`, `CHANGELOG.md`, and `openspec/specs/manuscript-structure/spec.md` at the archive.
The titles and the index add pages; the edition stays within its ceiling of 200. Every page changes its head, so every
page is looked at; the book edit is reviewed and recorded in `publication/acceptance/reviews.toml`. The Change changes
code, so one independent review of its whole change precedes its archive. Figures in the second half are a separate
Change (`second-half-figures`).
