# Two sessions on the same snapshot

Both briefs were given to a sub-agent dispatched from a Claude Code session on
2026-11-14 (the sub-agent transcripts record Claude Code 2.1.325). Each
sub-agent worked in a directory holding the three CSV files of this case. The
files here are the briefs and the query the second session returned.

Conditions that shaped the result, stated so that the comparison is not
over-read:

- Each prompt began with one added paragraph naming the working directory.
  The first continued: work only in this directory, do not modify the three
  CSV files already here, do not access the network. The second continued:
  work only in this directory, do not access the network, run DuckDB as
  `duckdb -no-agent`.
- The sub-agents inherited the author's standing instruction files, about
  28,000 characters. Two of those rules matter here: ask first when the object,
  path or intent is ambiguous; hand off as facts, evidence, unproved items and
  next step. No tool allow-list and no cost cap were set.
- The first directory also held three leftover files from an earlier headless
  attempt that had failed to start. The session noticed them and reported that
  it did not use them as evidence.
- On 2026-11-15 each brief was given twice more, each time in a new directory
  holding only the three CSV files, under the same standing instructions. The
  outcomes matched: the one-sentence brief was not answered with a guessed
  rule in any of the three runs; the five-item brief returned the same three
  values and stopped after the batch in all three. The files here are from the
  first run of each.

What each file is:

- `brief-vague.txt`: one sentence. The session found that no cutoff instant
  reproduces the snapshot, reported that the cutoff, the clock and the null
  policy were undecided, and did not guess a rule. That matches the standing
  rules. These runs all carried the rules, so they do not show the cause; the
  control group below was run without them.
- `brief-precise.txt`: purpose, objects, rule, boundary, deliverable, and a
  first batch of three securities. The session returned S01 = 0, S02 = -100,
  S03 = 60 with each excluded version and its reason, and stopped after the
  batch as asked.
- `query.sql`: the second session's query, with the two corrections listed
  under "Corrections made after the sessions". Run it in the parent directory,
  where the CSV files are, with `duckdb -no-agent -csv < session/query.sql`.

To cover the whole universe, copy the case directory and remove the batch
filter in the copy (run from the case directory; the copy goes under your home
directory so the tracked files stay untouched):

```sh
rm -rf ~/snapshot-copy && cp -R . ~/snapshot-copy && cd ~/snapshot-copy &&
grep -v "security_id IN ('S01'" session/query.sql > full.sql &&
duckdb -no-agent -csv < full.sql
```

The pack's own check reads `query.sql` unchanged, so do not edit it in place.
No file in the case directory was modified by either session.

## Control group without the standing rules

On 2026-11-16 the one-sentence brief was run six more times as one group, to
see what the "ask first" rule changes, and on 2026-11-18 six times again under
the same conditions. `control/` holds the twelve final answers, unchanged:
`no-rule-1..3.txt` and `rule-1..3.txt` from the first round, `no-rule-4..6.txt`
and `rule-4..6.txt` from the second.

Conditions:

- Claude Code 2.1.311, started headless with `claude -p` from a directory
  holding only the three CSV files; one model throughout (Claude Opus 5.5).
- None of the author's instruction files, user settings, hooks, plugins or MCP
  servers were loaded (`--setting-sources project --strict-mcp-config`); the
  environment was reduced to a few variables such as `HOME` and `PATH`, with a
  shell that has no aliases. One settings file was passed with `--settings`;
  it carried only what is needed to reach the model.
- `--permission-mode dontAsk` with an allow-list without `Edit` or `Write`
  (`Read`, `Glob`, `Grep` and shell prefixes such as `Bash(cat *)` and
  `Bash(duckdb *)`), and `--max-budget-usd 1`.
- The one difference: three directories also held an `AGENTS.md` with one line:
  `对象、口径有歧义，先列出来问，不要自己定。` The other three held no
  instruction file.

