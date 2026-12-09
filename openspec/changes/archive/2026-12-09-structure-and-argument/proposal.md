## Why

Two panels of six release readers each scored the frozen draft of `6ba63ad` (200 pages) on the rubric of the
route to 90 (`build/evidence/expert-committee-20261130/route-to-terminal-20261202.md`). Twelve opinions are in. Their
mean is 85.63 against the gate of 90, with 26 of 84 dimension scores at 90 or above, so the scale can award 90. The
lowest dimensions are 结构 (81.11%) and 成书 (82.92%); the same instrument read 0.2.10 at 83.17 and 83.00, so the
draft's sentences already stand where the last edition stood, and what remains is not in them.

The lowest scores name the same layers. No numbered part opens on a page of its own, so the structure is invisible:
part three holds 47 pages against part six's 3 and the closing's 1. The apparatus is thin: the index runs one page at
chapter level, the licence stands in the contents page's footer, the sixteen checklists carry no number. And a few
arguments are missing: the organisation the title promises, how responsibility divides against the classic principle,
what a goal looks like as a team writes it, and how paying by attainment meets the evidence on motivation.

The author decided on 2026-12-06 at 21:48 to rebuild the skeleton and the argument and measure once more.

## What Changes

- Every numbered part opens on a title page: its number, its name, one sentence on what the part asks, and a short
  reading hint. The pair 一个人 / 一群人 keeps its deliberate mirror; part six gains pages instead of a new name.
- Part three hangs its chapters under the model's six properties: its title page carries the map from property to
  chapter, and catalogue-like tool material moves to Appendix C. The four pages this was estimated to return were not
  found when measured (task 2.2).
- The closing numbers the predecessors and sets the extra step in a paragraph of its own. The growth of part six to
  6–8 pages and of the closing to 2–3, proposed here, is left to the next edition (design, Decision 11).
- The preface fits in two pages; the contents gain four reading paths, for a starter, a member, a team lead and a
  reviewer.
- The apparatus: a colophon page of its own, a one-page index with subject entries and the checklists' entries,
  checklists numbered in reading order and listed under the index's 做法清单 entry, and figures 2, 7 and 9 split, cut
  or reset.
- The argument: where the book stops short of the organisation the title names, an attribution check with appraisal
  kept apart from reward, a goal form a team can write, paying by attainment against the view that reward crowds out
  interest, and a table of team measures.
- Each of the four practice groups states a goal, a time and the mark that shows it is done; Appendix A closes with one
  exercise that joins them.
- The sentences and facts the readers named are corrected, including the afterword's date.
- The edition stays within its 200-page ceiling. Cuts land before additions, and each batch returns the pages it adds.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `manuscript-structure`: every numbered part opens on its title page; the checklists carry one number each in reading
  order and are listed by name under the index's 做法清单 entry.
- `reader-exercises`: each practice group states its goal, its time and the mark that shows it is done.

## Impact

`book/` (parts, front and back matter, layout style), `publication/layout/`, `tests/test_publication.py` and
`tests/edition.py` for the new checks, the practice pack's evaluation ruler, `CHANGELOG.md`, and `publication/acceptance/reviews.toml` before
the archive. The page ceiling and the layout rules stay as declared. Two sessions that have not seen this Change
measure the finished draft once; their result is evidence for the next edition, not a task of this Change.
