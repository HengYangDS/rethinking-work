# Edition date from the release record

## Why

`v1.0.12` was signed at 00:18:34 +08:00 on 2026-12-30, after the day its edition was read on. The tag names
`a0f54d47`, whose `CHANGELOG.md` section and `[[release]]` entry record the 2026-12-29 PDF (`6864a58f…`), while
`edition_inputs` dated the tag's build by the tag's signature time and built another PDF (`07491528…`). `just
release-assets` therefore stopped at its digest check on every checkout of the tag, and since ETHOS refuses a moved
release tag, that tag can never carry a release page: a release whose signing slips past midnight is unfixable.

The root cause is that the edition's date was read from the tag's signature time, a moment set when the tag is
signed, instead of from the release record the reading read. The owner asked for the systemic repair and for the
`v1.0.12` release page to be complete (2026-12-30 13:44 and 13:45).

## What Changes

- `edition_inputs` dates a release edition by the version's one dated `## [<VERSION>] - YYYY-MM-DD` section of
  `CHANGELOG.md` — the date the release reading read and the date the `citation` task writes — so the tag's
  checkout builds the same PDF the record names whatever day the tag is signed.
- The pre-tag release build (`just … pdf "" <date>`) refuses a date the version's section does not record, so the
  release reading cannot be of an edition the tag's checkout will not build.
- The guides, the two specs and `CHANGELOG.md` say the release date is the record's; the tag still proves which
  commit the edition is.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `edition-identity`: the release edition's date comes from the version's dated `CHANGELOG.md` section, not from
  the tag's signature date; a tag signed on a later day builds the edition that was read.
- `editorial-acceptance`: the release reading is built for the version's recorded date, and the tag's build is
  held to the digest that reading recorded.

## Impact

`publication/justfile`, `publication/README.md`, `book/README.md`,
`docs/how-the-repository-is-built.md`, `docs/publication-acceptance.md`, `CONTRIBUTING.md`, `CHANGELOG.md`,
`tests/test_practice_pack.py` and `tests/test_publication.py` (one comment). The release procedure's steps stay as
they are, with the recorded date named instead of the tag's. `book/metadata.typ` is untouched: a change under `book/` would move the book tree the
recorded reviews are keyed by, and its comments do not state the tag's date.

After this Change lands, the repository's task run against the `v1.0.12` tag's own tree (release procedure step 5)
builds `6864a58f…`, the PDF its record names, so its two attachments are built from the tag's own tree and its
GitHub release page is created from them, marked not latest, with the supersede note that points to 1.0.13. The tag
itself is not moved, deleted or re-signed, and no other release page changes.
