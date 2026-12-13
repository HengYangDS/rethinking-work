## Why

Four steps of this repository's own procedure run only from scripts kept outside Git, in an editor's ignored
`build/evidence/driver/`: recording a review and a release reading in `publication/acceptance/reviews.toml`, building a
draft whose page counts can be trusted and comparing its chapter pages with an earlier build, and preparing a
release's two attachments. A contributor who clones the repository cannot run them, and nothing tests them. The owner
chose on 2026-12-13 that each such script goes to the owner of what it reads; these four read only this repository.

- `docs/publication-acceptance.md` has the editor record each review "with its declared fields only", and the release
  record the reading "in place of the previous release's", removing the reviews read before this release's trees. The
  record's shape is held by `tests/test_acceptance.py`; the writing is done by hand or by the outside scripts.
- A layout that has not settled makes the compiler warn and gives page numbers of an earlier pass: on 2026-12-01 a
  draft reported 198 pages for a text that settles at 197. `diagnostics` reads whatever PDF is there and cannot tell.
- `pdf` lays the book out on every core; an editor who needs a draft's pages while other work runs has no way to
  give it fewer threads, though the same compile on two threads uses about 1.3 cores (task 2.1).
- Step 5 of the release names the attachments, the archive and a `SHA256SUMS` file, and the forge release is titled
  with the book's title and version; both are made by hand from the archive.

## What Changes

- `publication/acceptance/record.py` writes the record: `review FIELDS` appends the `[[commands]]` and `[[reading]]`
  tables a fields file holds, as written; `release FIELDS` puts the `[[release]]` table in place of the previous one
  and removes every review read before the earliest review of the head's `book/` tree.
- `record-review` and `record-release` run it and then `tests/test_acceptance.py`; when the test fails, the record is
  restored as it was.
- `pdf` takes an optional thread count, removes the previous PDF before it compiles and keeps the compiler's messages
  beside the PDF; `diagnostics` and a new
  `ledger` task, which prints the chapter ledger or only what changed against a baseline ledger, refuse a PDF whose
  compile warned.
- `release-assets` builds the edition and puts its archive and `SHA256SUMS` in `build/artifacts/release/` for a
  release edition only, and prints the release's title.
- The acceptance guide, the publication README and the Changelog name the tasks.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The tasks carry out steps the acceptance guide already orders; no requirement changes, so `.openspec.yaml` sets
`skip_specs: true`.

## Impact

`publication/acceptance/record.py` (new), `publication/justfile`, `tests/test_record.py` (new), `tests/README.md`,
`.config/checks/ruff/ruff.toml`, `docs/publication-acceptance.md`, `publication/README.md` and `CHANGELOG.md`. The book and the edition do not change.
