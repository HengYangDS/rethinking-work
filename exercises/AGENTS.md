# Practice cases

Synthetic teaching data for 《重新理解工作》. Nothing here is business data.

## What is here

- `cases/<name>/`: one case per directory, with its inputs, queries or code,
  and the expected result.
- `templates/`: cards to copy into a real task.
- `assessment/transfer-cases.zh.md`: the same problems under changed conditions.
- `assessment/*-cases.zh.md` that have a matching `*-views.zh.md`: questions without a single answer, and
  reference views to read after answering.

## Conventions an Agent cannot guess

- All timestamps are UTC. A cutoff written without a time zone is an error.
- Returns are in basis points. Zero is a value; an empty cell means unknown.
  Never fill an empty cell. In DuckDB's `-csv` output and in the tracked `expected-*`
  files, unknown is written as the literal `NULL`; the input CSVs leave the cell empty.
- "Available at a cutoff" means published and ingested no later than it.
- A security outside `universe.csv` is out of scope, not missing.

## How to check

In the directory above this one, run the command that its reader note gives; the
command names the Python line the checks run on. In the source repository, which
has no reader note there, run `just --justfile publication/justfile exercises`.

Expected: a line `Ran … tests` with the number of checks, then `OK`. The checks run DuckDB as
`duckdb -no-agent -no-init -csv`; `-no-init` keeps a `~/.duckdbrc` out of the
output, and a reader who has one should add it to the book's commands too.

## Do not

- Edit a file whose name starts with `expected-`, or any input CSV. To try a
  changed condition, copy the case directory to a place outside `cases/` and
  work in the copy.
- Report a check as passed without the command and its output.
- Run `templates/eval/model_ruler.py --ask` unless asked to: it calls a model and costs money.
