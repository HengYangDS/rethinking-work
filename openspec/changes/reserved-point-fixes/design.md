## Context

The read-only check of 2026-12-19 (`build/evidence/full-audit-20261217/reserved-check-20261219/`) compared the 184
review points that lie in the paths `manuscript-spec-fixes` and `layout-book-ruler-fixes` reserved with dev
`82773ad`. It left 73 points open (two high, 35 medium, 36 low), one unsure (P055) and three defects found beside
the points; its `README.md` lists each with the review's text and the reason it is still open. Point numbers below
are the check's (`merged.tsv`); each point is read again on this lane's head before it is answered.

## Goals / Non-Goals

The goal is that every open point and side finding has an answer at its owner: a confirmed defect is fixed, with a
test that fails on the old file where the defect is in code, a check or a result a test can hold; a point whose
remedy would make the text less true, or that the current text already answers, is recorded here with its reason.
Not in scope: release, tag or `main`; the reviews in `publication/acceptance/reviews.toml` other than this head's
reading and commands review; the shared drivers and queue scripts, which other sessions own.

## Decisions

- Specifications (P103, P105, P109, P110, P111, P113, P114, P115, P117, P118, P119, P120, P121, P123, P124, P126). A
  requirement is restated when the check holds the better rule, and the check is brought to the requirement when the
  requirement is the rule the book needs:
  - Brought to the requirement: P110, the layout keeps 周 and a span's unit with the number before it, as it keeps
    the date and time units; P111, the page report names a split code block no longer than the declared whole lines
    (the declaration gains `whole lines`), and the heading's room is held by the layout itself, so the scenario says
    so; P120, the running-head test examines the pages from the first part's title page on, as the restated scope
    says.
  - Restated: P109 fails a character set in a face the layout does not declare, the code face's fallbacks being declared with it; P103 names the checks that "The stages of qualification" lists as the stages; P105 states the duty as
    the editor's, since the record counts settled and declined points and cannot show an open one; P113 names the
    declared whole allowance and the cards and lead-ins the rule measures; P114 states the runner without the faces;
    P115 limits the declaration to the layout's lengths and line-break marks, the comparison precision and Unicode
    classes being the reports' own; P117 names the hand-written relative references a move leaves stale, which the
    references test reports; P118 adds 练X and 附录 X and the exception of a quotation; P119 defines adjacency over
    chapter openings and reports the file and reference; P121 states the exception of a sentence that names the
    place itself (`place: false`); P123 adds `publication/` and the `publication` package; P124 states that the
    archive test removes inherited paths and the user site, not the host's site-packages, which a reader's Python
    also reads; P126 limits the inline rule to the declared inline-command width.
- Printed commands (P020, P082, P097). Each block stops at its first failed step: the here-document's opening line
  ends with `&&` so the chain continues only after it (P082); the loop runs in a subshell that exits on the first
  failure, and the chain continues on its status (P097); the sandbox probe's working directory is made under the home
  directory, so its first line tests the working directory alone (P020). Each form was run in sh, bash and zsh.
- Layout helpers (P127, P128, P129, P130, P131, P133). `diagram-node` refuses emphasis with quiet; `figure-edge`
  sets its label's size and colour itself; the contents' part row is sticky like every heading-like block; the test
  finds the title page by its whole value and reads a part row's page; the notice test reads the version from
  `packages.typ`; the comment on `chaprun` shows its output.
- Companion checks (P102, P143, P150, P159, P161, P162, P164, P169, P177, P182, and the `capped()` finding). Each
  gets a test that fails on the defect the point names. The shipped case data stays as it is, because the book prints
  counts taken from it; a boundary or fallback is exercised in a temporary copy.
