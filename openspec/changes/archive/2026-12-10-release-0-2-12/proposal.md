## Why

The owner agreed to release the next edition now, before the re-measure: asked whether 0.2.12 goes out now or after
the two panels reach 90, he chose to release now and have the panels measure the released edition (2026-12-09). Since
0.2.11, `dev` holds the structure-and-argument rework: a title page for each numbered part, a colophon page, a one-page
index with the checklists listed under 做法清单, numbered checklists, four reading paths, the practice groups' declared
plans, the evaluation ruler's three tasks, and the arguments the readers found missing.

## What Changes

- `VERSION` becomes 0.2.12, the next release on the 0.2 line, as 0.2.11 was: the book's structure, apparatus and
  arguments change within 200 pages; the practice pack's ruler gains two tasks.
- The Changelog's Unreleased entries move under `[0.2.12]` dated the day the tag is made; the edition's date comes from
  the tag.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. `.openspec.yaml` sets `skip_specs: true`.

## Impact

`VERSION`, `CHANGELOG.md` and the release record in `publication/acceptance/reviews.toml`. The release itself follows
the archived head as `docs/publication-acceptance.md` ("Release") describes, and is recorded by Git, the tag and the
forges.
