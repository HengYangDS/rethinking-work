## Context

See the [proposal](proposal.md). The committee's report, its rounds and scores are in the local evidence
`expert-committee-20261130/`; the runs that tested the new sample of chapter 18 in Claude Code are in
`committee-first-corrections/p113-host-test/`, with their ledger.

## Goals / Non-Goals

Goals: every sample a reader would copy does what the book says of it, tested in the host the book names; the opening
case agrees with the book's rule of stating the use first; the listed sentences are corrected in the book's voice and
in the fewest words; every chapter stays on its pages.

Non-Goals:

- The structural suggestions (naming the two conditions, the derivation figure, the tool chapters, the chapters for
  leaders, the exercises, the appendices): later Changes.
- Sentence items inside passages that those Changes rewrite, and the book-wide division of near-synonyms.
- A release.

## Decisions

Decisions are the editor's, taken under the author's delegation of 2026-11-30; the author reads the result.

1. **The script runs the query; the agent only reads.** Tested on 2026-11-30 in Claude Code 2.1.332, headless, in
   `dontAsk` mode: under the old allowlist `Read Bash(duckdb -no-agent -readonly research.duckdb *)` a command with
   that opening ran a shell command through a dot command, read a file outside the working directory with
   `read_text`, and wrote one outside it with `copy … to`; the bare `Read` read a file outside the working directory.
   With `--tools Read` and no allowlist, a file inside the working directory was read, one outside was refused, and
   no shell tool existed. The script therefore runs the reviewed `reconcile.sql` itself and gives the agent the result
   file. It also caps the agent's steps (`--max-turns 8`) and fails when the result lists a refused call: the vendor's
   CLI reference, read the same day, says the spending cap is checked against a client-side estimate and can be
   passed, and in the runs a refused call left `is_error` false. The script as printed was run end to end on
   2026-12-01 in five cases (no trading day, a broken query, a normal run, a refused read, the step cap reached).
2. **The calendar is checked first.** The timetable knows weekdays, not trading days; the script reads
   `trading-days.txt`. A missing or stale calendar also reports `not a trading day`, which the prose says.
3. **The sample is one's own machine's task.** The prose says daily tasks that others rely on stay on the department's
   scheduling system.
4. **The vault's key stays outside the agent.** A script fetches the one item and passes it to the one command; a
   person runs it in another unlocked terminal, and the agent's terminal holds no session key. Not tested against a
   vault: the passage rests on the vendor's description of `bw unlock` and `bw get`.
5. **`AGENTS.md`'s condition.** Claude Code reads it only when neither the working directory nor any level above it
   holds a `CLAUDE.md`, a `.claude/CLAUDE.md` or a `CLAUDE.local.md`; the user-level file does not count. Read from
   the vendor's memory page on 2026-11-30 and tested: a `CLAUDE.md` one level up replaced it.
6. **The opening case is conditional.** The table fits observing present exposure; whether it fits a backtest depends
   on which standard the backtest means to use. The check it leaves is the committee's agreed wording: the note says
   which standard the history follows and whether each company's membership is the record of that time; the user
   chooses by use.
7. **Sentence items.** Of the editing expert's 36 items, 20 are corrected here (1 to 5, 9 to 12, 18 to 21, 23 to 25,
   32 to 34, 36; item 23 is the five-item list of chapter 18). Fourteen sit in passages that later Changes rewrite and
   go with them: 13 to 17 (chapter 3), 22 (chapter 17), 6 to 8, 26 to 29 and 31 (chapters 29 and 30). Two are left as
   they are: item 30, because 约化 is the author's own word for his method and stands where the method is stated,
   which the author may overrule; and item 35, because an example of the interface's other wording needs an observed
   line, and none is on record, so it goes with the Change that re-runs the first session.
8. **Samples name what to fill in.** The four delegation samples that pointed to an attachment now mark in brackets
   what the writer states there; the practice pack gains no attachment.
9. **Time zones follow the committee's agreed wording.** The practice data stay in UTC, said once where the first
   exercise states its cutoff, with the Beijing time; the samples that give a local time keep it and add the UTC time.

## Risks / Trade-offs

- **Layout.** The edition keeps its 196 pages and every chapter its pages. Chapter 18 and appendix D each first grew
  by a page; chapter 18 was shortened in wording, and appendix D's table gives more width to its results column. A
  scratch build, the page ledger and the early layout check decide before the commit, `tests/test_layout.py` in a
  host ticket after it.
- **Scope of the test.** The runs show what happened in one version of one host on one machine; appendix D says so.
