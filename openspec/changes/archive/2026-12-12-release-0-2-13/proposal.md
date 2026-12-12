## Why

The owner's word to release 0.2.13 came on 2026-12-12. Since 0.2.12 the book changed by one line: the callout
that gives the five lines of a cycle's goal is titled 「目标模板」, not 「目标卡」, the last place where the
card-noun construction the earlier edition removed survived. Its commands review and reading are recorded for the
head's `book/` tree (`openspec/changes/editorial-wording/`), so this release carries that edition on the 0.2 line.

## What Changes

- `VERSION` becomes 0.2.13, the next release on the 0.2 line; the Changelog gives it a dated section.
- The release PDF built at this head with the release inputs is read before the tag, and the reading replaces the
  `[[release]]` entry.
- The 0.2.12 error-rate sample stands for this edition's body, whose text differs from the sampled text by the one
  word the recorded reading read; the design records that reuse and its reason.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. `.openspec.yaml` sets `skip_specs: true`.

## Impact

`VERSION`, `CHANGELOG.md` and the release record in `publication/acceptance/reviews.toml`. The book, the exercises
and the reader notes are unchanged since the recorded reviews, so those reviews still cover them. The release itself
follows `docs/publication-acceptance.md` ("Release"), and is recorded by Git, the tag and the forges.
