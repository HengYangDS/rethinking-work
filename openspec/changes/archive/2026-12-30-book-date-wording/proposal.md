# State the recorded edition date in the book's comments

## Why

`edition_inputs` (`publication/justfile`) now dates a release edition by the version's one dated
`CHANGELOG.md` section (`openspec/changes/archive/2026-12-30-edition-date-from-record/`). `book/README.md`
and the comments in `book/metadata.typ` still say a release edition is dated by its tag (the tag's date,
or "a tag with no tagger date"), which was the rule before that Change.

## What Changes

- `book/README.md`: the edition is dated by that version's dated `CHANGELOG.md` section, or a draft is
  named by its commit.
- `book/metadata.typ` comments: two comment blocks state the edition-date rule and one the empty-input
  rule; no Typst expression changes, so the built PDF is unchanged.
- `publication/justfile`: the `_recorded-date` comment names "the tag's own build" rather than "the tag's own",
  so the same rule reads without an omitted noun.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: no behaviour changes; `.openspec.yaml` sets `skip_specs: true`.

## Impact

`book/README.md`, comments in `book/metadata.typ` and one comment in `publication/justfile`. The book tree
moves, so the accepted record must carry a commands review and a reading review of the new tree.