- Manuscript. Each point below was read again on the lane's head and answered as follows.
  - READMEs and reading order (P001, P002, P011, P012, P014, P015). `book/README.md` names what `metadata.typ` holds
    and who reads it, the part declarations' `asks`, `hint` and `map`, `closing.typ`'s two openings and the back
    matter's index, colophon and `index.typ`; `book/parts/README.md` names the index and limits the hands-on sections
    to the chapters that have one. A chapter file's label is its name, so `manuscript.typ` derives each part's span
    from its files, and the one-chapter part no longer says so.
  - Edition name (P013). A draft follows a version only when the tag `v<VERSION>` is in its history
    (`git merge-base --is-ancestor`), as the `edition-identity` delta now states; `tests/test_practice_pack.py` tags a
    commit outside it and finds the draft's inputs unchanged. The hosted workflow checks out with `fetch-depth: 0`,
    so the whole history is there to test.
  - Printed facts that disagreed with their source (P005, P017, P024, P031, P034, P035, P042, P045, P047, P048, P049,
    P051, P052, P068, P070, P071, P073, P074, P076, P081, P086, P099). Each sentence now says what its source does:
    one dash row; both forms of Ollama's cloud tags, as ollama.com lists them on 2026-12-19; the blocked state's four
    items; the reading condition of `~/.claude/CLAUDE.md`; the scope rule in the sample brief; a test that separates
    nothing claims nothing; Codex's default once a folder is trusted (`workspace-write` with `on-request`, from its
    source); the paper as subject; the three costs left out of the example and the reviewer's recheck; who drafts
    the acceptance standard before the pilot; two paragraphs in the sample; the first-encountered kind as the
    invariants chapter defines it; 三个练习; why the answer checks the check before the reasoning; the figure beside
    the answer whose figures it shows; one run that said nothing; the abridged diff; the circle the decision owner
    consents to, with reading a credential's value left to a person; the test command in the opening; a stage that
    holds two grades, as the department's guidelines (`docs/grow.md` at their tag v11.1.0) define them, the band
    setting the kind of responsibility and the grade its reach; each member owning a domain, with 口径 marked
    where it is defined.
  - Commands and practices (P053, P056, P078, P080, P092, and the two `first.typ` findings). The key's terminal starts
    no agent; the bank deleted is `$BANK`, and a taken id changes its suffix; `reconcile` is registered with
    `--catch-up off`, and the default is named; the output checker's limit is stated; the session lookups print the
    first prompt; the diff check expects no commit of the agent's; the latest Codex record is found by its name,
    which holds its start, the same on macOS and Linux.
  - Derived numbers and marks (P067, P087). `question-ref` prints a question's number from its label; the 六问 mark
    stands in the paragraph that lists them.
  - Companion checks (P066, P150, P159, P161, P162, P164, P169, P182). `tests/test_printed_answers.py` runs each printed
    answer on a copy of its case, so the shipped data, whose counts the book prints, stays as it is; each case fails on
    the mutation its point names (`row_no` ascending, `<` at the cutoff, a fallback to a valued revision, an inner
    join, the old delisting rule). `classify.sql` explains a security absent from B only by its delisting, through its
    last trading day; `known-bad.sql` differs from `known-good.sql` only in the cutoff; `observe.sql` says where it
    runs. `exercises/README.md` limits what the pack's check holds of `assessment/` and names the sheets read by
    hand (P143). The archive note prints the Linux command and what the folder's list proves (P138), and the pack
    test runs each printed command whose program the system has.
  - Unsettled (P055). Whether the 45-second gap contradicts the stated wait depends on the 11-18 run record and on
    what Hindsight's `cli_put` id encodes, neither of which is in the repository; the passage stays as it is.
- Tool survey. Before `tests/test_printed_answers.py` was written, `tool-survey` listed no deployed Skill, library entry
  or CLI that runs a book's printed answers against changed case data; the module reuses `test_exercises.run`.

## Review answers

The independent review of the patch (thirteen findings and one older defect) is answered in the change:

1. The contents test joined each `pdf:line`, where pdftotext puts a row's part, name and page on three lines; it now
   reads the rows a reader sees (`visual_lines`).
2. The draft rule had no requirement: the `edition-identity` delta says "tagged in its history" and adds the scenario
   of a tag on another line; the justfile's comment says the same.
3. Reading a credential stays in the outer circle as `boundaries.typ` lists it; after the consent, the step that must
   read the value is still a person's. Delivery and use for a high-risk purpose are told apart.
4. The opening gives the test command to the first two people only, as the runs in `agent.typ` and the table of runs
   did.
5. The leading chapter keeps the branch where the earlier check does not cover the case: it is handled as a first
   encounter.
6. Typst 0.15.1 sets a character no face holds without a warning, so the glyph scenario fails what the embedded-font
   check reads, a character set in an undeclared face; the compile-warning comment names what a warning shows.
7. The instruction-file sentence lists the memory index the sample prints.
8. The worked diagnosis says which test would separate the two explanations and puts it in the next step.
9. The pack test runs every printed checksum command whose program the system has; the note sends only a released
   archive to the release page.
10. The adjacency scenario keeps the chapter a linked reference should name, which the references test reports.
11. The growth chapter states only what the department's guidelines define: two grades to a band, the band setting the
    kind of responsibility and the grade its reach.
12. The TeamAI walkthrough runs its last four commands in one group after `cd`, so a failed clone or directory change
    runs none of them.
13. The work chapter says each member owns their own domains, as the glossary allows more than one.

The pack test's second tag carried `-m`, so both tags were annotated; the message now belongs to the annotated tag's
options and the second tag is lightweight.

## Risks / Trade-offs

- Restating a requirement to match its check could lower the bar. A requirement is restated only where the check
  already holds the rule the book needs, or where the stricter text names something no check can read (P105's open
  point, P124's host site-packages); where the requirement is the better rule, the check is brought to it.
- The book changes in many places. Each passage is read by a reader who did not write it, the edition is built and
  measured against the 210-page ceiling, and the page report must name no broken layout rule.
