# Proposal

## Why

The retest of group 1 on dev head `24b16f8` (two families, six readers each; exchange of grounds on 2026-12-13)
judged 构4 unmet in both families. Each family counted three repeated expansions and one premise stated after its
conclusion:

- Both: page 2's 「做出来与弄明白由此分开」 paragraph and page 11's 「两个速度」 argue the same point, each in a
  paragraph of its own; and page 2's 「工作可以交给智能体，责任和弄明白却交不出去」 precedes the two bases that page
  14 itself names for the responsibility half (「后果落不到它身上」, 「谁决定，谁负责」), in another paragraph.
- One family also counted pages 16 and 73 (cost) and pages 22 and 94 (retelling); the other also counted pages 44 and
  53 and pages 12–13 and 99.

The first repair for this group (`argument-skeleton-repair`, archived) treated the places an earlier reading had
named; the class it belongs to — one point argued in two places — stayed. This Change treats the class: the point
is argued once, and every other place cites it.

## What Changes

- Page 2, first paragraph: the sentence that names the core contradiction keeps all three of its components (the
  criterion 意3 reads its 点明处 there); the account of the past — the era when making something implied
  understanding it, its scripted-report exception, and the repeated pointer to chapter 3's four problems — leaves,
  because chapter 3's 「两个速度」 argues it with this chapter's own example.
- Page 2, fourth paragraph: 「工作可以交给智能体，责任和弄明白却交不出去」 stays, and the two bases page 14 names
  for it are written in the same paragraph, before it. The choice between this form and dropping the sentence was put
  to an unseen reader before the edit; the design records the choice and its reason.
- Page 73: cost keeps the one thing this section adds (a cap not yet set is set first) and takes the rest from
  chapter 3's table 3 by citation.
- Page 22: the retelling point cites chapter 15 instead of arguing it a second time.
- Page 53: the report-against-records rule cites chapter 9's fifth item instead of repeating its example.
- Page 99: the two places verification stops are named, and the three conditions chapter 3 sets for the check are
  cited, not relisted.

Every new sentence restates what the book already says; nothing new is claimed.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. This is an editorial revision of the manuscript; it changes no requirement of `book-argument`,
`manuscript-structure` or `chinese-prose`.

## Impact

Five files under `book/`: `front-matter.typ`, `parts/knowing.typ`, `parts/first.typ`, `parts/boundaries.typ`,
`parts/verify.typ`; and the commands review and the reading recorded in `publication/acceptance/reviews.toml`. The
edition keeps at most 200 pages and no chapter gains a page. No layout, test or exercise changes. The retest covers
构4 and the items these pages carry (构1, 构2, 构5, 意1, 意3, 意4, 意6, 读6, 文1, 准3); it is dispatched by the
measuring session after this Change lands on dev.
