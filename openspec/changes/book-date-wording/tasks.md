# Tasks: state the recorded edition date in the book's comments

Scope: `book/README.md`, comments in `book/metadata.typ` and `publication/justfile`, `CHANGELOG.md` and this
Change's documents.
Evidence under `build/evidence/book-date-wording/` in the main checkout. Light gates are light work; the
full proof runs as the child of one host ticket.

## 1. Comments and record

- [x] 1.1 Correct `book/README.md`, the comments in `book/metadata.typ` and the `_recorded-date` comment in `publication/justfile`; done when `grep -n "dated by its tag\|tag's date\|tagger date" book/README.md book/metadata.typ` prints nothing and the reader's points are settled.
- [ ] 1.2 Add the `### Changed` entry under Unreleased citing the archive path; done when the front-door changelog citation test passes after the archive.
- [x] 1.3 Commit through the driver; done when the gates pass on the committed head.

## 2. Review, proof and landing

- [x] 2.1 Have a reader who did not write the change read the changed passages and record one commands review and one reading review for the new trees; done when `record-review` passes and `tests/test_acceptance.py` passes on the committed record.
- [ ] 2.2 Run one independent review of the whole change and answer its findings; done when each finding is answered or declined with its reason.
- [ ] 2.3 Archive the Change, run the full proof on the archived head under one host ticket, land, close out, publish `dev` and retire the lane; done when the proof reports pass, `dev` and GitHub `dev` name the archive head, and the lane is retired.
