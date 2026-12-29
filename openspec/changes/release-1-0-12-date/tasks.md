# Tasks: release 1.0.12 dated by its tag

Scope: date the 1.0.12 edition by its tag (`v1.0.12`, tagger date 2026-12-30) and re-read the release
PDF. The full proof, landing, publication, the tag move and the release assets are the release
procedure's own steps, not tasks here.

## 1. Date and reading

- [ ] 1.1 Date the `[1.0.12]` section of `CHANGELOG.md` 2026-12-30 and write `CITATION.cff` with the
      `citation` task; done when the light gates pass.
- [ ] 1.2 The release PDF rebuilt with `--input edition=release --input date=2026-12-30` is read (cover,
      edition line, colophon, and its body text against the sampled PDF's) and recorded with
      `record-release`; done when the `[[release]]` entry names that PDF's SHA-256 and
      `tests/test_acceptance.py` passes.

## 2. Verification

- [ ] 2.1 The Change validates strictly and its tasks are complete before the archive.
