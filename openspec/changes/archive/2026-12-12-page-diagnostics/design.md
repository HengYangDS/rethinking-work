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
- One evaluation of the book per invocation, and at most one read of the PDF's page boxes and one of its text,
  whatever the invocation reports.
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
compares. The six separate layouts `layout-early.py` runs become one. Measured 2026-12-09 on the 0.2.12 release PDF
(`build/evidence/diagnostics-compare-20261209/README.md`): `check` costs 27.4 s of CPU (14.62 s real, 22.72 s user,
4.70 s sys) against 104.3 s (83.58 s real, 99.28 s user, 5.00 s sys) for `layout-early.py`, and `all`, the ledger and
the five rules, runs in 7.86 s of real time where the four scripts in sequence took 53.20 s.

The declarations come from the layout module named on the command line, defaulting to
`publication/layout/style.typ`; the manuscript defaults to `book/main.typ` and the repository root to the module's own
`parents[2]`. No absolute path, no host name, no copy of a number.

### 2. The commands keep the formats

`ledger`, `slack`, `tails`, `check` and `all` print what the four scripts printed: the ledger's
`row/name/first/last/pages/lines` TSV with `total pages N` above it, or, against a baseline, only the changed rows as
`row N name: pages a -> b, last-page lines c -> d`; `ch#N`, free lines and the last line; a page's line count and
its paragraph tails; one line per finding. The numbers in old evidence files stay comparable, and a commit message
quotes a run the same way. One value moved: `slack` reads a page's foot as `layout-early.py` and `test_layout.py`
read it, the lowest body line, where `page-slack.py` took the line that sorts last by its top; on the 0.2.12 PDF that
is one chapter's free lines, by 0.09 line, and it is the value the edition's test computes.

`all` is the task's shape: one invocation, one layout, the ledger and the five rules of the built candidate.

### 3. `row N` is stated where it prints

The ledger row counts practice chapters, the closing and the appendices; the printed chapter number does not. Three
commit messages of 2026-11-28 to 12-09 took the row for the chapter number, and the script's comment was the only
place that said otherwise. The module's docstring, the task's comment in `publication/justfile` and the README
section each say it in one sentence; the printed rows stay as they were, so old ledgers compare.

### 4. The test builds a fixture

`tests/test_diagnostics.py` builds a three-chapter manuscript with its own small style module twice, clean and
seeded, runs the module against each, and reads its output: one row per chapter, a baseline whose last row changed, the
free lines and a two-character paragraph tail, and a seeded violation for each of four rules — a lone closing mark, a
code block split under the least part, a marked block split under it, and a page left short before a block that opens
the next page. The fifth, an opened justified line, has no seed that holds on both peers' Typst: its rule reads the
PDF's advance per character, and a fixture's stretch either merges into one word or splits into separate lines. Its
code path is the ported one, and `test_layout.py` holds the same rule on the edition. Two further cases copy the
fixture and change what it declares: one lowers `split-least`; the other changes `body-line`, `space`,
`whole-allowance` and the closing marks together, and requires every report that reads them to print the new values.
The body size and the opening bound feed only the opened-line rule, so the edition's test is what holds them.

The fixture is set in the supply's body face alone and built with system fonts ignored, so its layout is the same on
any host that has the supply; a compile warning fails the build. Each build runs on one thread and takes about a
second. It needs no review record, no PDF supply beyond `pdftotext`, and no network.

### 5. The page describes, it does not advertise

`docs/how-the-repository-is-built.md` follows the journey `CONTRIBUTING.md` states and names each owner the
repository already has: source owners, the one task interface, edition identity from Git, pinned supply, the
proof and both forges, acceptance, release and delivery. Every claim is read from the repository at this head;
the limits it states are the repository's own (an independent-machine build is unqualified; a passing build is not
an accepted edition). No number is copied that a task computes.

## Risks / Trade-offs

