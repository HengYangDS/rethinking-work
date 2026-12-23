# Tasks: drop inherited PYTHON* variables from the reader environment

Scope: `tests/test_practice_pack.py`. Evidence under `build/evidence/reader-environment/` in the
main checkout. Light gates are light work; the full proof runs as the child of one host ticket.

## 1. Fix and test

- [x] 1.1 Filter inherited `PYTHON*` names in `reader_environment()` and extend the test to patch
      `PYTHONDONTWRITEBYTECODE` and `PYTHONUTF8`. Done when the test fails on the old code and passes
      with the fix.
- [x] 1.2 Run `test_practice_pack` and the light gates, then commit through the driver; done when the
      gates pass on the committed head.

## 2. Proof and landing

- [x] 2.1 Run one independent review of the whole change and answer its findings; done when each
      finding is answered or declined with its reason.
- [x] 2.2 Archive the Change, run the full proof on the archived head under one host ticket, land,
      close out, publish `dev` and retire the lane; done when the proof reports pass, `dev` is
      published and the lane is retired.
