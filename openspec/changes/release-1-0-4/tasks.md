# Tasks: release 1.0.4

Scope: release 1.0.4, the edition that carries the Changes since `v1.0.3`: `r65-screen-surface`,
`rebind-ethos-beta-18`, `page-range-refusal`, `reader-environment-python-vars` and
`changelog-small-fixes`. The full proof, landing, publication, the tag and the release page are the
release procedure's own steps, not tasks here.

## 1. Version

- [x] 1.1 Set `VERSION` to 1.0.4, give the Changelog a dated `[1.0.4]` section stating what reached
      readers since 1.0.3 with citations to the archived Changes, and write `CITATION.cff` with the
      `citation` task; done when the light gates pass.
- [x] 1.2 State, for the error-rate sample of this head, the reuse of the 1.0.3 sample because the
      book tree is unchanged; done when the design states it and the extracted text comparison
      shows the body text unchanged.

## 2. Verification

- [x] 2.1 The release PDF built at this head with the release inputs (cover, edition line, colophon,
      printed blocks) is read and recorded with `record-release`; done when the `[[release]]` entry
      names that PDF's SHA-256 and `tests/test_acceptance.py` passes.
- [x] 2.2 The release Change validates strictly and its tasks are complete before the archive.
