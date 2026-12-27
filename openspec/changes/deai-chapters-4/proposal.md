# Rewrite the remaining chapters of parts one and two for a human voice

## Why

The owner read 1.0.6 and found that the whole book still reads as AI-written (2026-12-25 05:59). The expert
committee traced it to predictable syntax and composition and recommended rewriting chapter by chapter in
batches by part (`build/evidence/deai-20261225/report.md`, 3.5). The rule source landed in Change `deai-prose`
(`f1446dfb`); the pilot chapters 3, 11 and 30 in `pilot-chapters` (`54e8ccb7`); chapters 10, 12, 13, 20 and 27
in `deai-chapters-1` (`5cbe5f5`), released in 1.0.7; chapters 9, 14 to 19 and 21 in `deai-chapters-2`
(`2e13274`), released in 1.0.8; and chapters 22 to 26, 28, 29 and 31 in `deai-chapters-3` (`f2d8bd9`),
released in 1.0.9. On 2026-12-27 at 21:04 the owner said 「继续推进理想终态」: the next batch is the remaining
chapters of parts one and two, chapters 1, 2, 4, 5, 6, 7 and 8.

## What Changes

- `book/parts/work.typ` (chapter 1, 「工作是什么」): the lead, the industry classification table that went green,
  what 做完 means, what one piece of work can leave behind, the five stages and where the time went, the craft
  hidden inside doing the work, and the unit the book speaks of (team, then organization) are rewritten; the
  figure and references stay.
- `book/parts/change.typ` (chapter 2, 「什么变了」): the lead, the full comparison of two vendors' daily quotes,
  from answering to working on and on, what became cheap, who does the work now, why a finished look no longer
  shows reliability, where the bottleneck moved, and the table of what changed are rewritten; every table and
  reference stays.
- `book/parts/question.typ` (chapter 4, 「先问对问题」): the lead and the coverage ratio in the group chat, the
  five questions of part two, looking at the data first, what is seen and what is thought (six kinds of
  statement), who decides what, the six things to settle before starting, where to stop, how to ask an agent,
  and what to do when the question will not settle are rewritten; every table, the sample commission and the
  closing note stay.
- `book/parts/knowing.typ` (chapter 5, 「知道自己知道什么」): the lead and the field's availability time, what
  was heard and what was checked, why official sources also err, what a fact states, what was known at the
  time (availability time, look-ahead bias, survivorship bias), the limits of the storage time, saying what
  is not known, and why not everything can be checked are rewritten; the sample commission and the closing
  note stay.
- `book/parts/model.typ` (chapter 6, 「建一个够用的模型」): the lead, the five causes of the quote differences
  and their predictions, what a model is, why it matters more now, how to build one, why a plausible
  explanation can still be wrong, and why the model only has to be good enough are rewritten; the list stays.
- `book/parts/bounds.typ` (chapter 7, 「有边界的结论」): the lead and the two tests of one holding and fund-flow
  dataset, what a conclusion contains, how far the evidence reaches (what is seen and what it cannot support),
  how far a status goes, an implausibly good result as a clue, the result that is 未能比对, why refusing to
  say is also wrong, and why a conclusion changes are rewritten; every table stays.
- `book/parts/choice.typ` (chapter 8, 「取舍」): the lead and the paid tool tried twice, what is worth asking,
  comparing several options side by side, whether a step can be undone, who decides, the three states of a
  decision, and why not doing something is also a result are rewritten; the references stay.
- `publication/acceptance/reviews.toml`: the commands review and the reading of the changed passages by
  readers who did not write them.
- `CHANGELOG.md`: one Unreleased entry.

Numbers, commands and their parameters, quoted words, limits, who answers for what, and chapter and table
references stay as they are. No chapter is merged or renamed, no term is renamed, no name or quotation is
invented. The practice chapters, the closing, the afterword and the appendices, and the chapters already
rewritten are not in this Change.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The rewrite stays inside the requirements of `chinese-prose`, `book-argument`, `manuscript-structure`
and `reader-exercises`; `.openspec.yaml` sets `skip_specs: true`.

## Impact

Seven chapter files of `book/`, `publication/acceptance/reviews.toml` and `CHANGELOG.md`. The edition's page
count is measured against the baseline of 212 pages and the ceiling of 256. No release, tag or publication of
`main` is authorized by this Change.
