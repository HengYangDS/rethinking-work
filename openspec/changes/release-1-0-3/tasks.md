# Tasks

Scope: release 1.0.3, the edition that carries the Change `review-remediation` since `v1.0.2`. The full proof,
landing, publication, the tag and the release page are the release procedure's own steps, not tasks here.

## 1. Version

- [x] 1.1 Set `VERSION` to 1.0.3, give the Changelog a dated `[1.0.3]` section stating what reached readers since
      1.0.2, and write `CITATION.cff` with the `citation` task; done when the light gates pass. Result: `9f51c9e`;
      the whole check passed.
- [x] 1.2 State, for the error-rate sample of this head, the binding that reuses the 1.0.2 sample: the release PDF's
      body text is the text 1.0.2 shipped; done when the design states the reuse and the comparison showing the body
      text unchanged. Result: the extracted text of the 1.0.3 PDF (`d85f2381…`) and the 1.0.2 release PDF differs
      only at the two edition lines; recorded in the design.

## 2. Verification

- [x] 2.1 The release PDF built at this head with the release inputs (cover, edition line, colophon, printed blocks)
      is read and recorded with `record-release`; done when the `[[release]]` entry names that PDF's SHA-256 and
      `tests/test_acceptance.py` passes. Result: read by the owner with no finding (`2026-12-21T07:25:28+08:00`);
      `record-release` recorded `d85f2381…` and `tests/test_acceptance.py` passed (15 passed).
- [x] 2.2 The release Change validates strictly and its tasks are complete before the archive.
