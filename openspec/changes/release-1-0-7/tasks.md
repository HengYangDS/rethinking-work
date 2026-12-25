# Tasks: release 1.0.7

Scope: release 1.0.7, the edition that carries the Changes since `v1.0.6`: `deai-prose`, `pilot-chapters`,
`deai-chapters-1` and `reading-experience`. The full proof, landing, publication, the tag and the release page are
the release procedure's own steps, not tasks here.

## 1. Version

- [ ] 1.1 Set `VERSION` to 1.0.7, give the Changelog a dated `[1.0.7]` section with the archived Changes cited, and
      write `CITATION.cff` with the `citation` task; done when the light gates pass.
- [ ] 1.2 The error-rate sample of this head reads at least 100,000 consecutive layout characters of a PDF whose body
      equals this head's; its pages, characters and rate are recorded in the design, and every error it finds is
      corrected with its kind; done when the design carries the figures and no counted error is left uncorrected.

## 2. Verification

- [ ] 2.1 The release PDF built at this head with the release inputs (cover, edition line, colophon, printed blocks)
      is read and recorded with `record-release`; done when the `[[release]]` entry names that PDF's SHA-256 and
      `tests/test_acceptance.py` passes.
- [ ] 2.2 The release Change validates strictly and its tasks are complete before the archive.
