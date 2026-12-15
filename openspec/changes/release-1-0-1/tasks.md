# Tasks

Scope: release 1.0.1, the edition that carries the corrections `dev` holds since `v1.0.0`. The full proof, landing,
publication, the tag and the release pages are the release procedure's own steps, not tasks here.

## 1. Version

- [ ] 1.1 Set `VERSION` to 1.0.1, give the Changelog a dated `[1.0.1]` section stating what reached readers since
      1.0.0, and write `CITATION.cff` with the `citation` task; done when the light gates pass.

## 2. Verification

- [ ] 2.1 The release PDF built at this head with the release inputs (cover, edition line, colophon, printed blocks) is
      read and recorded with `record-release`; done when the `[[release]]` entry names that PDF's SHA-256 and
      `tests/test_acceptance.py` passes.
- [ ] 2.2 The release Change validates strictly and its tasks are complete before the archive.
