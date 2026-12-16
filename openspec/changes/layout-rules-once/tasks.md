## 1. One copy of the rules

- [x] 1.1 Rename the page diagnostics module to `page_diagnostics.py` and write the five shared rules, their facts and
      their declarations there once; have `tests/test_layout.py` and `tests/edition.py` use them. Complete when
      `tests/test_diagnostics.py` passes with its expectations unchanged and no rule body remains in the test.
- [x] 1.2 Have the tests import the module by its package path from the root pytest declares, and hold
      `publication/` in the standard-library test. Complete when that test passes and ty, with no setting of its own,
      reports no diagnostic that `dev` does not.

## 2. Verify

- [ ] 2.1 Have the whole change reviewed by a reader that has not seen it, and answer each finding in the change or in
      this design. Complete when every finding has its answer.
- [ ] 2.2 Run the full proof on the head through host admission. Complete when every gate passes, `test_layout.py`
      among them.
