# Proposal

## Why

The owner decided on 2026-12-14 to fix three plain defects and close the criteria route without another
measurement (owner words O303, after O302 rejected the retest method):

- Page 12 (invariants) says of the opening case 「是已经发生的事」, which states a case as having happened; the
  repository's rule is that examples are scenarios in the stated business context and the prose does not claim that
  they happened.
- Page 8 (change) gives the opening comparison's counts without marking them as set for illustration, as page 9 does
  for its own numbers.
- Page 2 (preface) says 「查询、数据处理和报告，都可以不经人读懂就做出来」: a universal claim that the paragraph
  before supports only for reports.

## What Changes

- Page 12: the arrival and finalization times of the opening case are named as facts of the kind the paragraph
  describes, without saying the case happened.
- Page 8: the comparison is introduced as a scenario (「设想」) with its numbers marked as set for illustration, and
  the week it takes is stated in the scenario's tense.
- Page 2: the universal 「都」 is removed; the sentence states what can be done, which the book argues throughout.

Nothing new is claimed.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. This is an editorial revision of the manuscript.

## Impact

Three files under `book/`: `front-matter.typ`, `parts/change.typ`, `parts/invariants.typ`; and the reviews recorded
in `publication/acceptance/reviews.toml`. The edition keeps at most 200 pages and no chapter gains a page. No
retest follows (O302, O303).
