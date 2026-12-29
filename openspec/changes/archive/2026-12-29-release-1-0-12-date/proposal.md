# Release 1.0.12 dated by its tag

## Why

`v1.0.12` was signed and pushed at 00:18:34 +08:00 on 2026-12-30. The repository's own rule is that the
edition is dated by its tag: a clean checkout of the commit a signed tag names builds the release edition
with that tag's date. The release PDF read and recorded on 2026-12-29 was built with
`--input date=2026-12-29` (SHA-256 `6864a58f…`), while the tag builds the same text dated 2026-12-30
(SHA-256 `07491528…`). `just release-assets` refuses that mismatch, and the release reading names a PDF
the tag does not build.

## What Changes

- `CHANGELOG.md` dates the `[1.0.12]` section 2026-12-30; `CITATION.cff` is written with the `citation`
  task for that date.
- The release PDF is rebuilt with `--input edition=release --input date=2026-12-30`, read on its cover
  and colophon (edition line 2026 年 12 月 30 日), and recorded with `record-release`; the body text
  equals the sampled PDF's.
- The Change validates strictly and is archived.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: the date is edition metadata, not a requirement.

## Impact

`CHANGELOG.md`, `CITATION.cff`, `publication/acceptance/reviews.toml`. After landing, the release tag
`v1.0.12` is re-created at the new accepted head with `ethos land --retag`, the three refs are published
again, and the release assets are built at the tag.