- The five rules are written twice: in `report_check` here and in `tests/test_layout.py`, with the same character
  class, tolerances and gap formulas; both read their numbers from `style.typ`, but nothing holds the two codes equal.
  A rule changed in the test and not here makes the early report disagree with the gate. This Change moves the report
  into the repository and does not merge the two; one implementation that `test_layout.py` calls is the next step,
  owned by this repository's layout capability, and the duplicate is retired when the test calls the module's rule
  functions.
- A report is only as fresh as the PDF it reads, and the module cannot tell a stale PDF from a fresh one. Every
  report reads the page count twice, from the text and from the page boxes, and refuses when the two disagree,
  because a short read shifts every row after it; a PDF built for other inputs still reports its own pages without a
  word. The caller states the PDF it reads: the task prints the candidate's path, and `scratch-build.sh` names the
  module and the PDF it built.
- The fixture's own layout may differ from the book's as the layout changes; it asserts the module's behaviour, not
  the book's pages, so a layout change does not reach it.

## Independent review

One reviewer that had not seen the Change read `a25056f` against `bb54480` on 2026-12-09 and reported twelve findings
(`build/evidence/lane-20261209-page-diagnostics/review-a25056f.md` in the canonical checkout). Each is answered here
or in the code of the commit that closes task 5.2.

1. Only `split-least` was shown to be read. A second case now changes `body-line`, `space`, `whole-allowance` and the
   closing marks and requires `slack` and `check` to print the new values; the body size and the opening bound feed
   only the untested opened-line rule, as decision 4 states.
2. The five rules exist twice. Recorded under Risks with its owner and retirement condition; not merged here.
3. The proposal's premise about `AGENTS.md` was stale. The proposal now names the Change that retired the folder, and
   `AGENTS.md` names `publication/diagnostics/` again.
4. The proposal promised five seeded rules. It now says four and why.
5. Error paths ended in tracebacks. A failing tool stops the report with its name and its own message; the PDF, the
   baseline and the ledger are checked before any evaluation; `--input` must be `NAME=VALUE`; a book without chapter
   marks or breaks, a page range outside the PDF and a baseline line that is not a ledger row are refused by name.
6. The docs page said CI runs on every push. It and `README.md` now name the branches, the tags and merge requests.
7. Two design claims were wrong. Decision 3 now names where `row N` is stated; the fixture builds pass `--jobs 1`, and
   the phrase "the light set" is gone from `tests/README.md`.
8. `feet()` returned an unused second value with an undeclared length. It returns the feet alone.
9. `measure-chars` was read and never used. It is no longer read.
10. `all` printed the rules before the ledger. It prints the ledger first; the PDF-read wording is aligned with the
    spec everywhere. The findings stay sorted by page and then text, so a report is the same on every run.
11. The fixture's faces depended on the host. It names the supply's body face alone and is built with system fonts
    ignored; a compile warning fails the build.
12. A word was missing from the test's docstring. Restored.

### Second review, after the policy fix

One reviewer that had not seen the Change read `4cd9b14` against `3f359b1` on 2026-12-10 and reported eight findings
(`build/evidence/lane-20261209-page-diagnostics/review-4cd9b14.md` in the canonical checkout). Each is answered here
or in the code of the commit that closes this review.

1. `check` and `slack` skipped the two-read guard. Both now read the page count twice before printing a line, as
   `ledger` and `tails` do; the design's statement holds of every report.
2. Task 5.3 said the first policy failed "both tests". It failed `ruff check`; the task now says so.
3. The proposal and the changelog said the policy is "held to" as a whole. They now scope that to the format policy
   the format gate reads, and say the lint selection is what a person running ruff directly meets.
4. Decision 1 cited cost figures no record held. It now cites the comparison record's measured figures.
5. Task 1.1 said the ledger has 43 rows. It has 42, on 43 lines with the header.
6. The comparison record cited a `f-ledger.txt` that does not exist. It now cites `f-all.txt` lines 1-43.
7. No test ran `all`. A seventh case now requires the ledger's rows before the five rule lines on the fixture.
8. A page with no body line raised `KeyError` from `feet[number]`. `Book.foot` and `Book.lowest` now refuse such a
   page, and a PDF with no body page at all, by name.
