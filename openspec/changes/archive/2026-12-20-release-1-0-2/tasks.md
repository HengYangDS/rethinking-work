# Tasks

Scope: release 1.0.2, the edition that carries the Changes `dev` holds since `v1.0.1`. The full proof, landing,
publication, the tag and the release page are the release procedure's own steps, not tasks here.

## 1. Version

- [x] 1.1 Set `VERSION` to 1.0.2, give the Changelog a dated `[1.0.2]` section stating what reached readers since
      1.0.1, and write `CITATION.cff` with the `citation` task; done when the light gates pass. Result: `41d8e22`,
      then `941713e` (section dated 2026-12-20) and `197053e` (five Fixed entries).
- [x] 1.2 The error-rate sample of this head reads at least 100,000 consecutive layout characters of a PDF whose body
      equals this head's; its pages, characters and rate are recorded in the design, and every error it finds is
      corrected with its kind; done when the design carries the figures and no counted error is left uncorrected.
      Result: 51 pages, 30–80, 100,878 characters of the release PDF of `941713e`; five errors, 10 points, 0.99 per
      10,000 (pass); repaired in `197053e`, the rebuilt PDF read at the five places;
      `build/evidence/release-1-0-2/sample/`.

## 2. Verification

- [x] 2.1 The release PDF built at this head with the release inputs (cover, edition line, colophon, printed blocks) is
      read and recorded with `record-release`; done when the `[[release]]` entry names that PDF's SHA-256 and
      `tests/test_acceptance.py` passes. Result: 211 pages at `42affe3`, SHA-256 `a19f0edd…`, read by the owner
      with no finding.
- [x] 2.2 The release Change validates strictly and its tasks are complete before the archive.
