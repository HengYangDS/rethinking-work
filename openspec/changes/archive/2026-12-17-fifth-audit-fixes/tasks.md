## 1. The fixes

- [x] 1.1 Match a code block's line only where the printed body line starts it, in the block and parted scans,
      with a case whose first page holds a lead-in sentence naming the command. Complete when the case fails on
      the old function and passes on the new one.
- [x] 1.2 Add the half-width parenthesis patterns to the half-width-punctuation rule, with cases, and narrow
      the 大半 pattern, with a case ending a heading and a list item. Complete when the Vale cases pass and the
      new cases fail under the old rules.
- [x] 1.3 Correct the two archived sentences that still describe 头一 as left to the reader. Complete when
      `openspec validate --strict` passes and the sentence matches the spec scenario.

## 2. Verify

- [x] 2.1 Have the whole change reviewed by a reader that has not seen it, and answer each finding. Complete when
      every finding has its answer.
- [x] 2.2 Build the edition and run the full proof on the head through host admission. Complete when the build
      has no more pages than the ceiling and every gate passes.
