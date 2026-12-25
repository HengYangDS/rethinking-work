# Rewrite the pilot chapters for a human voice

## Why

The owner read 1.0.6 and found that the whole book still reads as AI-written (2026-12-25 05:59). An expert
committee of six roles, two rounds, a chair and an independent verifier traced it to predictable syntax and
composition rather than to words, and recommended rewriting chapter by chapter, with chapters 3, 11 and 30 as
the pilot. The owner said 「按建议开工」 on 2026-12-25 at 10:00; the rule source landed in Change `deai-prose`
(`f1446dfb`). On 2026-12-25 at 15:47 the owner said 「继续改写第 3、11、30 章」 and 「我希望更全面地去 AI 味，
更符合我的风格」.

"More thoroughly" is the owner's word for going beyond the sentences the committee listed: every paragraph of
the three chapters is rewritten to the new rules, not only the passages the committee quoted. "More like my
style" is the register the book already aims at and the committee's calibration pages show: plain surface,
exact words, one assertion to a sentence, a person thinking behind the sentence, written Chinese rather than
officialese, no slogans and no ornament.

## What Changes

- `book/parts/invariants.typ` (chapter 3, 「什么没变」): the lead, the opening case, the four conditions, the
  practice that stands in for a condition, responsibility, understanding, bandwidth, the three criteria and the
  closing are rewritten; the road map, the repeated 「称为」 and the stamped paragraph endings go.
- `book/parts/context.typ` (chapter 11, 「上下文：它眼前有什么」): the opening scene, the request, the length
  limit and compaction, the cost, what to give it, the instruction files, retrieval, the call graph, the
  hands-on section and the closing are rewritten; the sentences that announce what a section will cover go, while
  short pointers to a section stay.
- `book/parts/leading.typ` (chapter 30, 「带领」): the opening case, the list of conclusions, density, culture,
  management as technique, structure, the conditions of letting go, fairness and the ending are rewritten; the
  forty-character last section that states its own title as a maxim is folded into the section before it.
- `publication/acceptance/reviews.toml`: the commands review and the reading of the changed passages by readers
  who did not write them.
- `CHANGELOG.md`: one Unreleased entry.

Numbers, commands and their parameters, quoted words, limits, who answers for what, and chapter and table
references stay as they are. No chapter is merged or renamed, no term is renamed, no name or quotation is
invented.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The rewrite stays inside the requirements of `chinese-prose`, `book-argument` and `manuscript-structure`;
`.openspec.yaml` sets `skip_specs: true`.

## Impact

Three chapter files of `book/`, `publication/acceptance/reviews.toml` and `CHANGELOG.md`. The edition's page
count is measured against the baseline of 211 pages and the ceiling of 256. No release, tag or publication of
`main` is authorized by this Change.
