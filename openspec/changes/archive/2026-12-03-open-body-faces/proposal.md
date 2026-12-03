## Why

The book's body is set in Apple's Songti SC and Charter. Both stand under Apple's licence, Charter's faces carry a
preview-and-print embedding flag, and a runner without macOS's fonts cannot build the edition. The rights notice
therefore has to qualify the delivered PDF with Apple's terms, and the edition's look depends on which Mac builds it.
Open faces with the same line breaks remove both: the PDF embeds only openly licensed fonts, and every runner builds it
from pinned files.

## What Changes

- The body faces become Noto Serif CJK SC (Chinese) and Charis (Latin), both under SIL OFL 1.1; `declared-faces` in
  `publication/layout/style.typ` names them, and the test that holds the PDF to the declared faces reads them there.
- `ci-supply` supplies every font archive that `publication/supply/` names, each by three manifests (its address, its
  place and checksum, its faces' checksums), instead of one Noto archive written into the task. The supply gains the
  two archives; Noto Sans CJK SC keeps its manifests.
- The rights notice lists the two OFL faces in place of the Apple faces, drops the emoji face that no PDF embeds, and
  states what OFL 1.1 says of a document made with its fonts; `publication/README.md` follows.
- The new faces open two faults the layout refuses, a table cell of appendix D that leaves 「量）」 alone on p. 192
  and a justified line on p. 177 opened past the bound. The table's first column gives 0.01 of its share to the third;
  the sentence on p. 177 is reworded as its readers settle.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `layout`: one requirement is added, on openly licensed faces supplied from pinned archives.

## Impact

`publication/layout/style.typ`, `publication/justfile` (`ci-supply`), six manifests under `publication/supply/`,
`publication/rights/third-party-notices.md`, `publication/README.md`, `CHANGELOG.md`, `book/back-matter.typ` (one column
share, one sentence), and `openspec/specs/layout/spec.md` at the archive. The edition keeps 195 pages; every page is
looked at because every page changes face, and the book edit is reviewed and recorded in
`publication/acceptance/reviews.toml`. The Change changes the supply task's code, so one independent review of its whole
change precedes its archive.
