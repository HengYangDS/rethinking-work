# Tasks: edition date from the release record

## 1. The date comes from the record

- [x] 1.1 `edition_inputs` dates a release edition by the version's one dated `CHANGELOG.md` section, and `pdf`'s
      release build refuses a date that section does not record; done when `just --evaluate edition_inputs` gives the
      recorded date at a signed tag and the fixture cases in `tests/test_practice_pack.py` pass.
- [x] 1.2 The guides, `publication/README.md`, `docs/publication-acceptance.md`, `CONTRIBUTING.md`, the two spec
      deltas and `CHANGELOG.md` name the recorded date as the release edition's; done when the light gates pass.
      Nothing under `book/` changes, so `book/README.md` and `book/metadata.typ`'s comments keep the old wording until
      the next Change that changes `book/`.

## 2. Verification

- [x] 2.1 The Change validates strictly and its tasks are complete before the archive; the full proof runs on
      the archived head as the lane's next step.
