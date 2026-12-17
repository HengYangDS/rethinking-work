## 1. The fixes

- [x] 1.1 Read only body lines in the split-code check — the page's lines after the running head, with a last
      all-digit line dropped — in both the block scan and the parted-command scan, and follow a split block's
      lines in order onto the next page, with cases for the numeric last line, the heredoc continuation, the
      whole-block shared prefix, a multi-line next page, a parted command under a numeric footer and a page
      without a number. Complete when the cases fail on the old function and pass on the new one.
- [x] 1.2 Drop the length floor in the loose-line check, with cases for a two-ideograph word, a one-ideograph
      word with marks and a word in two runs. Complete when the cases pass and the check on the 6a6e77e build
      reports nothing opened.
- [x] 1.3 Allow whitespace around the pack-code fence and add a Vale case where prose between two pack blocks
      is read and code inside a call is not. Complete when the case fails under the old pattern and the Vale
      cases pass.
- [x] 1.4 Add 下 to the 头一 lookbehind and 点 to the practice rule's 一 branch, add the book's 回 verbs, factor
      the shared lookahead, and state the chinese-prose scenario's contexts. Complete when the Vale cases and
      `openspec validate --strict` pass.
- [x] 1.5 Print both the `thin` and the `parted` list of the split-code rule in the page report, with its
      expected outputs. Complete when `tests/test_diagnostics.py` passes.
- [x] 1.6 Correct the wrong wordings in the archived `third-audit-fixes` proposal, design and spec delta, and
      record the corrections in this Change. Complete when `openspec validate --strict` passes.

## 2. Verify

- [x] 2.1 Have the whole change reviewed by a reader that has not seen it, and answer each finding. Complete
      when every finding has its answer.
- [x] 2.2 Build the edition and run the full proof on the head through host admission. Complete when the build
      has no more pages than the ceiling and every gate passes.
