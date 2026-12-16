## Why

The 1.0.1 record states two facts that its own sources contradict. Its section is dated 2026-12-15, while the
signed tag `v1.0.1`, the cover and the release page give 2026-12-16; `CITATION.cff`, which the `citation` task fills
from that section, repeats the wrong date. Its sentence on the two independent readings of 2026-12-15 names chapters
9, 11, 12 and 13, while the readings changed chapters 9, 13 and 18 and Appendix D; the edits in chapters 11 and 12
came from the error-rate sample, whose entry follows and names no chapter. The release step that dates the section
does not say which day to use, which is how the date slipped when the tag moved past midnight.

## What Changes

- `CHANGELOG.md` dates 1.0.1 to 2026-12-16, names chapters 9, 13 and 18 and Appendix D for the readings, and names
  chapters 9 and 13 for the sample's errors.
- `CITATION.cff` is rewritten by the `citation` task from the corrected section.
- `docs/publication-acceptance.md`'s release step 1 dates the section to the day the tag is to be made, as the cover
  prints the tag's date.
- No book text, test, declaration or archived Change changes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: the record states facts about a release already made, and the release step adds a rule for a person, which no
requirement holds.

## Impact

`CHANGELOG.md` (the 1.0.1 section), `CITATION.cff`, and one step of `docs/publication-acceptance.md`. The 1.0.1
release page and its archive keep their bytes; the archive's own `CITATION.cff` is not changed. Out of scope: the
0.1.0 section, dated 2026-11-17 against a tag of 2026-11-18, made before the cover read the tag's date
(`2212e73`, 2026-11-25).
