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
   passed, and in the runs a refused call left `is_error` false. `--tools` covers only the host's own tools (the same
   reference), so the script also passes `--disallowedTools "mcp__*"`: in two probes with one MCP server connected, the
   session's tools were `Read` and the server's two without that flag, and `Read` alone with it. The script as printed
   was run end to end on 2026-12-01 in seven cases (no calendar, an expired calendar, no trading day, a broken query, a
   normal run, a refused read, the step cap reached). The time limit the prose names is Hermes's own default for a
   cron script (3600 seconds), read from the installed version's source and user guide; no run reached it.
2. **The calendar is checked first.** The timetable knows weekdays, not trading days; the script reads
   `trading-days.txt`. A missing calendar, or one with no date from today on, is a failure (exit 1): a job that should
   have produced something and did not is the case the chapter is about. A day absent from a current calendar is a
   normal exit.
3. **The sample is one's own machine's task.** The prose says daily tasks that others rely on stay on the department's
   scheduling system.
4. **The vault's key stays outside the agent.** A script fetches the one item and passes it to the one command; a
   person runs it in another terminal whose environment holds the session key (`BW_SESSION`), and the agent's
   terminal does not hold it. Not tested against a
   vault: the passage rests on the vendor's description of `bw unlock` and `bw get`.
5. **`AGENTS.md`'s condition.** Claude Code reads it only when neither the working directory nor any level above it
   holds a `CLAUDE.md`, a `.claude/CLAUDE.md` or a `CLAUDE.local.md`; the user-level file does not count. Read from
   the vendor's memory page on 2026-11-30 and tested: a `CLAUDE.md` one level up replaced it.
6. **The opening case is conditional.** The table fits observing present exposure; whether it fits a backtest depends
   on which standard the backtest means to use. The check it leaves is the committee's agreed wording: the note says
   which standard the history follows and whether each membership is the record of that time; the user
   chooses by use.
7. **Sentence items.** Of the editing expert's 36 items, 20 are corrected here (1 to 5, 9 to 12, 18 to 21, 23 to 25,
   32 to 34, 36; item 23 is the five-item list of chapter 18). Fourteen sit in passages that later Changes rewrite and
   go with them: 13 to 17 (chapter 3), 22 (chapter 17), 6 to 8, 26 to 29 and 31 (chapters 29 and 30). Two are left as
   they are: item 30, because 约化 is the author's own word for his method and stands where the method is stated,
   which the author may overrule; and item 35, because an example of the interface's other wording needs an observed
   line, and none is on record, so it goes with the Change that re-runs the first session.
8. **Samples name what to fill in.** The four delegation samples that pointed to an attachment now mark in brackets
   what the writer states there; the practice pack gains no attachment.
9. **Time zones follow the committee's agreed wording.** The practice data stay in UTC, said where the first
   exercise introduces its two time columns; its cutoff carries the Asia/Shanghai time, the zone's one name in the
   book; the samples that give a local time keep it and add the UTC time.
10. **The review of the first head (`9b9e999`) returned 69 findings; each is answered in the text.** Four were the
    editor's to decide: MCP tools are removed by flag (decision 1); a missing or expired calendar fails (decision 2);
    询问人 stays the book's word for asking a person, so the one sentence that had changed to 征得人的同意 returns to it;
    and chapter 7 gives only the difference of twelve points, so that exercise four keeps its guess. The sentence on
    the team's scheduler moves to the paragraph on missed runs, where its reason stands. The record printed in
    chapter 11 was traced to its session file: its `CLAUDE.md` is the user-level one, which the chapter now says.
    To keep every chapter on its pages, some wordings outside the findings are shorter without a change of meaning:
    sentences and three table cells of chapter 18, and single phrases of chapters 13 and 20 and of appendix D. The
    reviewer reads them with the rest.
11. **The review of the second head (`f253f0b`) accepted those answers and returned 37 findings on the new text;
    each is answered in the text.** Chapter 13 now says what the three options do: `--allowedTools` is the
    allowlist, `--disallowedTools` forbids, and `--tools` limits the built-in tools and leaves those of connected
    MCP servers, which the example removes. Four points needed more than wording. Which tool an unattended agent
    needs to write a file was run twice on 2026-12-01 (Claude Code 2.1.332, `dontAsk`, allowlist
    `Edit(out/**)`): given `Write` it created a file under `out/` and was refused in the working directory; given
    `Edit` it changed a file under `out/`, was refused outside it and had no tool to create one; the vendor's
    permission page says the same of `Edit` rules, and appendix D lists the two runs. The Paperclip run's log of
    2026-11-18 shows that the abridged command also names an MCP configuration, which lists one server,
    Paperclip's own, and has no option that removes MCP tools; chapter 20 names this second difference from the
    unattended setting. Who keeps the trading calendar current is said where the calendar is first mentioned, in
    the paragraph before the script. The opening case's check governs every classification data set, so its
    object is each membership, not each stock's. The sentence on the team's scheduler moves again, to the
    paragraph on results that others depend on, with its reason. The file `MEMORY.md` of the record printed in
    chapter 11 is named as Claude Code's own memory index for that project, from the record's path and the
    vendor's memory page.
