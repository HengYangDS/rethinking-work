## Context

The review of 2026-12-17 found points in the book, the layout and the exercise templates. Another lane holds the
points outside these paths; this Change takes the ones inside them: six in `publication/layout/style.typ`, one high
point and its neighbours in the Hermes walkthrough of `book/parts/orchestrate.typ`, and the symlinked `runs` folder
of `exercises/templates/eval/model_ruler.py`. Each point is answered by a test or specimen except the bold
opening-mark lead-in, whose specimen also passes on the old rule because Typst 0.15 re-applies `show par` to the
paragraph it returns; that specimen pins the outcome under either rule, not the single-pass order. The new specimen classes took
`tests/test_layout.py` past ETHOS's 500-line ceiling, so the specimen helpers and the three classes that use them
move to `tests/test_layout_helpers.py`, as `check-fixes-2` moved the diagnostics rules' direct cases.

## Goals / Non-Goals

The goal is that every layout helper does what its comment states, the walkthrough cannot start the paid turn or
a cron job before the reader asks for it, and the ruler never removes or writes through a symbolic link. Not in
scope: the other points of `next-change-scope.md`, the manuscript outside the one walkthrough passage, and any
publication, release or tag authority.

## Decisions

- **Opening-mark paragraph (`show par`)**: the rule computes the paragraph's shown form once — with
  `par(h(-0.5em) + metadata("shifted-par") + it.body)` when it opens inside a tag with an opening mark — and then
  runs the same `introduces(words)` branch, sticky lead-in block and `last-set` update as any other paragraph.
  Typst 0.15 re-applies the rule to the returned paragraph; the metadata marks it as the shifted one so the second
  pass only compares it with a closing's neighbour and leaves the state update to the first pass. A guard on the
  leading `h(-0.5em)` alone would also catch a paragraph that begins with `#h(-0.5em)` of its own. An alternative
  that repeats the lead-in logic inside the opening-mark branch would keep two copies of the rule; rejected.
- **A chapter's closing**: `closing` keeps `breakable: false` and its label. In `show par`, a paragraph is the one
  directly before a closing when the last block-level element before the next `<closing-block>` is the paragraph
  itself, matched by `it.location()`. The block-level elements are the locatable ones in Typst 0.15: `par`,
  `table`, `list`, `enum`, `raw.where(block: true)`, `heading` and `figure` (`block` is not locatable); a paragraph
  inside a quote, grid or block is the last of them and so counts as a block between. A bare spacing or page break
  is not locatable either and does not break the stick, and no chapter places one directly before its closing.
  Locations are compared rather than positions: `here()` moves with the paragraph as the sticky block shifts it, so comparing
  its position and page fed layout back into itself and the document did not converge within five attempts. An
  opening-mark paragraph is compared on its shifted pass, whose location is the one the layout places. That
  paragraph is wrapped in `block(sticky: true, it)`; `sticky` holds a block to the block after it, and a sticky
  closing itself cannot hold to the block before it.
  - Alternative: change the 17 manuscript `#closing[...]` calls to include the preceding paragraph inside the
    unbreakable block. That moves one to a dozen lines at once and shifts pagination, and makes the manuscript
    restate a layout rule; rejected.
  - A code block directly before a closing (two chapters: `book/parts/context.typ` and `book/parts/shared.typ`)
    is not changed: the finding names the paragraph and the helper's comment speaks of it.
- **`tabref(row:)`**: only the table's body cells (`func() == table.cell`) take part in the row lookup; a column
  heading or a table footer is excluded rather than read as a row, so naming either one fails the compile.
- **`figref`**: the label must occur once and mark one image figure (`func() == figure` and `kind == image`);
  another kind, a table or several marks fail the compile with the label's name. A table figure's default kind is
  `table`, so an existing table label is refused.
- **`book-index`**: before the top-level list is built, a mark with a `sub` whose `entry` is not a declared key fails
  the compile. The existing loops cannot see it because the subentry's full name `entry/sub` is itself a key.
- **`chapref` comment**: the comment names `chaprun` for several targets and prints its output `第九、十章`.
- **Hermes walkthrough**: the gateway ticks the board dispatch loop every 60 seconds across all boards, so the
  precondition is stated where the reader meets it, before the card exists: check `hermes cron status`; if the
  gateway is running, stop it with `hermes gateway stop`, because a ticket created while it runs can be claimed
  before `--dry-run` and the model can start. Before the real `dispatch --max 1`, `hermes cron list` shows the
  registered jobs; a model-calling job is paused (`hermes cron pause <job id>`) or removed
  (`hermes cron remove <job id>`) first. Dispatch starts the gateway, which fires the remaining cron jobs; after
  the exercise `hermes cron status` checks again and `hermes gateway stop` stops a gateway that was not running
  before, and a paused job is resumed with `hermes cron resume <job id>` if it is wanted. The event check lists
  `claimed`, `spawned`, `completed` and `worker_result` in that order: `kanban_complete` records `completed` during
  the worker's turn, and the gateway records `worker_result` when the worker exits
  (`hermes_cli/kanban_db.py`, `gateway/session_kanban.py`).
