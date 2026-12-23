# Tasks: record the two 2026-12-23 fixes in CHANGELOG.md

Scope: `CHANGELOG.md` and this Change's documents. Evidence under `build/evidence/changelog-small-fixes/` in
the main checkout. Light gates are light work; the full proof runs as the child of one host ticket.

## 1. Entry and check

- [ ] 1.1 Add the two `### Fixed` entries under Unreleased citing both archived Changes; done when
      `tests/test_front_door.py`'s changelog citation test and the light gates pass.
- [ ] 1.2 Commit through the driver; done when the gates pass on the committed head.

## 2. Proof and landing

- [ ] 2.1 Run one independent review of the whole change and answer its findings; done when each
      finding is answered or declined with its reason.
- [ ] 2.2 Archive the Change, run the full proof on the archived head under one host ticket, land,
      close out, publish `dev` and retire the lane; done when the proof reports pass, `dev` is
      published and the lane is retired.
