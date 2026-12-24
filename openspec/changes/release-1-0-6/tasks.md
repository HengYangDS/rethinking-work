# Tasks: release 1.0.6

Scope: release 1.0.6, the edition that carries the Change since `v1.0.5`: `skill-ethos-version`. The full proof,
landing, publication, the tag and the release page are the release procedure's own steps, not tasks here.

## 1. Version

- [ ] 1.1 Set `VERSION` to 1.0.6, give the Changelog a dated `[1.0.6]` section with the archived Change cited, and
      write `CITATION.cff` with the `citation` task; done when the light gates pass.
- [ ] 1.2 State, for the error-rate sample of this head, the reuse of the 1.0.5 sample because the book tree is
      unchanged; done when the design states it and the extracted text comparison shows the body text unchanged.

## 2. Verification

- [ ] 2.1 The release PDF built at this head with the release inputs (cover, edition line, colophon, printed blocks)
      is read and recorded with `record-release`; done when the `[[release]]` entry names that PDF's SHA-256 and
      `tests/test_acceptance.py` passes.
- [ ] 2.2 The release Change validates strictly and its tasks are complete before the archive.
