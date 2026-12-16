## Why

A second `model_ruler.py --ask` run leaves the previous run's queries in `./runs` when it asks fewer times or the
briefs change: after `--ask 3` and then `--ask 1`, `runs/*-2.sql` and `runs/*-3.sql` stay beside a `results.tsv` that
reports run 1 only, so a reader can take an old query for one the results describe. The fix and its test were written
in the Change `repairs-1-0-1`, moved out to ride the release Change because a change under `exercises/` needs a
commands review, and the release Change was archived without them.

## What Changes

- `exercises/templates/eval/model_ruler.py` removes every `.sql` file in `./runs` before an `--ask` run writes its own queries, and its docstring says so.
- `tests/test_model_ruler.py` gains the case that a second, shorter run leaves only the queries its `results.tsv`
  reports, a retired brief's among the removed.
- The template's README says that every `.sql` file in `./runs` goes before a run, so a reader keeps their own
  queries elsewhere.
- `publication/acceptance/reviews.toml` records the commands review of the new `exercises/` tree.
- Not changed: the book, which prints the two ruler commands and says nothing about earlier runs.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `reader-exercises`: a ruler run's folder holds only the queries that run reports.

## Impact

`exercises/templates/eval/model_ruler.py`, `exercises/templates/eval/README.md`, `tests/test_model_ruler.py`,
`publication/acceptance/reviews.toml` and `CHANGELOG.md`.
