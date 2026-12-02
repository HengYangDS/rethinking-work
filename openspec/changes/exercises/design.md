## Context

The committee's suggestions 8, 10 and 12 (report of 2026-11-30, `build/evidence/expert-committee-20261130/report.md`).
The Change was drafted on the draft of Change `leaders` as five edit specs and a set of new files
(`build/evidence/committee-structure/exercises/chain.txt`, built into a tree by `make-tree.sh`). The ruler was
measured on 2026-12-01 in two rounds of six calls (`build/evidence/committee-structure/exercises/eval-run/README.md`).

## Goals / Non-Goals

**Goals**

- A reader practises the middle of the method: causes that each predict something, a check for each, a prediction
  for data not yet seen.
- A reader who leads has questions of their own, and every question without a single answer has views to compare
  with.
- The chapter on evaluation shows one ruler that measures what a model returns, with what a run costs.

**Non-Goals**

- No exercise is graded by a model, and no check calls one.
- The ruler is not a general evaluation tool: one task, one standard, two briefs.
- How long each exercise takes is not stated: nothing measured supports it yet.
- The promptfoo and Inspect examples keep their files.

## Decisions

1. **The modelling exercise is built from conventions, and its data from a formula.** Two vendors differ by three
   conventions (decimals, the record of a suspended day, adjustment of history before a split), by one list that is
   today's, and by one wrong value that no convention explains. The case's `make_inputs.py`
   writes the six CSV files from a fixed formula, and a test requires a fresh run of every case's `make_inputs.py`
   to equal the tracked files byte for byte, so the formula is their one source and a later case joins by adding
   its own script; the queries and the expected files are written by hand and held by tests. The exercise sheet states no count, so the expected files are the one place that does.
2. **A prediction is tested on a batch whose events alone are given to it.** `next/predict.sql` reads the following
   batch's events and its trading days, not its closes; the test requires its output to equal what `observe.sql`
   finds in that batch. An adjusted close is compared by multiplying, which stays exact in decimals.
3. **Questions without a single answer carry views, paired by their headings.** A test requires every
   `*-views.zh.md` to have a `*-cases.zh.md` with the same third-level headings; no wording is pinned. A set of
   questions without a written answer and without a views file of its own, such as `assessment/transfer-cases.zh.md`,
   is outside this pairing: its transfer work has lived solutions but no answer to compare against. The
   independent review found the requirement claimed every such set; it now says the sets that carry views, and the
   test is unchanged. The group in the leading questions is fictional, and its arithmetic is stated in the views.
4. **The ruler reaches the model through the host.** `claude -p` with no tools uses the reader's existing sign-in,
   so neither the book nor the pack handles a key; promptfoo and Inspect read a key from the environment, and the
   chapter says how promptfoo is pointed at a model. The chapter already opens by saying that the host is enough
   for the smallest ruler.
5. **A returned query is not trusted.** The ruler loads the three CSV files as tables by absolute path, switches
   DuckDB's safe mode on and only then runs the query, in a directory of its own that is removed afterwards. Safe
   mode refuses file reads, shell commands, extension loading and setting changes, and it still allows a write
   under `.tmp` of the working directory: the independent review showed `EXPORT DATABASE '.tmp'` leaving five
   files in the case directory when the query ran there, and the first form of the test missed it. Without safe
   mode a query that reads the expected file passes. The test now tries a read and a write by the case's absolute
   path, that export and a shell command, and requires each to fail and the case directory to be as before. A
   query that prints anything on standard error fails, also when its output would match, so that a refused
   statement beside a correct one is not passed; one that runs for more than a minute fails as timed out. The ruler
   compares output by lines, so column order and names count.
6. **The promptfoo demonstration stays and the Inspect one shrinks.** The hands-on and its example of a ruler that
   measures wrongly rest on the `echo` run, and one committee member asked to keep it. The Inspect paragraph keeps
   its command and its expected number; its output block and the explanation of the mock model go.
7. **The printed figures are one run's.** The chapter gives the day, the number of calls, the host's cost estimate
   and the limits (one model, three calls per brief, the book's own task); appendix D gives the conditions. A
   reader's instruction files may change what comes back, and the pack's note says so.
8. **An agent reading the pack does not spend money unasked.** The pack's `AGENTS.md` says that `--ask` calls a
   model and runs only on request.
9. **What the independent review found is answered in code, in the rule or here.** The query's directory and the
   load's absolute paths are decision 5; the fenced answer and the host's error replies are in decision 5 and the
   risks; the pairing is decision 3; the sheet's sentence on the unexplained row said 「整整一个单位」 where the
   difference is 0.996 against rounding's 0.005, and it now says 「相差将近 1」, which the data supports. The
   review's figures for the paid runs (the 300-second stop of the second round, 0.06 USD entered for it) stand in
   that `eval-run/README.md`; the appendix's 12 calls are the two counted runs. The code changed after that review
   (the host's options, the cost when the host gives none), so a second reviewer that had not seen it read the whole
   code change at `b9a8420` (2026-12-02). Taken in code: the scorer starts DuckDB with `-no-init`, because a
   reader's own `~/.duckdbrc` prints on standard error and failed every query; `--ask` makes no call and writes
   nothing until `claude` and `duckdb` are there and the known correct query passes; a call without an answer keeps
   the host's own message in its reason, the brief's line counts such calls, and `--ask` exits 1 when no call was
   answered; the check requires the known wrong query to fail by its rows; an empty output fails as `no output`; a
   returned query runs on two threads with 2 GB of memory and of spill; `make_inputs.py` refuses a suspension that
   reaches back past its first day; tests hold the paid path with a stand-in host, the shell attempt by a file
   outside the ruler's directory, and the briefs' table descriptions against the tables the ruler loads, and the
   tests start DuckDB with `-no-init` as well. Not taken: loading in a western time zone, which would let the data
   tell a cutoff without a time zone from the right one, because it changes what the measured run scored and the
   ruler's standard is the expected file; and `--no-session-persistence`, which would keep each call from leaving
   a session record with the host, because the pack's README and chapter 21 name the options the measured run
   used and this one has not been run with a model. Both are for a later Change that runs the ruler again.

## Risks / Trade-offs

- The ruler depends on the host's `-p` interface and on DuckDB's safe mode; the offline check and the ruler's tests
  fail when DuckDB changes its behaviour for the scorer. No repository check calls a model: the path through the
  host (`--ask`) is held by tests with a stand-in host on `PATH` (an answer, a host error, a missing program), and
  a real host was used only in the measured runs.
- A model may return prose around its query; the ruler takes the first fenced block, whatever its language tag and
  whether or not it is closed, and the whole answer when there is none. A test holds the three forms. More than
  one query, or a fence of another kind, fails as a query that does not run; the chapter says that the ruler
  reports agreement with the standard only.
- Chapter 21 no longer prints Inspect's output.
- The page is taken from the reserve under the ceiling of 200 pages.
