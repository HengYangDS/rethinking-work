## Context

The page reports decided every page change since 2026-11-28. They run from the host's driver folder, outside the
repository, so they are kept by habit, not by a test. `publication/layout/style.typ` declares every number they
measure with (`body-line`, `measure-chars`, `split-least`, `whole-allowance`, `open-most`, the closing marks); each
script reads some of them, and none reads the same evaluation twice. `tests/test_layout.py` checks the same five
rules `layout-early.py` reports early, on the built edition, in a ticket.

Survey (2026-12-09, `tool-survey`): no deployed Skill, library package, market tool or installed CLI reports a Typst
book's per-chapter pages, free lines or paragraph tails; PDF tools (`pdfinfo`, `pdftotext`, `pdffonts`) supply the
reads. The four scripts are the whole of what exists, and `tests/edition.py` already holds the facts one layout
yields.

## Goals / Non-Goals

**Goals**

- One module inside the repository owns every page report, so a clone can run it and a test can hold it.
- One evaluation of the book and one read of the PDF per invocation, whatever the invocation reports.
- The printed formats the evidence files and the host scripts read stay as they are.
- One page states how the repository is built and why, from what the repository holds.

**Non-Goals**

- No layout rule, threshold or printed text changes. The module reports; it does not decide.
- No new CI job, no publication step and no test in the heavy set: the fixture is seconds long and the module's own
  reads are light.
- The host driver's other scripts (ticket, commit, release, publish) stay where they are: they are ETHOS glue that
  ETHOS itself is moving to its declared home, and this Change only retires their four page scripts.

## Decisions

### 1. One module, one evaluation

`page-diagnostics.py` asks one `typst eval` for every fact it needs — chapter marks, the places of the blocks and
breaks the rules read, the split marks, the page turns, and the layout's declarations, imported inside the book's own
evaluation — and reads the PDF twice, `-bbox-layout` for the page boxes and `-layout` for the lines of text one rule
compares. The six separate layouts `layout-early.py` runs become one. Measured 2026-12-09 on the 0.2.12 release PDF:
`check` takes 17.0 s of CPU against 58.2 s for `layout-early.py`, and the task that prints the ledger and the rules
takes 8.3 s of wall time against the 9.4 s compile. One one-thread compile of the book is 9.42 s wall, 8.98 s CPU.

The declarations come from the layout module named on the command line, defaulting to
`publication/layout/style.typ`; the manuscript defaults to `book/main.typ` and the repository root to the module's own
`parents[2]`. No absolute path, no host name, no copy of a number.

### 2. The commands keep the formats

`ledger`, `slack`, `tails`, `check` and `all` print what the four scripts printed: the ledger's
`row/name/first/last/pages/lines` TSV with `total pages N` above it, or, against a baseline, only the changed rows as
`row N name: pages a -> b, last-page lines c -> d`; `ch#N`, free lines and the last line; a page's line count and
its paragraph tails; one line per finding. The numbers in old evidence files stay comparable, and a commit message
quotes a run the same way.

`all` is the task's shape: one invocation, one layout, the ledger and the five rules of the built candidate.

### 3. `row N` is stated where it prints

The ledger row counts practice chapters, the closing and the appendices; the printed chapter number does not. Three
commit messages of 2026-11-28 to 12-09 took the row for the chapter number, and the script's comment was the only
place that said otherwise. The module prints its header line once per run and its docstring states it; the README
section says it in one sentence.

### 4. The test builds a fixture

`tests/test_diagnostics.py` builds a three-chapter manuscript with its own small style module twice, clean and
seeded, runs the module against each, and reads its output: one row per chapter, a baseline whose last row changed, the
free lines and a two-character paragraph tail, and a seeded violation for each of four rules — a lone closing mark, a
code block split under the least part, a marked block split under it, and a page left short before a block that opens
the next page. The fifth, an opened justified line, has no seed that holds on both peers' Typst: its rule reads the
PDF's advance per character, and a fixture's stretch either merges into one word or splits into separate lines. Its
code path is the ported one, and `test_layout.py` holds the same rule on the edition. One further case copies the
fixture, lowers its declared `split-least`, and requires the report to read the new value.

The fixture is built by the same module's own tools on one thread; it is seconds long and belongs to the light set.
It needs no review record, no PDF supply beyond `pdftotext`, and no network.

### 5. The page describes, it does not advertise

`docs/how-the-repository-is-built.md` follows the journey `CONTRIBUTING.md` states and names each owner the
repository already has: source owners, the one task interface, edition identity from Git, pinned supply, the
proof and both forges, acceptance, release and delivery. Every claim is read from the repository at this head;
the limits it states are the repository's own (an independent-machine build is unqualified; a passing build is not
an accepted edition). No number is copied that a task computes.

## Risks / Trade-offs

- The module becomes a second reader of the layout's facts beside `tests/edition.py`. They read different things: the
  test holds rules on the edition; the module reports pages for a person. Both read the numbers from `style.typ`, and
  neither holds a copy.
- A report is only as fresh as the PDF it reads, and the module cannot tell a stale PDF from a fresh one. It reads
  the page count twice, from the text and from the page boxes, and refuses when the two disagree, because a short read
  shifts every row after it; a PDF built for other inputs still reports its own pages without a word. The caller
  states the PDF it reads: the task prints the candidate's path, and `scratch-build.sh` names the module and the PDF it
  built.
- The fixture's own layout may differ from the book's as the layout changes; it asserts the module's behaviour, not
  the book's pages, so a layout change does not reach it.
