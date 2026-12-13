# Tasks

Scope: release 1.0.0, the final edition, from the head that carries the closed criteria route.

## 1. Version

- [ ] 1.1 Set `VERSION` to 1.0.0, give the Changelog a dated `[1.0.0]` section holding what `Unreleased` carried, and
      write `CITATION.cff` with the `citation` task; done when the light gates pass.
- [ ] 1.2 The error-rate sample of this head reads at least 100,000 consecutive layout characters of a PDF whose body
      equals this head's, from pages the earlier samples did not read, counted by CY/T 266; its pages, characters and
      rate are recorded in the design, and every error it finds is corrected with its kind; done when the design
      carries the figures and no counted error is left uncorrected.
- [ ] 1.3 The release Change validates strictly and its tasks are complete before the archive.

## 2. Verification

- [ ] 2.1 The commands review of the release PDF built at this head with the release inputs (cover, edition line,
      colophon, printed blocks) is recorded, and the owner's reading of that PDF replaces the `[[release]]` entry;
      done when `record-release` has written it and `tests/test_acceptance.py` passes.
- [ ] 2.2 The head passes the full proof; done when `ethos prove --full` reports no required gap.

## 3. Delivery

- [ ] 3.1 The proved head lands on `dev` and `dev` is published to both peers; done when both remotes' `dev` name the
      head.
- [ ] 3.2 `main`, the `v1.0.0` tag and the release pages are made on the owner's word, each step; done when both
      forges' `main` and tag name the head and both release pages carry the two attachments read back by SHA-256.
- [ ] 3.3 The previous release's notes open with the superseded note's form; done when both forges' 0.2.13 pages show
      it. The validation pack and the lane are retired after both peers' jobs are green.

No re-measurement follows (O302, O303); the sample of 1.3 is the one reading the release requires.
