## Why

A second audit of the whole repository at d2fbc9a, by a reader that had not seen it, found nine points; each was
checked against the code, the 1.0.1 release PDF or a small build before this Change:

- The prose check skips about 4% of the book's text. Vale splits `TokenIgnores` at commas, so the one pattern meant to
  skip the 原话 box becomes two, and the second, `\[[^\]]*\]\)`, skips every `[…])`: every other sample box, figure
  description and last table cell. A word the book replaced, set in a 样本 box or a figure caption, passes.
- "第 2～3 周" breaks before 周 in the reading-paths table of the 1.0.1 PDF (a line ends "第 2～3", the next begins
  "周共读"), although the layout's comment says that the range and its unit stay one piece.
- A paragraph that ends with a colon after a quotation run, such as `book/parts/memory.typ`'s "…（比如“空值为什么不补零？”）：",
  is not kept with the block it introduces: the run ends with a word joiner, which `trim` keeps, so the colon is not
  the text's last character.
- Three word rules flag correct Chinese (能碰 in 可能碰到, 头一 in 开头一段, 担着 in 承担着; 练一 in 先练一下), and the
  reference rules stop at 附录 D and 练四.
- Figure 7 (`diagrams/collaboration.typ`) is 464.9 pt wide in a 451.5 pt text block; the other ten fit.
- The coverage settings omit every template with the comment that no test runs one, while the ruler's tests run
  `model_ruler.py`.
- No test runs the release hash check (`_read-pdf`).
- The `"link targets"` fact and the diagnostics fixture's `measure-chars` are declared and never read.
- Six threads make the first call to the cached `pdf_tools()` at once; calls that overlap each miss the cache and
  resolve the tools through Homebrew Bundle.

## What Changes

- `vale.ini` writes the comma of its 原话 pattern as `\x2C`; a test case reads a two-paragraph 样本 box.
- The layout keeps `第 N～M 周` (and 年, 月, 日) in one box; a specimen test holds the range and its unit together.
  The reading-paths table (`book/back-matter.typ`) sets its columns at 0.74 / 0.5 / 2.2 / 1.56 parts instead of
  0.85 / 0.4 / 2.15 / 1.6, so that 一个人自读 and 四周（共读） each stand on one line, no line of the table holds one
  character, and the book keeps 200 pages.
- `introduces` drops the word joiner before it reads the colon; a specimen test moves a quoted lead-in with its block.
- The three word rules take lookbehinds for the words that hold their characters, the practice rule reaches a ninth
  practice and skips 先练一下, the appendix rule reaches any letter, each with cases that pass and alert.
- Figure 7's gap narrows from 10 mm to 6 mm (442.2 pt); a test measures every diagram against the text width.
- Coverage omits only `exercises/templates/eval/zero_task.py`, with the comment corrected.
- The edition archive test checks that `_read-pdf` refuses a wrong recorded hash and accepts the right one.
- The two unread declarations go; `build()` resolves the PDF tools once before the reads start.
- Not changed: the book's text, the exercises. The table's column widths change the `book/` tree, so the head takes a
  reading of the table and a commands review of the new tree.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `layout`: a lead-in is found after a run of marks, and a number keeps its date or week unit.
- `manuscript-structure`: a figure stands within the text block.
- `chinese-prose`: the declared style reads every sample box but a speaker's words.

## Impact

`.config/checks/vale/` (`vale.ini`, three rules, the tests), `.config/checks/coverage/coverage.toml`,
`publication/layout/style.typ`, `diagrams/collaboration.typ`, `book/back-matter.typ` (column widths only),
`publication/acceptance/reviews.toml`, `tests/edition.py`, `tests/test_layout.py`,
`tests/test_practice_pack.py`, the diagnostics fixture and `CHANGELOG.md`. The book's PDF changes on page 96 (figure 7)
and wherever a week range or a quoted lead-in falls at a line end or a page foot; the full proof's layout tests hold it.
