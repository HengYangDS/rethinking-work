## Why

The author asked (2026-12-03) whether 「做法卡」 and names like it read as machine-made, since people do not usually
speak so. Two readers judged every name the book gives itself (box titles, section names, the index and glossary
terms) against standard written Chinese. Three are not standard: 做法卡 names a physical card where the box is a list
of points; 冻结时刻 uses 冻结, which in Chinese freezes funds or accounts, for the moment data is restored to; and
转述有损 uses 有损, which takes an object in Chinese, as a predicate alone. The others stand.

## What Changes

- 做法卡 becomes 要点 in the text, the box titles (「要点：责任」), the glossary and the index; the measure word 张
  becomes 份 where the boxes are counted.
- 冻结时刻 becomes 截止时点, the word the book already prints in chapter 17's quoted runs, in the text, the glossary,
  the index, figure 3 and the practice pack's transfer cases; 「在冻结之前」 in the first practice follows it.
- 转述有损 becomes 转述走样 in the text, the index and figure 2.
- The book style's decided terms name the three old words with their replacements, so the prose check refuses them.
- Chapter 18's command that creates the unattended task opens its own code block, so p. 113 no longer ends in a thin
  piece of a block.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The requirement that the book's prose keeps its decided wording already covers a replaced word; its declared
style gains three entries.

## Impact

Files under `book/` (twelve), `diagrams/derivation.typ`, `diagrams/reconcile.typ`,
`exercises/assessment/transfer-cases.zh.md`, `.config/checks/vale/styles/book/decided-terms.yml`, a comment in
`publication/layout/style.typ`, and `CHANGELOG.md`. The edition keeps 199 pages; 35 pages change. The commands review
and the reading of the changed passages are recorded in `publication/acceptance/reviews.toml` before the archive.
Figures in the second half are a separate Change (`second-half-figures`), which drops its own copy of the p. 113 split
when it is rebased.
