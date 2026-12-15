# Tasks

Scope: release 1.0.1, the edition that carries the corrections `dev` holds since `v1.0.0`. The full proof, landing,
publication, the tag and the release pages are the release procedure's own steps, not tasks here.

## 1. Version

- [x] 1.1 Set `VERSION` to 1.0.1, give the Changelog a dated `[1.0.1]` section stating what reached readers since
      1.0.0, and write `CITATION.cff` with the `citation` task; done when the light gates pass.
- [x] 1.2 The error-rate sample of this head reads at least 100,000 consecutive layout characters of a PDF whose body
      equals this head's, from pages the earlier samples did not read, counted by CY/T 266; its pages, characters and
      rate are recorded in the design, and every error it finds is corrected with its kind; done when the design
      carries the figures and no counted error is left uncorrected. Result: 51 pages, 45–95, 100,878 characters;
      four errors, 4.2 points, 0.42 per 10,000 (pass); `build/evidence/release-1-0-1/sample/`.

## 2. Verification

- [ ] 2.1 The release PDF built at this head with the release inputs (cover, edition line, colophon, printed blocks) is
      read and recorded with `record-release`; done when the `[[release]]` entry names that PDF's SHA-256 and
      `tests/test_acceptance.py` passes.
- [ ] 2.2 The release Change validates strictly and its tasks are complete before the archive.
