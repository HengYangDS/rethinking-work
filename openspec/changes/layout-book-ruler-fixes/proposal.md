## Why

The whole-repository review of 2026-12-17 (`build/evidence/full-audit-20261217/ocr-whole-*.json`, grouped in
`next-change-scope.md` §E and §F) left defects in the layout helpers, the Hermes kanban walkthrough and the model
ruler. The layout helpers let a lead-in that opens inside an element stay at a page foot, strand a chapter's closing
lines on a page of their own, accept a column heading as a table row and a table label as a figure reference, drop an
index subentry whose parent has no sort key, and describe the chapter-reference helpers wrongly. The walkthrough
creates a ready card on a board that a running gateway polls every 60 seconds, so the paid turn can start before
the preview and model-calling cron jobs can fire without the reader's say. The ruler's `--ask` run removes `.sql`
files through a symbolic link named `runs`. Each point has a specimen or a test; the bold opening-mark lead-in specimen
also passed on the old rule under Typst 0.15, so it pins the outcome under either rule.

## What Changes

- `publication/layout/style.typ`:
  - A paragraph that opens inside an element with an opening mark takes back the half cell first, then runs the same
    lead-in and state logic as any other paragraph; a paragraph of its own that starts with `#h(-0.5em)` is not
    taken for the shifted one.
  - The paragraph directly before a chapter's closing block sticks to it, and only that paragraph: a table, list,
    enumeration, code block, heading, figure or block holding a paragraph between them leaves it in place. The
    closing moves to the next page with the paragraph instead of standing alone there.
  - `tabref(row:)` reads the table's body cells only, so a column heading or a table footer cell is refused as a row.
  - `figref` accepts one label that marks an image figure and fails the compile for anything else.
  - `book-index` fails the compile when a subentry mark's parent entry has no declared sort key.
  - The comment on chapter references names `chaprun` for several targets and its actual output `第九、十章`.
- `book/parts/orchestrate.typ`: the kanban walkthrough checks `hermes cron status` and stops a running gateway before
  creating the card, tells the reader to pause or remove model-calling cron jobs before the real dispatch, checks the
  gateway again after the exercise and stops it when it was not running before, and lists the events in the order
  they are recorded: `claimed`, `spawned`, `completed`, `worker_result`.
- `exercises/templates/eval/model_ruler.py`: an `--ask` run refuses a `runs` folder that is a symbolic link before
  removing or writing anything and exits 2; the README says so.
- `tests/test_layout_helpers.py` (the specimen helpers and the three layout-helper test classes, split from
  `tests/test_layout.py` to stay under the code-size ceiling) and `tests/test_model_ruler.py` gain a specimen or case
  for each point, failing on the old code and passing on the new except the bold opening-mark lead-in specimen,
  which passed on the old rule and gives the same outcome on the new one; the specifications state the behaviour.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `layout`: a lead-in that opens inside an element is handled as any other lead-in; a chapter's closing stays with
  the paragraph before it; table-row and figure references fail the build on what they cannot name.
- `manuscript-structure`: an index mark under a parent entry without a sort key fails the build.
- `reader-exercises`: a ruler run refuses a `runs` folder that is a symbolic link before touching it.

## Impact

`publication/layout/style.typ`, `tests/test_layout.py`, `tests/test_layout_helpers.py`, `book/parts/orchestrate.typ`,
`exercises/templates/eval/model_ruler.py`, `exercises/templates/eval/README.md`, `tests/test_model_ruler.py`, the main
specifications of `layout`, `manuscript-structure` and `reader-exercises` through this Change's deltas, and
`publication/acceptance/reviews.toml`. The book's text changes in one passage; the edition's pagination may move by
the corrected lead-in and closing placement and stays within the page ceiling.
