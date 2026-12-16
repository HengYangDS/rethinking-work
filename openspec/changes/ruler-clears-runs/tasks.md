## 1. The fix

- [x] 1.1 Remove the previous run's queries before an `--ask` run writes its own, with the test and the README
      sentence. Complete when the ruler's tests pass and the new case fails without the fix.

## 2. Verify

- [ ] 2.1 Have the commands review of the new `exercises/` tree done by a reader who did not write the change, and
      record it. Complete when `tests/test_acceptance.py` passes with the recorded entry.
- [ ] 2.2 Have the whole change reviewed by a reader that has not seen it, and answer each finding. Complete when
      every finding has its answer.
- [ ] 2.3 Run the full proof on the head through host admission. Complete when every gate passes.