- **Model ruler**: in `measure`, after the briefs are read, `runs.is_symlink()` refuses the run with a message on
  standard error and exit 2 before `mkdir`, the removal loop and the `results.tsv` write. The test creates a target
  directory with a sentinel `.sql` file and a `runs` link to it, and asserts exit 2, no host call, the sentinel and
  the target's contents intact, and no `results.tsv` written.

## Risks / Trade-offs

- Making the paragraph before a closing sticky can move that paragraph with the closing a page later, leaving the
  previous page a few lines shorter. That is the intended trade against a closing stranded on its own page; the
  edition build's page count and page diagnostics are checked after the change.
- The walkthrough text now asks the reader to stop the gateway and pause cron jobs; a reader who skips a step sees
  the same paid turn or cron fire the audit described. The commands are the ones the installed Hermes exposes.

## Review

An independent reader that had not seen the Change reviewed 2750eee and raised five points, and a second reader
read the walkthrough passage in Chinese and raised five more. Each is answered in the Change:

1. The closing rule stuck the last paragraph before a closing rather than the one directly before it: with a table,
   list or other block between, the paragraph moved with that block. `stick-to-closing` now compares the paragraph
   with the last locatable block-level element before the closing, and `Closing` adds a case with a table, a list, a
   note and a heading between.
2. The two bold opening-mark specimens also passed on the old rule, since Typst 0.15 re-applies `show par` to the
   returned paragraph and the old branch reached the lead-in logic on that second pass; the Change's claims now say
   that the specimen pins the outcome under either rule, not the single-pass order. The opening-mark paragraph directly before a closing was broken by
   the same re-application; it is now compared on its shifted pass, with a case.
3. The walkthrough told the reader to restart the gateway after the preview, reopening the race the first step
   closes; that phrase is removed. The design counts two chapters with a code block directly before a closing
   (`book/parts/context.typ`, `book/parts/shared.typ`), not three. The event order now follows the source:
   `completed`, recorded during the worker's turn, before `worker_result`, recorded on the worker's exit.
4. `tabref(row:)` filtered only `table.header`, so a table footer still reached `.body` and stopped the compile; the
   filter now admits `table.cell` only, with a case.
5. The guard on a leading `h(-0.5em)` reserved any paragraph that starts with `#h(-0.5em)`; the shifted paragraph is
   now marked with `metadata("shifted-par")`, and a paragraph that starts with `#h(-0.5em)` runs the lead-in logic,
   with a case.

The Chinese reader's points were the repeated gateway sentence and sequence in the walkthrough paragraph (removed
and reworded), the missing distinction after the exercise between a gateway that ran before and one that did not
(now stated), the event order in the verification sentence (now `completed` before `worker_result`), and the
repeated 再建 (now 先建 … 再建 …).

A reader of f639b2ee raised four points on the same walkthrough, all taken: the gateway stop rule was stated twice in adjacent paragraphs (the lead-in now ends at 查网关 and the paragraph after the block maps each output to its command); 「回看」 at the `Spawned` line named looking back at past output rather than querying the gateway again (now 再查一次); 「巡一遍」 (now 巡检一遍); and 「领走」 in two new sentences (now 认领, the event name the section later uses).

The closing check first compared `here()` positions and pages, which fed layout back into itself and left the
compile with five unconverged-layout warnings; comparing the paragraph's own location instead gives a compile with
no warning and a 210-page edition, within the declared page ceiling.

An independent review of 49e6afff raised four points, each answered here:

1. `CHANGELOG.md` said the closing "does not stand on a page of its own again", which the rule does not promise: it
   leaves the closing alone when a block other than a paragraph stands directly before it, and two chapters end
   with a code block before `#closing`. The line now says that a closing that follows a paragraph stays on that
   paragraph's page.
2. `stick-to-closing` cannot see a bare spacing or page break between the paragraph and the closing, since Typst
   0.15 lets a query locate neither, so the scenario "A block stands between the paragraph and the closing" did
   not hold for them. No chapter places one there. The comment, the spec requirement and that scenario now name the
   kinds the query sees, and the decision above records the limit.
3. The bold opening-mark specimen does not pin the single-pass logic: unchanged on base `44a4b68` under Typst
   0.15.1 it passes as at head. The design and proposal now say that it pins the outcome under either rule.
4. The Hermes event order and pause/resume behaviour rest on the installed Hermes source, cited in the decision
   above, and the command review checked them there. The quick-reference table's kanban row lists command names
   only, as its other rows do, and the walkthrough states the gateway precondition where the reader meets it, so
   the book text is unchanged.