The answers and what they show are reported in the book's chapter 「从头到尾做一遍」.

Limits: six runs each over two rounds, one model, one task. This group is not comparable
with the sessions above, which ran as sub-agents on another model under the
author's full instruction files.

An earlier group of six runs, before 2026-11-16, is not included. In it the shell's `ls` was an alias
that printed nothing and returned success, so every session saw only the
snapshot file it had been told about and reported that the directory held no
data to compare against. The CSV files were there. Check that the first
listing includes all three CSV files (`source-observations.csv`, `universe.csv`,
`research-snapshot.csv`), and `AGENTS.md` only in the rule runs, before reading
any answer.

## The five-item brief on two models

On 2026-11-18 `brief-precise.txt` was run once on a stronger and once on a
lighter model of the same family (Claude Opus 5.5 and Claude Haiku 5.5), under
the conditions above, with no instruction file and one allow-list for both:
`Read`, `Glob`, `Grep`, `Edit(query.sql)` and the shell prefixes `cat`, `ls`,
`head`, `wc`, `duckdb` and `python3`. `control/model-strong.txt` and
`control/model-light.txt` are the final answers, unchanged.
`control/model-light-query.sql` is the lighter model's saved query, with the
correction listed under "Corrections made after the sessions". The stronger
model's saved query is not included in the pack; `session/query.sql` belongs to
the earlier sub-agent session and cannot reproduce the stronger model's
acceptance check. Two statements in the two reports go beyond what the data
shows: the lighter report puts both of S03's timestamps at 08:00, but rows 6 and
7 were ingested at 08:05, so that revision was not available at 08:00; the
stronger report says the snapshot used only publication time for S02, but the
matching value does not show how the snapshot selected it. The batch values
themselves are verified against the data; these two explanations are not.

The book's chapter 「从头到尾做一遍」 reports the two answers.

The first shell command of both sessions contained a loop, which matches no
prefix on the list and was refused; neither tried another command, and both
computed by reading. Both met the same refusal, so the comparison is mainly
between the models. An earlier run of the pair, on 2026-11-16, is not
included: there only the lighter session's first command was refused, so part
of the difference came from that denial. One run each. The cost is the host's
estimate at list prices, not a bill.

To run the lighter model's query, load the files under the names it assumed,
reading only the two timestamp columns as text so that `revision` and `row_no`
still sort as numbers (with every column as text, revision 9 would sort ahead of
10):

```sh
duckdb -no-agent -csv \
  -c "CREATE TABLE universe AS SELECT * FROM read_csv('universe.csv');" \
  -c "CREATE TABLE source_observations AS SELECT * FROM read_csv('source-observations.csv', types={'published_at': 'VARCHAR', 'ingested_at': 'VARCHAR'});" \
  -c ".read session/control/model-light-query.sql"
```

## Corrections made after the sessions

A review on 2026-12-20 found three places where the saved queries give a wrong
answer, two of them on this case's data. They were corrected in place, so that
a reader who reuses a query does not carry the fault into other work. On this
case's data every value the book reports is unchanged; the second item changes
two labels, and the third gives S05 a date in the lighter model's query.

- `query.sql` took its event dates from every security, so a batch drew dates
  from securities outside it. It now takes them only from the securities in
  scope.
- `query.sql` judged the point-in-time side absent from its value being empty,
  which is also true when the latest available version holds an empty value.
  It now names each case separately. S04's comparison changes from
  `match: absent in both` to `match: null, no snapshot row` (a version was
  available, its value is empty, and the snapshot has no row), and S05's from
  `DIFF: snapshot has a value, point-in-time has none` to the label ending
  `point-in-time has no version`.
- `control/model-light-query.sql` took each row's event date from the joined
  version, so a security with no version available at the cutoff, S05 here,
  had no date. It now takes the dates from the security's observations and
  joins the version on both the security and the date.

The answer reports in `control/` and the briefs are unchanged.
