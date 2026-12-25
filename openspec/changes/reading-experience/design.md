# Design: reading experience: part maps, paths, index and heads

## Context

See [proposal.md](proposal.md). Baseline `dev` at `5cbe5f5`, 211 pages (`build/evidence/deai-chapters-1/ledger.txt`).
The layout's part page already takes `map` (`publication/layout/style.typ`, `part-page`), and `manuscript.typ`'s
part records carry `asks` and `hint` but no `map`. The running head is built in `style.typ`'s
`publication-design` from `<chapter-navigation>` and `<part-opening>`. The four reading paths sit in
`book/front-matter.typ`'s front matter, after the contents. The index is `#book-index(index-keys)` in
`book/back-matter.typ`.

## Goals / Non-Goals

**Goals:**

- A reader can find a way into the book from the contents alone: each part says what its chapters ask, each path
  says what to read in what order.
- A reader who opens a page mid-chapter sees in the head which section the page is in.
- An index entry for a hands-on procedure names the task it serves.
- No chapter ends on a page with a sliver of text; the page ceiling stays 256.

**Non-Goals:**

- Merging or renaming chapters, parts or terms; changing the prose; a new gate or threshold; release, tag, `main`
  or any paid run.

## Decisions

- **Inventory first.** Every item is checked against the built PDF and the sources before it is edited: the
  page each part page falls on, the lines each reading path takes, the section boundaries in `query(heading)` on
  a page, the 上手 marks in `book/parts/*.typ` and `index.keys`, the free lines on each chapter's last page
  (`just diagnostics`), and the reader figure captions. An item the inventory cannot place is dropped and named
  here.
- **Words are the book's own.** Part maps quote each chapter's question from its title section or `manuscript.typ`
  record; paths name parts by `#partref`, not by new names.
- **Layout changes stay declarative.** The head change is in `style.typ`'s `publication-design`; the part map uses
  the existing `map` parameter; no page-geometry change beyond the folding that keeps a chapter's last page.
- **The layout rules stay the judge.** `just diagnostics` and `just test` must pass on the lane's head; the ledger
  records the page count before and after (`<root>/build/evidence/reading-experience/`).

## Risks / Trade-offs

- [A part map grows the front matter past the ceiling] → the ledger is taken after each batch; the ceiling is
  256 pages and the baseline 211.
- [A running head with a section name crowds the line] → the head is measured against the head rule
  (`paragraph starts`, `closing mark` diagnostics) on the built PDF; if it crowds, only sections on the opening
  page stay.
- [Index words change a sort key] → `book-index` refuses a mark without a key; the key is added with the mark.
- [Folding a chapter moves every later page] → the ledger is read again after the fold; references are checked.

## Review

Pending: the inventory and its decisions are answered here before the edits, then one independent review (ocr)
and a reader of the changed passages.
