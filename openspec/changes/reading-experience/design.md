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

## Settled wordings

- Part maps list chapter titles as the book writes them (`#chapter(...)` in `book/parts/*.typ`): 根 —
  工作是什么、什么变了、什么没变; 一个人 — 先问对问题、知道自己知道什么、建一个够用的模型、有边界的结论、取舍、
  思考的练习; 交出去以后 — 把事交出去、把结果收回来、从头到尾做一遍、把长任务做完、出了错、多个智能体、评测：
  变好了没有、交与收的练习; 一群人 — 为什么还要团队、谁来做，谁负责、写给人，也写给智能体、评审与分歧、沉淀、
  共用的环境、怎样知道变好了、目标与认可、带领、协作的练习; 人本身 — 一个人的成长。
- Reading paths: the four bullets already in `book/front-matter.typ` after the contents, unchanged.
- Running head: `NN 章名 · 节名`; the section is the last level-2 heading on or before the page that starts after
  the chapter's opening page (`publication/layout/style.typ`, `publication-design`).
- Index 上手: the entry `上手` at each chapter's 上手 heading, with one sub-entry named by the chapter title.
- Chapter endings: no fold. The short last pages hold a chapter's closing block; `just diagnostics` reports no
  short pages, and folding would change prose rather than layout.
- Figures: the ten reader figures already share one caption form (`reader-figure`); no edit.

## Review

One independent review (ocr, ucloud-gpt gpt-6.3-astra) read `40d8853..e81b708` on 2026-12-26
(`build/evidence/reading-experience/ocr-review-1.json`): complete, 17 files, 2 comments (both medium). A reader
who did not write the change read the rebuilt PDF (`build/evidence/reading-experience/reader.md`).

- **Part map title in 一个人** (ocr). The map named `<practice-thinking>` 「智能体的练习」, the title of
  `<practice-agent>`; it now reads its own title 「思考的练习」 (`book/manuscript.typ`, fixed at `26e60fb`).
- **Index marks in the running head** (ocr). The head reused the level-2 heading's body, and the 上手 headings
  now carry `#idx(...)`, so each continuation page repeated the mark and the index listed that page too. The
  head now renders the heading as plain text (`publication/layout/style.typ`), and the rebuilt PDF lists one
  page per 上手 section.
- **Part maps, head and index** (reader). Every part map matches its chapters' titles and opening pages; the
  一个人 label was the one error and is fixed. The book's 212 pages were compared page by page with the last
  level-2 heading of their chapter: no mismatch. The ten 上手 sub-entries hold the book's own chapter titles, the
  Pinyin order and each section's first page. A section that starts mid-page names the head from that page's
  top, as the settled rule says. The reader noted that the last sub-entry, 智能体是什么, begins the index's
  third column, away from its parent entry; it stays indented, and the column flow is left as set. The reader
  also noted, outside this change, that the 智能体 map's fourth item points to chapter 16 where `agent.typ` cites
  `<walkthrough>`; the map was not edited here, and the point is left for a later check.
