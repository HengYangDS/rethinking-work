## Why

A four-reviewer audit of the whole repository at 0219016 (owner's task O320, 2026-12-17), merged into 119 points
on the manuscript, the exercises, the figures and the specification prose, found each of the following checked
against the text, the exercises or a small run before this Change:

- Chapter commands that fail or misbehave on a second run, on an existing directory, or on a path containing
  spaces: `~/eval-practice`, `~/search-practice`, `~/snapshot-copy`, `~/tools-practice`, `~/guard-practice`,
  `~/db-demo`, `/tmp/sandbox-probe` and `/tmp/snapshot-*`; several remove directories they did not create
  (`~/readonly-db/research.db`, `/tmp/probe-b`).
- Practice scripts whose failure path was silent or misdirected: the scheduled `reconcile.sh` accepted a calendar
  with Windows line endings, a missing date, or a query that did not run, and a `claude` run whose answer had an
  error went unnoticed; `check.sh`'s `cd` exited 0 when the project directory was absent; the scanner fixture was
  left installed as a project skill.
- Exercise queries that gave the wrong result on edge inputs: `classify.sql` compared a float product against a
  decimal tolerance and missed a split on the day of a suspension, `predict.sql` kept a delisting after the build
  date and took an earlier event of the same day, `reconcile.sql` and the eval templates took the last ingestion
  rather than the highest revision, and a security missing from the snapshot side was dropped by the join.
- The export skill printed in the book and packaged in `exercises/` said `git diff` (missing staged edits), ran
  the working tree for a commit review without saying so, and did not cover a missing `AGENTS.md`; the text
  about it said three parts where the skill has four.
- Prose and facts: the 1983 paper's author was called 他; an ASCII quote pair bypassed the quote rule; the sample
  size paragraph stated a standard deviation from a wrong formula; the talent chapter did not state what an
  assessment tier means, which `book-argument` requires; the morning/date examples of the standing chapter left
  the cutoff unspecified, and the snapshot rule did not say which revision wins; the legend of the runs table
  assigned 另做 to two environments and the counts did not separate them; several claims were stronger than the
  evidence (the model chapter's precision and significant-digit paragraphs, the knowing chapter's correction
  and intraday cases, the verify chapter's probe and replacement criteria, the work chapter's ending).
- `book/parts/evaluate.typ`'s statistics, the walkthrough's time columns, pointers to table rows written as plain
  text where `#tabref(…, row: …)` checks them at compile time, and three figure edges (reconcile, ruler,
  work-loop).
- Specification prose that contradicted the check or another requirement: seven scenarios or requirements across
  `book-argument`, `chinese-prose`, `edition-identity`, `layout`, `manuscript-structure`, `editorial-acceptance`
  and `source-verification`.

## What Changes

- Every practice block that writes into a home or `/tmp` path clears what an earlier run left there before it
  copies or writes, and removes only what it created; the guard practice works in a directory the block makes.
- The scheduled-check practice's `reconcile.sh` treats a missing query, an empty result, a missing calendar, a
  non-trading day, Windows line endings and a failed model run as distinct outcomes and exits non-zero on each
  it cannot handle; its example job is renamed `check-output-practice.sh` and is not written over an existing
  file. `check.sh` reports an absent project directory with exit 2.
- The exercise queries compare keys by presence, take the highest revision with the declared tie order, keep a
  suspension's carried close and the split product exact, and tie-break events of one day by kind; the tests and
  the expected files agree with them.
- The export skill is rewritten (staged and unstaged changes, the tested version named, a Conventions part and a
  Not checked part); the book prints the same file verbatim. `tests/test_exercises.py` checks the zero return in
  `test_export.py`.
- The prose and fact corrections above, the legend and count of the runs table, the three figures, the row
  pointers, and a six-section brief template.
- `exercises/templates/eval/model_ruler.py` bounds a child's output, refuses a NUL byte and an argument too long,
  reads the cost defensively and reports a failed call; its README states how results are ordered and what
  checks each ruler.
- `publication/layout/style.typ` declares a page ceiling of 210 instead of 200 (owner, 2026-12-17, O323); no
  other layout rule changes.
- Seven specification deltas: the behaviour claim states which kind of basis it rests on; a cited run states
  the tendency's conditions and count and leaves versions to the appendix; a pre-tag release reading is a
  declared, dated build of the head that gives the tag's bytes; a tall block that cannot split within the
  declared least starts on the next page; generated output may be tracked where another capability checks it
  against its source; an unsigned or undated release-named tag fails whatever the review time; the CI's
  verification jobs and publication job are distinct claims.

Out of scope: the repository's checks, scripts, CI and docs that the same audit found (the next Change), and
any change to `publication/layout/` beyond the page ceiling, which the owner raised from 200 to 210 on
2026-12-17 (O323); the number is the only line changed there.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `book-argument`: a tendency derived from how the model works is stated with its premises and named as not
  observed, and only a tendency resting on runs carries conditions and a run count.
- `chinese-prose`: a cited run states the behaviour, reasoning and, for a tendency from runs, its conditions and
  count where the result is used, and leaves versions to the appendix.
- `edition-identity`: the declared build task may build, before the tag exists, the edition of a head dated with
  the intended tag date for the release reading, and the tagged build gives the same bytes.
- `layout`: a tall table or sample box continues on the next page only where a legal first part fits.
- `manuscript-structure`: reproducible generated output may stay tracked where another capability requires the
  copy and checks it against its editable source.
- `editorial-acceptance`: a release-named tag without a signature or tag date fails the check whatever the
  review's time.
- `source-verification`: the verification job's proof and the publication job's independent build are distinct
  claims.

## Impact

`book/` (31 part and back-matter files, `metadata.typ`, `index.typ`, `front-matter.typ`), `diagrams/`
(`reconcile.typ`, `ruler.typ`, `work-loop.typ`), `exercises/` (cases' SQL, `SKILL.md`, tests, assessment sheets,
`templates/eval/`, `AGENTS.md`, `README.md`), `openspec/specs/` at archive (seven capabilities), and
`CHANGELOG.md`. The built edition changes in the edited paragraphs and in the declared ceiling of 210 pages;
the full proof's layout tests hold it. `tests/test_exercises.py` and `tests/test_model_ruler.py` pass on the change.
