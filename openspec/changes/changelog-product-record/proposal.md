## Why

The Change `acceptance-records-without-raw-text` (2026-11-26) left `CHANGELOG.md` stating product changes only: no
section narrated how an edition was qualified or who chose what. The rule lived only in that Change's task, so nothing
held it, and every section written since — 0.2.9 to 1.0.1 and Unreleased — narrates error-rate samples, reader and
judge counts and verdicts again, and attributes choices to the owner or the author. The same sections cite 9 Changes,
12 times, at the paths they had before they were archived, and 7 records under `build/evidence/`, which a clone of the
repository does not hold; of the file's 24 citations of Changes and local evidence, 19 cannot be followed.

## What Changes

- `CHANGELOG.md`: each entry from 0.2.9 to Unreleased states what changed in the
  book, the exercises, the delivery or the repository. Sample counts, reader, judge and family counts, verdicts and
  attributions leave the entries; the corrections they introduced stay, in the same words where the words describe the
  change. Every cited Change takes its archive path, and the 7 `build/evidence/` citations go.
- `CONTRIBUTING.md`: the step that has a writer derive a changelog entry's facts also says what an entry states and
  where qualification is recorded instead.
- `tests/test_front_door.py`: a test that every Change the changelog cites is found in a clone, and that it cites
  nothing under `build/evidence/`; an unused name in the front page test goes.
- `edition-delivery` gains the requirement the test holds.
- Not changed: the book, the exercises, the release pages and the tags, whose copies of the changelog keep the words
  they were released with.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `edition-delivery`: the changelog states product changes and cites only records a clone holds.

## Impact

`CHANGELOG.md`, `CONTRIBUTING.md`, `tests/test_front_door.py` and the `edition-delivery` specification. How each
edition was qualified stays where release step 5 puts it, in the release notes, and in the review record and the
archived Changes. A changelog entry that cites a Change before the Change is archived cites the archive path it will
take; the test accepts it while that Change is active.
