# Rewrite the rest of parts five and six for a human voice

## Why

The owner read 1.0.6 and found that the whole book still reads as AI-written (2026-12-25 05:59). The expert
committee traced it to predictable syntax and composition and recommended rewriting chapter by chapter in
batches by part (`build/evidence/deai-20261225/report.md`, 3.5). The rule source landed in Change `deai-prose`
(`f1446dfb`); the pilot chapters 3, 11 and 30 in `pilot-chapters` (`54e8ccb7`); chapters 10, 12, 13, 20 and 27
in `deai-chapters-1` (`5cbe5f5`), released in 1.0.7; and chapters 9, 14 to 19 and 21 in `deai-chapters-2`
(`2e13274`), released in 1.0.8 (`e09f86c`). On 2026-12-27 at 14:10 the owner said 「继续推进理想终态」: the next
batch is the rest of part five (chapters 22 to 26, 28 and 29) and chapter 31 of part six.

## What Changes

- `book/parts/team.typ` (chapter 22, 「为什么还要团队」): the lead, why understanding cannot be done alone,
  the requester who works alone, how to divide the work, and what lets a small team serve more people are
  rewritten; the examples and references stay.
- `book/parts/roles.typ` (chapter 23, 「谁来做，谁负责」): the lead and the button that turns an alarm green,
  who a piece of work belongs to, who answers for it, the five roles, what lets one person take over from
  another, what needs consent, and when to stop are rewritten; every table and list stays.
- `book/parts/writing.typ` (chapter 24, 「写给人，也写给智能体」): the lead, writing as daily work, 信达雅,
  writing for agents, meeting minutes, asking someone for a decision, and checkable wording are rewritten;
  every table stays.
- `book/parts/review.typ` (chapter 25, 「评审与分歧」): the lead, the blind spot, what a review looks at,
  reporting as a check, where a disagreement lies, room for dissent, and handing a change to a review are
  rewritten; every command, output block and table stays byte-identical.
- `book/parts/standing.typ` (chapter 26, 「沉淀」): the lead, the four layers of an experience, why the
  reason is lost first, when to fix a thing in the system, the environment, the five things a good
  environment has, one source, where things are kept, and removing what was left are rewritten; every
  figure, note and reference stays.
- `book/parts/improve.typ` (chapter 28, 「怎样知道变好了」): the lead, output as a measure, the whole bill,
  the worked example of twelve briefs, introducing a new tool, ending a trial with a conclusion, how a
  practice enters the department's flow, and switching old for new are rewritten; every table and number
  stays.
- `book/parts/talent.typ` (chapter 29, 「目标与认可」): the lead, 成色, goals, evaluation, recognition and
  guidance are rewritten; the goal template stays.
- `book/parts/growth.typ` (chapter 31, 「一个人的成长」): the lead, the lower rungs of the ladder, doing and
  understanding, the first years, learning to understand, how to practise, a personal record, bringing up
  a newcomer, what stays in a person, the senior's road, and why it is one's own choice are rewritten; the
  1983 paper reference, figures and references stay.
- `publication/acceptance/reviews.toml`: the commands review and the reading of the changed passages by
  readers who did not write them.
- `CHANGELOG.md`: one Unreleased entry.

Numbers, commands and their parameters, quoted words, limits, who answers for what, and chapter and table
references stay as they are. No chapter is merged or renamed, no term is renamed, no name or quotation is
invented. The practice chapters (`练四`), the chapters already rewritten, and the closing, afterword and
appendices are not in this Change.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The rewrite stays inside the requirements of `chinese-prose`, `book-argument`, `manuscript-structure`
and `reader-exercises`; `.openspec.yaml` sets `skip_specs: true`.

## Impact

Eight chapter files of `book/`, `publication/acceptance/reviews.toml` and `CHANGELOG.md`. The edition's page
count is measured against the baseline of 212 pages and the ceiling of 256. No release, tag or publication of
`main` is authorized by this Change.
