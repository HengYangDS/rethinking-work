## Why

The owner's word of 2026-12-14: this edition is the final one (「这版我准备做好 finalize」, 「应修尽修，该优化的都优化，快速收敛」),
and its version is 1.0.0 (his answer to the version question, 2026-12-14). Since `v0.2.13` the repository holds 90
commits: the argument's skeleton was rebuilt across three fix-up Changes, the subject pages were opened and repaired,
a reader's errata form and a security route were added, the delivery tools moved into `publication/justfile`, and the
acceptance method now names who judges the book.

## What Changes

- `VERSION` becomes 1.0.0, the first release on the 1.0 line; the Changelog gives it a dated section I, and `Unreleased`
  keeps its heading with nothing under it.
- A new error-rate sample is drawn from this head before the tag, from pages the earlier samples did not read; the
  errors it finds are corrected with their kinds, and the sample is recorded in the design.
- The release PDF built at this head with the release inputs the tag will give it is read by the owner before the tag;
  the commands review records the cover, the edition line, the colophon and the printed blocks; the reading replaces
  the `[[release]]` entry and the reviews read before this release's trees are dropped.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: the edition's requirements are the ones the specifications already state.

## Impact

`VERSION`, `CHANGELOG.md` and `CITATION.cff`. The book, the exercises and the reader notes are unchanged since the
recorded reviews, so those reviews still cover them until the release reading replaces them. The release itself
follows `docs/publication-acceptance.md` ("Release") and is recorded by Git, the tag and the forges.
