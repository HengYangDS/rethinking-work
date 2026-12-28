# Closing and contents: the six-part recap removed, a section-level contents, and the whole-book opening and closing check

## Why

The expert committee of 2026-12-25 (`build/evidence/deai-20261225/report.md`, §3.5 「收尾」) set the closing
tasks after the deai batches: compare every chapter's opening first sentence and closing kind across the
book; raise the contents to section level (about 2–3 pages); delete the six-part recap from the 结语; read
the whole book aloud in 30-page parts; keep the edition at or below 256 pages. The five deai batches
(released in 1.0.7 to 1.0.10) and the `reading-experience` Change covered the main line and most of the
navigation. The closing tasks remain: the 结语 still restates the six parts in its third paragraph
(`book/parts/closing.typ:8`), the contents lists chapters only (`publication/layout/front.typ`), no
whole-book comparison of opening and closing kinds is recorded, and the whole-book cold read in 30-page
parts has not run since the last rewrite. On 2026-12-28 at 19:39 the owner said 「继续推进理想终态」.

## What Changes

- **结语.** `book/parts/closing.typ`: the third paragraph of the 结语, 「书分六部，各答一问。…」, which
  restates the six parts, is deleted (the report's 「结语删六部复述」). The other paragraphs of the 结语 and
  the 后记 stay as they are.
- **Contents.** `publication/layout/front.typ`: the contents lists each chapter's level-2 sections under its
  chapter entry, indented, with their page numbers, in reading order. The preface entry, the part groups
  and the chapter entries stay. The contents is set to fit in about 2–3 pages.
- **Contents check.** `tests/test_publication.py`, `tests/edition.py`: the contents test states the
  positive contract: the entries on the contents pages, in reading order, are the preface opener, then for
  each chapter its entry followed by the entries of its sections, and each links to the page it names.
- **Opening and closing kinds.** `book/parts/*.typ`: the whole-book comparison gives every chapter an
  opening kind and a closing kind and is saved under `build/evidence/closing-and-contents/`. Where one kind
  is used in two consecutive chapters, or more than a third of the chapters close on a restatement or a
  maxim, the opening or closing paragraph is rewritten to the rules of `book-chinese-prose`.
- **Whole-book cold read.** After the last edit, readers who did not write the book read it aloud in
  30-page parts, sentence by sentence, for 达 (a reader stumbling on a sentence, a reader who has to read a
  sentence twice, an awkward turn); every finding is settled in `design.md`.
- `publication/acceptance/reviews.toml`: the commands review and the readings.
- `CHANGELOG.md`: one Unreleased entry.

Numbers, commands and their parameters, quoted words, limits, who answers for what, and chapter and table
references stay as they are. No chapter, part or section is renamed; no term is renamed; no name or
quotation is invented.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The change stays inside the requirements of `chinese-prose`, `manuscript-structure` and
`book-publication`; `.openspec.yaml` sets `skip_specs: true`.

## Impact

`book/parts/closing.typ`, `publication/layout/front.typ`, `tests/edition.py`, `tests/test_publication.py`,
the `book/parts/*.typ` files whose opening or closing paragraph is rewritten, `publication/acceptance/reviews.toml`
and `CHANGELOG.md`. The edition is at 213 pages; the ceiling is 256. No release, tag or publication of
`main` is authorized by this Change.
