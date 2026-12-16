## Context

`--ask N` writes `runs/<brief>-<n>.sql` for each brief and run, and rewrites `runs/results.tsv`. Files from an earlier
run with more repeats, or from a brief that has since been removed, were left in place.

## Goals / Non-Goals

The goal is a `./runs` folder that holds one run's output only. Not in scope: keeping a history of runs, which a
reader keeps by copying the folder, and anything the book prints.

## Decisions

- Remove every `*.sql` in `./runs` after the ruler has checked that both programs are present and that it scores, and
  before the first call. A run refused before that point leaves the folder as it was, as it did before.
- `results.tsv` is still rewritten, not removed, so the folder keeps one results file.
- The test is the one written with the fix in `repairs-1-0-1` (commit aac775f), unchanged: a first run, a planted
  query of a brief no longer in `briefs/`, a second run, and the folder holding the first run's names only. It fails
  without the fix (checked on 2026-12-17).
- The change alters `exercises/`, so the head needs a commands review of its trees (`tests/test_acceptance.py`); the
  reviewer runs the ruler's printed commands as the book prints them and the changed README passage, without a
  model, against the last release `v1.0.1`.

## Risks / Trade-offs

A reader who kept queries in `./runs` by hand loses them on the next `--ask`. The README now says so; the folder is
the ruler's output, not a place for the reader's own files.

## Migration

None.

## Authority

The owner's answer of 2026-12-16 to do this fix with its commands review; this Change grants no publication, release
or tag authority.
