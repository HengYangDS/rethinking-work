# Tasks: edition date from the release record

## 1. The date comes from the record

- [x] 1.1 `edition_inputs` dates a release edition by the version's one dated `CHANGELOG.md` section, and `pdf`'s
      release build refuses a date that section does not record; done when `just --evaluate edition_inputs` gives the
      recorded date at a signed tag and the fixture cases in `tests/test_practice_pack.py` pass.
- [x] 1.2 The guides, `book/metadata.typ`'s comments, `publication/README.md`, `book/README.md`,
      `docs/publication-acceptance.md`, `CONTRIBUTING.md`, the two spec deltas and `CHANGELOG.md` name the recorded
      date as the release edition's; done when the light gates pass.

## 2. Verification

- [ ] 2.1 The Change validates strictly and its tasks are complete before the archive.
- [ ] 2.2 The full proof passes on the archived head.
