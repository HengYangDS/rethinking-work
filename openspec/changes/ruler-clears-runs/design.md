## Context

`--ask N` writes `runs/<brief>-<n>.sql` for each brief and run, and rewrites `runs/results.tsv`. Files from an earlier
run with more repeats, or from a brief that has since been removed, were left in place.

## Goals / Non-Goals

The goal is a `./runs` folder that holds one run's output only. Not in scope: keeping a history of runs, which a
reader keeps by copying the folder, and anything the book prints.

## Decisions

- Remove every `.sql` file in `./runs` after the ruler has checked that both programs are present and that it scores, and
  before the first call. A run refused before that point leaves the folder as it was, as it did before.
- `results.tsv` is still rewritten, not removed, so the folder keeps one results file.
- The test starts from the one written with the fix in `repairs-1-0-1` (commit aac775f) and, after the review, asks
  twice and then once: a planted query of a brief no longer in `briefs/` and the first run's second queries must go,
  and the folder's queries must be the ones the second `results.tsv` reports. It fails without the fix.
- The change alters `exercises/`, so the head needs a commands review of its trees (`tests/test_acceptance.py`); the
  reviewer runs the ruler's printed commands as the book prints them and the changed README passage, without a
  model, against the last release `v1.0.1`.

## Risks / Trade-offs

A reader who kept queries in `./runs` by hand loses them on the next `--ask`; the README, the ruler's docstring and the
changelog say that every `.sql` file there goes, and the folder is the ruler's output. Removing only names of the form
`<brief>-<n>.sql` was weighed and not taken: a reader's copy can carry such a name too, so the rule would still need
the same warning. Not guarded: a `runs` that is a symbolic link (the reader's own choice, which `results.tsv` already
follows), a directory named `*.sql` inside it, and an empty `briefs/` (the pack ships two briefs, which a test reads).

## Migration

None.

## Authority

The owner's answer of 2026-12-16 to do this fix with its commands review; this Change grants no publication, release
or tag authority.
