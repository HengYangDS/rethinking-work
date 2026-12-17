## 1. The fixes

- [x] 1.1 Skip a `#pack-code` call as code, read `diagrams/` in the prose gate, and narrow the three word rules, with
      their cases. Complete when the Vale cases pass, the pack-code case fails under the old configuration, and the
      book and `diagrams/` pass.
- [x] 1.2 Measure a word of ideographs alone for the loose-line bound and find a split heredoc, with a case each, and
      reword page 114's sentence. Complete when both cases pass, each fails without its fix, and the sentence set alone
      opens no line.
- [x] 1.3 Remove the unused build tables and the second opening-marks declaration. Complete when `uv lock --check`
      passes and no reader of either remains.

## 2. Verify

- [ ] 2.1 Have the whole change reviewed by a reader that has not seen it, and answer each finding. Complete when
      every finding has its answer.
- [ ] 2.2 Have the changed page read and the new `book/` tree's commands reviewed by a reader who did not write the
      change, and record both. Complete when `tests/test_acceptance.py` passes with the recorded entries.
- [ ] 2.3 Build the edition and run the full proof on the head through host admission. Complete when the build has no
      more pages than the ceiling and every gate passes.
