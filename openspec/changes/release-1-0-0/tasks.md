# Tasks

Scope: release 1.0.0, the final edition, from the head that carries the closed criteria route. Landing, publication,
the tag and the release pages are the release procedure's lifecycle steps, not tasks here.

## 1. Version

- [x] 1.1 Set `VERSION` to 1.0.0, give the Changelog a dated `[1.0.0]` section holding what `Unreleased` carried, and
      write `CITATION.cff` with the `citation` task; done when the light gates pass.
- [x] 1.2 The error-rate sample of this head reads at least 100,000 consecutive layout characters of a PDF whose body
      equals this head's, from pages the earlier samples did not read, counted by CY/T 266; its pages, characters and
      rate are recorded in the design, and every error it finds is corrected with its kind; done when the design
      carries the figures and no counted error is left uncorrected. Result: 51 pages, 107–157, 100,878 characters;
      four errors, 5.1 points, 0.51 per 10,000 (pass); `build/evidence/error-rate-sample/run-070a1a6045a5/`.
- [x] 1.3 The release Change validates strictly and its tasks are complete before the archive.

## 2. Verification

- [x] 2.1 The commands review of the release PDF built at this head with the release inputs (cover, edition line,
      colophon, printed blocks) is recorded, and the owner's reading of that PDF replaces the `[[release]]` entry;
      done when `record-release` has written it and `tests/test_acceptance.py` passes.
- [ ] 2.2 The archive head passes the full proof; done when `ethos prove --full` reports no required gap.
