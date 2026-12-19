## 1. Manuscript

- [x] 1.1 Read each open point of `book/` again on the current head and fix each confirmed one; record each declined
      one in the design with its reason. Complete when every `book/` point has its answer.
- [x] 1.2 Read each open point of `exercises/` and `publication/notes/` again and fix each confirmed one, with a test
      in `tests/test_exercises.py` or `tests/test_model_ruler.py` where the point names an unchecked result. Complete
      when every such point has its answer and each new test fails on the old file.

## 2. Layout and tests

- [x] 2.1 Fix the open points of `publication/layout/`, `tests/test_model_ruler.py` and `tests/test_rights.py`, and
      the three side findings. Complete when every point has its answer and each code fix has a test or specimen
      that fails on the old code.

## 3. Specifications

- [x] 3.1 Restate, in the deltas of `editorial-acceptance`, `layout`, `manuscript-structure` and `reader-exercises`,
      each requirement whose text differs from the check, or bring the check to the requirement. Complete when
      `openspec validate reserved-point-fixes --strict` passes.

## 4. Verify

- [ ] 4.1 Build the edition, check its page count against the ceiling and run the page diagnostics. Complete when
      the edition has at most 256 pages and the page report shows no layout rule broken.
- [ ] 4.2 Have the whole change reviewed by a reader that has not seen it, and answer each finding. Complete when
      every finding has its answer.
- [ ] 4.3 Record the reading of the changed `book/` passages and the commands review of the head, each by a reader
      who did not write it, through `record-review`. Complete when `tests/test_acceptance.py` passes.
- [ ] 4.4 Run the full proof on the head through host admission. Complete when every gate passes.