12. **The review of the third head (`8bb26b9`) accepted those answers and returned 17 findings; each is answered
    in the text.** Eight opposed a suggestion of the round before; the readers of both rounds agreed one wording for
    each, and the text takes it (in one table cell with 均 for 一律, so that the cell keeps its one line). One point
    needed the record: Paperclip's own logs of the four runs of 2026-11-18 show that in the three runs the server
    started the session held `Read` and two tools of Paperclip's connections server, and `Read` alone in the manual
    run, where that server did not connect; no run called an MCP tool. Chapter 20 therefore no longer says that
    `Read` was the agent's only tool, and no longer gives the tools as the reason the ticket's state stayed.
    Appendix D's conditions name the two further runs that connected a server.
13. **The review of the fourth head (`0aa2efc`) accepted those answers and returned 18 findings on that round's
    wording; each is answered in the text.** Fourteen differed from a wording of an earlier round or extended
    one; the readers of both rounds agreed one wording for each, and the text takes it. The cell of chapter 18's
    table reads 「范围以外的一律拒绝」: the book uses 越界 for what needs a person's consent, so the cell had
    named one class twice, and 一律 returns. Chapter 26 gives the first condition for fixing a practice in a
    system as what follows from the sentence before it, then the other two. Four findings were on chapter 20's
    Paperclip paragraph. The clause on the session's tools leaves it: the paragraph on the command already says
    that the tools of Paperclip's MCP server were not removed, no run called one of them, and what they can do
    was not tested, so the paragraph names the tools neither as a reason nor beside the reason. The cause of the
    repair is named as appendix D names it.
14. **The review of the fifth head (`58da01e`) accepted those answers and returned 8 findings; each is answered in
    the text.** Six touch a wording of an earlier round; every earlier reader of that wording searched the book for
    the changed terms before agreeing, and the text takes the one wording all of them accept. The cell of chapter
    18's table reads 「允许范围以外的一律拒绝」, the sandbox's own words in chapter 13, since 范围 alone could be
    read as the delegation's. Appendix D names the two runs that connected a server by what they tested. Two
    findings are on sentences older than this Change (chapter 11: what the two hosts read alike is the
    repository's file; the first exercise's card names the moment 冻结时刻) and take the reader's suggestion.
15. **The review of the sixth head (`b6391bb`) accepted those answers and returned 6 findings in four passages;
    each takes the wording that the new reader and every earlier reader of the passage agreed.** The cell of
    chapter 18's table names the mode beside the list and the sandbox, since refusing everything outside the
    allowed range is what the `dontAsk` mode does (chapter 13), and leaves 上限 unqualified, since the limits are
    on steps, time and cost. Chapter 11's condition is that the repository holds one instruction file,
    `AGENTS.md`: after chapter 27's `teamai pull` Claude Code also reads `.claude/rules/*.md` and Codex does not,
    so one `AGENTS.md` alone no longer means that both hosts read the same. Chapter 20's Paperclip paragraph and
    appendix D's conditions lose a near repetition and a misleading comma.
16. **The review of the seventh head (`ee49900`) settled those 6 and returned 5 findings in three passages; the
    head takes the reviewer's agreed text and nothing else in `book/`.** From this round each wording that
    readers write is read in its paragraph, before the commit, by readers who have not seen it; the head that
    takes that text byte for byte needs no further reading, because the acceptance record keys a reading on
    the `book/` tree. The cell of chapter 18's table names `dontAsk` and the limits beside the list and the
    sandbox, so that 到上限即停 has its referent and no mode that asks or skips is implied; the paragraph that
    reads the table against the script says what the script does not have (a reviewed brief, an instruction
    file, a sandbox) and why no list was needed. Chapter 11 states that Claude Code reads the rules under
    `.claude/rules/` as instruction files and Codex does not, then gives the condition under which both hosts
    read the same; three sentences of the chapter follow it. Appendix D's first reference to its table says 下表.

## Risks / Trade-offs

- **Layout.** The edition keeps its 196 pages and every chapter its pages. Chapter 18 and appendix D each first grew
  by a page; chapter 18 was shortened in wording, and appendix D's table gives more width to its results column.
  The corrections after the review first added five pages (201); shorter wordings of the same corrections and a
  further 0.18fr for the results column brought the edition back to 196. A
  scratch build, the page ledger and the early layout check decide before the commit, `tests/test_layout.py` in a
  host ticket after it.
- **A layout that does not settle.** The answers to the second review first gave three more pages and, in chapter
  13, a compile that did not converge in five passes: with the allowlist paragraph one line longer, the first rows
  of the next table stood within one paragraph step of the foot of the page, and the lead-in under the section
  heading read the state of an earlier pass. The `dontAsk` cell of the table above now takes two lines instead of
  three, which gives the room; the compile settles and the edition has 196 pages. The cause is the layout's:
  a lead-in's space above depends on a state read from the previous pass. It is left for a Change of its own;
  `tests/test_publication.py` refuses any compiler warning, so an edition in that condition cannot be proved.
- **Scope of the test.** The runs show what happened in one version of one host on one machine; appendix D says so.
