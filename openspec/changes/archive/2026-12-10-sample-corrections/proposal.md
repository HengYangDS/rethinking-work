## Why

The pre-release error-rate sample of the 0.2.12 edition (`bb54480`, PDF sha256 `ccb1be82…cb90c5`, 200 pages) counted
22 entries at 21 places, 28.3 points over 100,878 layout characters — 2.81 per 10,000 against a bar of 1.0
(`build/evidence/error-rate-sample/run-bb54480/RESULT.md`, `errors.tsv`). The acceptance document requires every error
found to be corrected, and its kind searched across the book, before the release.

## What Changes

- The counted places are corrected as `errors.tsv` gives them, except two the editor declines with reasons in
  `design.md` (the placement of figures 5 and 6).
- The figure 6 label that overflows its box is shortened so that it sets on one line; the figure 7 when-to-use line
  gains the third condition the text states.
- `CHANGELOG.md` records the correction.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The requirement that the book's prose keeps its decided wording covers these edits.

## Impact

`book/parts/agent.typ`, `first.typ`, `context.typ`, `tools.typ`, `boundaries.typ`, `memory.typ`, `practice-agent.typ`;
`diagrams/memory.typ`, `diagrams/collaboration.typ`; `CHANGELOG.md`. The re-read of the corrected places is recorded in
`publication/acceptance/reviews.toml` before the archive. The edition stays within its 200-page ceiling.
