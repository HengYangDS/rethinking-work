# Release 1.0.13

## Why

`v1.0.12` was signed at 00:18:34 +08:00 on 2026-12-30, so the tag dates its edition 2026-12-30, while the
record in the commit the tag names (`a0f54d47`) is dated 2026-12-29: its `CHANGELOG.md` section and its
`[[release]]` reading name the 2026-12-29 PDF (`6864a58f…`), not the PDF the tag builds (`07491528…`).
`just release-assets` runs on the tag checkout and compares the tag-built PDF with the record in the tag's
tree, so the tag can never pass its own check, and ETHOS refuses to move or delete a release tag. The
owner said 「发 1.0.13」 on 2026-12-30 at 09:05.

## What Changes

- `VERSION` becomes 1.0.13, the `CHANGELOG.md` section dated 2026-12-30 names 1.0.13 (1.0.12 was never
  released), and `CITATION.cff` is written with the `citation` task.
- The release PDF built at this head dated 2026-12-30 (edition 1.0.13) is read and recorded by
  `record-release` with its SHA-256.
- The 1.0.13 edition archive carries that PDF and the exercises of this head.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: the book text and its requirements are unchanged since `v1.0.11`; `skip_specs` records that this
release adds none.

## Impact

`VERSION`, `CHANGELOG.md`, `CITATION.cff`, `publication/acceptance/reviews.toml`. The release follows
`docs/publication-acceptance.md` ("Release") and is recorded by Git, the tag and the forge. The tag
`v1.0.12` stays on the peer without a release page.
