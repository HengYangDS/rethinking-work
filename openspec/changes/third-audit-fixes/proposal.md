## Why

A third audit of the whole repository at 1b4ce5b, by a reader that had not seen it, found eight points; each was
checked against the code, the 8f501c3 build or a small specimen before this Change:

- The prose check skips every line after a `#pack-code` block up to the next code fence: 40 lines, about 2.3% of the
  book. The block closes with ` ```) `, which Markdown reads as a fence that opens another block. A word placed
  after such a block passes; the same word in a file of its own is found.
- The loose-line check measures a word only when it holds two runs of ideographs, so a word of ideographs alone, the
  one set between two inline commands, is never measured. 一行写明 on page 114 of the 8f501c3 build opens 0.055 em
  against the bound of 0.05 em and passes.
- The prose gate reads `book/` and not the figures' text in `diagrams/`, which the specification counts as book source.
- Three word rules still flag ordinary words: 分担着 and 负担着 as 担着, 回头一看 and 从头一步 as 头一, 先练一练手 and
  苦练一年 as a practice reference.
- The split-code check takes a block as whole when its last line appears anywhere on its first page from its first
  line; a heredoc names its closing word on that first line, so a heredoc split seven lines and one passes.
- `pyproject.toml` declares a hatchling build and a hatch version source that nothing uses: the project is never built
  (`package = false`), and uv gives the same lock and environment without them.
- `tests/edition.py` declares the opening marks a second time beside the diagnostics' declaration that it takes in.
- Lines end with 第 before a Chinese numeral (17 in the 8f501c3 build), while the layout's comment says only that a
  number keeps 第; the rule boxes Arabic numerals, and the specification names a range such as 第 2～3 周.

## What Changes

- Vale skips a `#pack-code` call whole as code, with a case that reads the prose after one.
- The prose gate reads `book/` and `diagrams/`.
- 担着 passes after 分 and 负; 头一 is found as an ordinal, before a measure word; a practice reference is not taken in
  练一练 or before a span of time. Each with cases.
- The loose-line check measures a word of ideographs alone, and page 114's sentence sets its command in brackets, so
  the line no longer opens.
- The split-code check looks for a block's last line below the others.
- The unused build tables and the second opening-marks declaration go.
- The 第 rule stays as declared; see the design.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `chinese-prose`: the decided wording is read in the figures too, after a pack command block, and passes an ordinary
  word that holds a replaced word's characters.
- `layout`: a word of ideographs alone is measured for the loose-line bound, and a split code block is found whatever
  its first line holds.

## Impact

`.config/checks/vale/` (`vale.ini`, `styles/book/decided-terms.yml`, `styles/book/derived-practice-references.yml`,
`tests/book.test.yml`), `publication/justfile` (`prose-check`), `publication/diagnostics/page_diagnostics.py`,
`pyproject.toml`, `tests/edition.py`, `tests/test_diagnostics.py`, `publication/acceptance/reviews.toml`,
`book/parts/run.typ` (one sentence) and `CHANGELOG.md`. The book's PDF changes in that paragraph on page 114; the full
proof's layout tests and page ceiling hold it.
