# Three small rulers

Three small rulers used in the chapter on measuring a changed method. The
first two call no model; the third can.

- `promptfooconfig.yaml` with `prompts/`: two briefs for the same task, the
  built-in `echo` provider, three tests. Run in this directory:
  `promptfoo eval -c promptfooconfig.yaml --no-cache --no-share -o results.json`.
  Expected: 4 passed, 2 failed, exit code 100. The baseline brief fails the
  cutoff and read-only tests.
- `zero_task.py`: an Inspect task with three samples and a custom mock model
  that always answers "keep". Run:
  `inspect eval zero_task.py --model mockllm/model --log-dir ./logs`.
  Expected accuracy 0.667. The plain built-in mock needs a tokenizer download;
  this file sets token usage itself so that it runs offline.

Checked on 2026-11-14 with promptfoo 0.125.1 and Inspect 0.3.289.

## A ruler that reaches a model

`model_ruler.py` with `briefs/` and `queries/` is the third example. It needs
Python 3.14 and DuckDB; `--ask` also needs Claude Code signed in.

- Tasks: three, each one DuckDB query on `cases/historical-snapshot/`.
  `differences` lists where `research-snapshot.csv` differs from what the source
  held at the cutoff; `quality` lists what is reported apart from the
  differences (a return missing at the cutoff, a security with no row at the
  cutoff, one outside the universe); `values` lists each security in the
  universe with the return available at the cutoff.
- Standards: the query's output equals the case's `expected-differences.csv`,
  `expected-quality.csv` or `expected-values.csv`, line by line; the case wrote
  each before any run. `TASKS` in `model_ruler.py` names the three.
- Briefs: `briefs/columns-open.txt` and `briefs/columns-stated.txt` are written
  for `differences` and differ by one paragraph, the one that states the five
  columns, ascending `security_id` order, and the three values of `reason`.

Run in this directory, with `CASE` set to the path of
`cases/historical-snapshot/`:

```sh
python3 model_ruler.py --case "$CASE" --check
python3 model_ruler.py --case "$CASE" --ask 3
python3 model_ruler.py --case "$CASE" --score runs/columns-stated-1.sql  # a query that --ask kept
python3 model_ruler.py --case "$CASE" --task values --score mine.sql
```

`model_ruler.py` prints each command's result as a human frame, or as its JSON
document with `--json`; a refusal states one problem of title, evidence, impact
and fix and exits 2. `presentation.py` beside it is the ruler's screen surface
and logger, and it ships with the ruler because this folder stands alone. Each
`--ask` call is logged on standard error as an info record (a human line on a
terminal, one JSON object per line otherwise; `LOG_FORMAT=human|json`
overrides).

`--check` calls no model. For each task it scores a known-good query and a
known-bad one in `queries/` (for `differences`, `known-good.sql`, the case's
rule, and `known-bad.sql`, the same query without the cutoff) and exits 0 only
when every known-good passes and every known-bad fails with `rows differ`: a
known wrong query that failed for another reason, such as its columns, would
not show that the ruler tells a near miss from the right query. `--ask 3` gives each brief to
the host three times with
`claude -p --tools "" --strict-mcp-config --disallowedTools "mcp__*"`, so the
model has no tool and writes from the brief. It first removes every `.sql` file
in `./runs`, an earlier run's or one you saved there, so keep your own queries
elsewhere; then it writes each returned query and a `results.tsv` there, so the
queries in the folder are the ones `results.tsv` reports, logs one info record
per call on standard error, and prints one line per brief. When `runs` is a
symbolic link, it refuses the run with exit status 2 before removing or writing
anything. Arguments after `--` go to the host, for example `-- --model <id>`.
`--score` scores one file, a query or an answer that holds one in a fenced
block, against the task `--task` names (`differences` when none is named), and
calls no model. `--ask` gives the briefs, so it runs for `differences` only.

A returned query runs only after the three CSV files are loaded as tables and
DuckDB's safe mode is switched on, in a directory of its own that is removed
afterwards. It can read the tables; it cannot read a file of the case (so it
cannot read the expected output) or start a command, and what it writes goes
with its directory. A query that prints anything on standard error fails,
whatever else it printed; so does one that runs for more than a minute. An
answer from a host that reports an error counts as no answer.

Measured on 2026-12-01 with Claude Code 2.1.332, Claude Sonnet 5.5 and DuckDB
2.0.1. No instruction file was loaded; a reader's host loads the reader's own,
which can change what comes back. The measured run passed `--strict-mcp-config`
but not `--disallowedTools "mcp__*"`, and loaded no MCP server; the command as
it now stands has not been run with a model.

- `--ask 3`: `columns-open` 0 of 3 passed, every time `columns differ`;
  `columns-stated` 3 of 3 passed. Six calls, 0.12 USD by the host's estimate at
  list prices, 82 seconds. The three `columns-open` queries each returned one
  column, `security_id`, with the four securities of the expected output.
- With `公布时间和入库时间都不晚于那一刻` in `columns-stated.txt` changed to `公布时间不晚于那一刻`:
  `columns-open` again 0 of 3 (`columns differ`), `columns-stated` 0 of 3
  passed, every time `rows differ`. The three outputs lacked S02, whose second
  version was published before the cutoff and ingested after it.
- One more round was started and stopped: a host call did not return within five
  minutes. A call that returns nothing within three minutes is now recorded as
  `no answer from the host` and the round continues.

Limits: three calls per brief, one model, one task (`differences`, the only one
with briefs); the briefs and the standards are the book's own.
