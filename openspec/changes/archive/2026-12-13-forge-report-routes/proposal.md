## Why

The repository is meant as a model others copy (O243). Two routes a public repository needs are missing. A reader
told that an error is reported through the issue page meets a blank form, so the edition version and the page arrive
in free text or not at all. A security problem has no stated route, although the repository runs verification and
publication jobs and serves downloadable files.

## What Changes

- `.github/ISSUE_TEMPLATE/errata.yml` gives a reader one form whose required fields are the edition's version, the
  page, the text as printed and the correction.
- `SECURITY.md` names GitHub's private vulnerability reporting as the route, lists what to report, separates the
  documented limits from vulnerabilities, and states that one maintainer answers best-effort and a fix ships in a new
  version.
- README.md's errata row names the form rather than asking the reader to write its fields into a blank issue.
- `tests/test_front_door.py` holds the form to the two fields the reader's route promises.

Out of scope: a pull-request template, a second issue form for general questions, and any change to the repository's
GitHub settings. Private vulnerability reporting is already enabled there, read on 2026-12-13.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

`edition-delivery` gains one requirement: an error report carries the edition's version and page. No existing
requirement changes.

## Impact

`.github/ISSUE_TEMPLATE/errata.yml` (new), `SECURITY.md` (new), `README.md`, `tests/test_front_door.py`,
`tests/README.md` and `CHANGELOG.md`. The book, the edition and `CITATION.cff` do not change.
