# Tasks

## 1. The 1.0.1 record

- [x] 1.1 `CHANGELOG.md` dates 1.0.1 to 2026-12-16 and names the chapters each correction touched; done when the readings' sentence names chapters 9, 13 and 18 and Appendix D, the sample's sentence names chapters 9 and 13, and `git diff v1.0.0 v1.0.1 -- book/` supports both.
- [x] 1.2 `CITATION.cff` carries the corrected date; done when `just --justfile publication/justfile citation` writes no difference and `tests/test_front_door.py` passes.

## 2. The release step

- [x] 2.1 `docs/publication-acceptance.md` release step 1 dates the section to the day the tag is to be made; done when the step says so and gives its reason, and `openspec validate --all --strict` passes.
