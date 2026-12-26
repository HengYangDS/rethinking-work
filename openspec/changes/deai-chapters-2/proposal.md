# Rewrite the rest of parts three and four for a human voice

## Why

The owner read 1.0.6 and found that the whole book still reads as AI-written (2026-12-25 05:59). The expert
committee traced it to predictable syntax and composition and recommended rewriting chapter by chapter in
batches by part (`build/evidence/deai-20261225/report.md`, 3.5). The rule source landed in Change `deai-prose`
(`f1446dfb`), the pilot chapters 3, 11 and 30 in `pilot-chapters` (`54e8ccb7`), and the high-density chapters
10, 12, 13, 20 and 27 in `deai-chapters-1` (`5cbe5f5`), released in 1.0.7 (`e3786ec`). On 2026-12-26 at 17:52
the owner agreed to the next batch: the rest of part three (chapters 9 and 14) and part four (chapters 15, 16,
17, 18, 19 and 21).

## What Changes

- `book/parts/agent.typ` (chapter 9, 「智能体是什么」): the lead, the three layers, the six properties, the layers
  of a system, what the model can and cannot do, the host, the tools, and the closing are rewritten; every
  quoted line, figure and table stays.
- `book/parts/memory.typ` (chapter 14, 「记忆：它记得什么」): the lead, what survives between sessions, the
  instruction files, the memory index and its limits, records written to be read again, and the hands-on
  section and closing are rewritten; every command and output stays.
- `book/parts/delegate.typ` (chapter 15, 「把事交出去」): the lead, what to hand over and what not, the
  delegation written down, and the closing are rewritten; every quoted delegation and rule stays.
- `book/parts/verify.typ` (chapter 16, 「把结果收回来」): the lead, checking the claim and its weak point, the
  cheaper ways to verify, handing verification over, and the closing are rewritten; every command and
  printed output stays.
- `book/parts/walkthrough.typ` (chapter 17, 「从头到尾做一遍」): the lead, the two delegations, their
  differences, the same delegation with a light model, doing it again by hand, and the closing are
  rewritten; every command, prompt and printed output stays.
- `book/parts/run.typ` (chapter 18, 「把长任务做完」): the lead, what makes a task long, progress notes,
  checkpoints, handing over a long task, stopping it, what is checked while nobody watches, the hands-on
  section and the closing are rewritten; every command and printed output stays.
- `book/parts/diagnose.typ` (chapter 19, 「出了错」): the lead, the report and the original error, layers of
  failure, fixing one place breaking another, recording the cause, and the hands-on section and closing are
  rewritten; every command and output stays.
- `book/parts/evaluate.typ` (chapter 21, 「评测：变好了没有」): the lead, the smallest ruler, the dataset and
  its cases, the runs and their conditions, reading the numbers, and the hands-on section and closing are
  rewritten; every command, table and printed output stays.
- `publication/acceptance/reviews.toml`: the commands review and the reading of the changed passages by
  readers who did not write them.
- `CHANGELOG.md`: one Unreleased entry.

Numbers, commands and their parameters, quoted words, limits, who answers for what, and chapter and table
references stay as they are. No chapter is merged or renamed, no term is renamed, no name or quotation is
invented. The practice chapters (`练二`, `练三`), the level-four and level-five chapters, and the closing,
afterword and appendices are not in this Change.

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
