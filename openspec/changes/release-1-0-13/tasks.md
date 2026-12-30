# Tasks: release 1.0.13

Scope: release the 1.0.12 content as the 1.0.13 edition dated 2026-12-30. The full proof, landing,
publication, the tag and the release page are the release procedure's own steps, not tasks here.

## 1. Version and reading

- [x] 1.1 Set `VERSION` to 1.0.13, name the dated `[1.0.13] - 2026-12-30` Changelog section with the
      archived Change cited, and write `CITATION.cff` with the `citation` task; done when the light gates
      pass.
- [x] 1.2 The release PDF built at this head with `--input edition=release --input date=2026-12-30` is
      read (cover, edition line, colophon, printed blocks, and its text against the recorded 2026-12-30
      PDF) and recorded with `record-release`; done when the `[[release]]` entry names that PDF's SHA-256
      and `tests/test_acceptance.py` passes.

## 2. Verification

- [x] 2.1 The Change validates strictly and its tasks are complete before the archive.
