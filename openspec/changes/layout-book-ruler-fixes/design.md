## Context

The review of 2026-12-17 found points in the book, the layout and the exercise templates. Another lane holds the
points outside these paths; this Change takes the ones inside them: six in `publication/layout/style.typ`, one high
point and its neighbours in the Hermes walkthrough of `book/parts/orchestrate.typ`, and the symlinked `runs` folder
of `exercises/templates/eval/model_ruler.py`. Each is reproduced by a failing test or specimen before the fix.

## Goals / Non-Goals

The goal is that every layout helper does what its comment states, the walkthrough cannot start the paid turn or
a cron job before the reader asks for it, and the ruler never removes or writes through a symbolic link. Not in
scope: the other points of `next-change-scope.md`, the manuscript outside the one walkthrough passage, and any
publication, release or tag authority.

## Decisions

- **Opening-mark paragraph (`show par`)**: the rule computes the paragraph's shown form once — with
  `par(h(-0.5em) + it.body)` when it opens inside a tag with an opening mark — and then runs the same
  `introduces(words)` branch, sticky lead-in block and `last-set` update as any other paragraph. An alternative that
  repeats the lead-in logic inside the opening-mark branch would keep two copies of the rule; rejected.
- **A chapter's closing**: `closing` keeps `breakable: false` and its label. In `show par`, a paragraph is the one
  directly before a closing when the last `par` before the next `<closing-block>` sits at the paragraph's own
  page and position (`here()` in a show-rule context does not compare equal to the queried location, so the
  position and page are compared instead). That paragraph is wrapped in `block(sticky: true, it)`; `sticky`
  holds a block to the block after it, and a sticky closing itself cannot hold to the block before it.
  - Alternative: change the 17 manuscript `#closing[...]` calls to include the preceding paragraph inside the
    unbreakable block. That moves one to a dozen lines at once and shifts pagination, and makes the manuscript
    restate a layout rule; rejected.
  - A code block directly before a closing (three chapters) is not changed: the finding names the paragraph and
    the helper's comment speaks of it.
- **`tabref(row:)`**: only the table's body cells take part in the row lookup; the header cell is filtered out
  instead of flattened into the row list, so a column heading cannot be named as a row.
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
  the exercise `hermes cron status` and `hermes gateway stop` end it, and a paused job is resumed with
  `hermes cron resume <job id>` if it is wanted. The event check lists `claimed`, `spawned`, `worker_result` and
  `completed` in that order, since `worker_result` is a separate event kind before `completed`.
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
