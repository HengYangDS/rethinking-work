# Reading experience: part maps, paths, index and heads

## Why

Two prose Changes (`pilot-chapters` and `deai-chapters-1`, dev at `5cbe5f5`) rewrote eight chapters for a human
voice; the owner asked (2026-12-25) to raise the reading experience as well. One owner sentence names the work:
「整部书看下来……并且进一步提升人类阅读体验」. The layout already has places that help a reader find their
way, but they do not yet work together as a way into the book: a part page takes a `map` that no part gives it
(`publication/layout/style.typ`, `part-page`), the running head names the chapter and not the section a page is
in (`style.typ`, `publication-design`), the four reading paths after the contents are one prose bullet
(`book/front-matter.typ`), and the index points at chapters rather than at the task a reader brings. The rewrite
Changes put these out of scope (`openspec/changes/archive/2026-12-25-deai-chapters-1/design.md`, Non-Goals).

## What Changes

- **Part maps.** Each of the five part pages gives its chapters in the `map` the layout already draws: the
  chapter's question with its number, in the book's own words.
- **Reading paths.** The four paths after the contents stay four; each names its reader and the parts to read in
  order on one line.
- **Running head.** Where a section runs on the page, the head's right side names it after the chapter; where none
  runs, the head stays as it is.
- **Index.** Entries for a chapter's 「上手」 carry the task word beside the chapter, so a reader looking for a
  procedure finds it; the checklists keep their number.
- **Chapter endings.** Where a chapter ends on a page with only a few lines before the next chapter, the layout
  folds the chapter so it ends on the page before, while the edition stays at or below 256 pages.
- **Figures.** Every reader figure keeps one caption form (number, title, description), checked against the
  built PDF.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The layout already carries the places these changes use; the reader-facing requirements stay in
`manuscript-structure` and `reader-exercises`; `.openspec.yaml` sets `skip_specs: true`.

## Impact

`book/front-matter.typ`, `book/manuscript.typ`, the affected `book/parts/*.typ` lines, `book/index.typ`,
`publication/layout/style.typ` and the acceptance records. A separate Change; the rewrite Changes'
rules (`book-chinese-prose`) stay as they are.
