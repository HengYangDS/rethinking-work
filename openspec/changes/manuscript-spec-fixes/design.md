## Context

The findings come from four open-code-review runs of the whole repository at 0219016 (GPT 6.3 Astra to 964/964
files, Fable 5.2, Neon and Carbon partial) merged into 119 manuscript, exercise, figure and specification points
(local evidence, `build/evidence/full-audit-20261217/merged-list.md`). Each was read against the current file
before this Change; the exercise queries were run against the tracked inputs, the tests were run
(`tests/test_exercises.py`, 21 tests; `tests/test_model_ruler.py`, 8 tests), and the prose points against the
chapter they cite.

## Goals / Non-Goals

The manuscript, its exercises, its figures and the specification prose state and do what the audit found
missing. Not in scope: the repository's own checks, CI and docs (a following Change, with the seven
specification points that are defects in code or tests), every layout rule in `publication/layout/style.typ`
besides the page ceiling, and any prose edit that would change the book's argument. The owner raised the
ceiling from 200 to 210 pages on 2026-12-17 (O323), and that number is the one layout edit here; the public edition
gains 10 pages against what it stated before.

## Decisions

- **Resetting practice directories.** Where the chapter names the directory later (`~/search-practice`,
  `~/eval-practice`, `~/tools-practice`, `~/first-session`, `~/snapshot-copy`), the block resets that exact path
  with `rm -rf` and recreates it, rather than moving to `mktemp`; the later chapters and sessions name the path.
  The guard practice is the exception: it copies into `~/guard-practice` and renames to `check.sh`, so it now
  works in a directory it creates; `/tmp/sandbox-probe`, `/tmp/snapshot-*` and the read-only database
  demonstration use `mktemp -d`. A cleanup removes only what the block created.
- **`reconcile.sh` states each outcome.** An empty calendar, a calendar without the date, a non-trading day, a
  missing query file, a query that fails or returns no rows, a missing brief and a model run that fails now
  exit non-zero with a message naming the day; a successful model run is accepted only when the JSON result has
  no error and no permission denials. Windows line endings are stripped and a date-shaped line is required
  before `grep -x`. The example job is renamed `check-output-practice.sh`, because `~/.hermes/scripts/` may
  already hold a script of the old name, and the block refuses to overwrite one.
- **Exercise queries take keys by presence and values exactly.** `classify.sql` multiplies split ratios as a
  DECIMAL product, since the DOUBLE `product()` put `0.005 × 2` a few 1e-15 outside the tolerance at the
  boundary; `predict.sql` reads the build date from the data and orders delisting, suspension and split as one
  event per day. `reconcile.sql` and the eval templates filter both sides to the cutoff date before the join,
  and take the max `row_no` after `revision`; `quality.sql` separates `not_available_at_cutoff` from
  `no_source_row` by whether a source row exists for the date. All four were run against the tracked inputs and
  the tests' expected values.
- **The export skill.** `git diff HEAD` covers staged and unstaged edits; for a commit the skill runs the test on
  the working tree and says so when the tested file is not the commit's; a Conventions part reads `AGENTS.md`
  and says so when it is absent; a Not checked part names the limits. The book prints the same file character
  for character, which `tests/test_publication.py` holds.
- **The statistics paragraph.** The estimate is stated as a standard deviation under the stated independent,
  equal-proportion condition: `√(0.5 ÷ 20) ≈ 0.16` and the worst case `√20 ÷ 20 ≈ 0.22`, and two standard
  deviations, about 32 percentage points. The paired test alternative is named.
- **Assessment tiers.** The wording is taken from the department's own work guidelines
  (`docs/grow.md`, Tiers) and says the guidelines remain the standard for tier names and conditions.
- **Tier pointer.** `#tabref(<table-criteria>, row: [...])` replaces plain-text pointers wherever the row name
  matches a cell exactly, so the compile checks the name; the page-foot and table-column wording stays text
  where the referent is a column, not a row.
- **Spec deltas.** The seven that are stale prose are changed here. The seven that describe a behavior the code
  or a test must gain are left for the next Change, so the specification never runs ahead of the implementation.

## Risks / Trade-offs

- The page ceiling was 200 pages and the built PDF at 0219016 was exactly 200. The owner raised it to 210 on
  2026-12-17 (O323) as this Change grew the text; the changes still avoid adding paragraphs where a shorter
  wording serves, and the proof's layout tests and the page count decide.
- A reader who re-runs a block now loses the contents of the named practice directory; the text says the
  directory is reset to the pack's copy. This is the behavior the blocks promise.
- `exercises/templates/eval/model_ruler.py` is shipped in the pack; the change is confined to the runner's
  input checks and output bounds, with its tests run on the change.
