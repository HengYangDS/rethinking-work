## Why

The owner's word to publish `main`, tag 0.2.12 and create its releases came on 2026-12-11, a day after the date the
Changelog gives the version. The edition takes its date from the tag, so the Changelog's date would differ from the
printed one. Asked on 2026-12-11, the owner chose to date the release the day the tag is made.

## What Changes

- The Changelog's `[0.2.12]` section is dated 2026-12-11.
- The section records the last round of this release: the reading of the pages no sample had read, its nine
  corrections, the printed graph counts and the final sample's result, which the archived Changes recorded but the
  Changelog did not.
- The release PDF built with the tag's date is read again, and that reading replaces the `[[release]]` entry.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. `.openspec.yaml` sets `skip_specs: true`.

## Impact

`CHANGELOG.md` and the release record in `publication/acceptance/reviews.toml`. The book, the exercises and the reader
notes are unchanged, so their recorded reviews still cover them.
