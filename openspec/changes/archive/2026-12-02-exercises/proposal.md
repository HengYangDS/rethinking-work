## Why

The expert committee that read edition 0.2.10 found that the practice pack trains the two ends of the book's method
and leaves the middle to the reader: no exercise builds a model from differences and tests it against new data, no
exercise applies the three questions to a situation the book does not discuss, and nothing is asked of a reader
who leads a team. It also found that the chapter on evaluation never measures a model: both of its demonstrations
run on stand-ins. This Change answers suggestions 8 and 10 and gives suggestion 12 its data with a delisted
security.

## What Changes

- A new case, `exercises/cases/two-source-differences/`: two invented vendors record the same closes by different
  conventions; the reader classifies every difference by its cause, predicts the differences of a following batch
  from that batch's events alone, and compares the prediction with what the batch shows.
- Two sets of questions without a single answer under `exercises/assessment/`, each with reference views to read
  after answering: seven situations for the three-question derivation, and three questions on a group of four for a
  reader who leads.
- A ruler that reaches a model, `exercises/templates/eval/model_ruler.py`, with two briefs and two known queries:
  the host gives each brief to a model, and each returned query is scored against the expected output of the
  snapshot case. A returned query reads the loaded tables and nothing else. A check that calls no model tells the
  two known queries apart.
- Chapter 21 presents that ruler with the figures of one measured run, keeps the promptfoo demonstration and
  shortens the Inspect one to a paragraph with its command and expected number. Appendix D records the runs,
  appendix A lists the new case and the two sets of questions, and the two exercise chapters point to them.
- The checks hold the new case to its expected files and its inputs to their formula, pair every set of questions
  with its views, and hold the ruler to its two known queries and to the rule on what a returned query can reach.
- The edition keeps the 193 pages of the draft of Change `leaders` that it stands on.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `reader-exercises`: four requirements are added, on a returned query's own working directory, on how a returned
  answer is read and scored, on input files that a script in the case writes, and on questions without a single
  answer.

## Impact

Files under `exercises/` (a new case of fourteen files, four files under `assessment/`, five under
`templates/eval/`, and the pack's `README.md`, `AGENTS.md` and `templates/eval/README.md`), `tests/test_exercises.py`,
`book/` (`parts/evaluate.typ`, `parts/practice-thinking.typ`, `parts/practice-collaborating.typ`,
`back-matter.typ`), `openspec/specs/reader-exercises/spec.md` at the archive, and `CHANGELOG.md`. No layout or
diagram file changes. The Change holds code, so one independent review of its whole change precedes its archive.
The edition's readers and the commands review read the changed passages and run the new commands before the first
commit. No release follows from this Change.
