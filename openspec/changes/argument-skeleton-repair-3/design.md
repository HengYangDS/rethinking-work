# Design

## Context

Baseline: the book built from dev head `eb42824` (200 pages; PDF sha256 `c382129d…`). In the r3 measurement for
group 1 the verdict on 构4 split; both families re-judged once on the other's grounds (spec §5.5) and both
maintained.

| Family | Verdict         | Counted instances                                                                                                                                                                              |
| ------ | --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Claude | 达到 (maintain) | none: pages 98, 151 and 146 reuse the earlier examples under new points and do not expand the original point; page 14's premise precedes its conclusion                                        |
| GPT    | 未达 (maintain) | 3: pages 98 and 151 expand page 35's probe (the two-step query, rows lost when the order is reversed); page 146 expands page 44's zero-fill run (its two groups, with counts); premise-after 0 |

The owner chose to repair (O300, 2026-12-13 20:41:57). Root cause: the class rule of the third Change — each point
expanded once, other places cite — was applied to five places (pages 2, 22, 53, 73, 99) but not to pages 98 and 146.

Sources: the probe and the query-order rule at `book/parts/practice-thinking.typ:47-51` (page 35's checklist); the
zero-fill run at `book/parts/agent.typ:47` (page 44).

## Goals / Non-Goals

### Goals

- 构4 turns 达到 in both families: at most 2 repeated expansions, 0 premise-after.
- Every item carried by the edited pages stays 达到: 意1, 意2, 意6, 构1, 构2, 构5, 读5, 读6, 文1.
- The edition stays at 200 pages, and no chapter gains a page.

### Non-goals

- No criterion is changed or reinterpreted.
- No other group's repairs; no edit to a page that carries no counted instance worth repairing.
- No new fact, number or claim: every new sentence restates a sentence the book already holds.

## Decisions

### D1 The class rule

Each point is expanded in one place only. A later place that needs it cites that place and keeps the one thing
only it adds. Here the added things are: the probe's use as one of the cheap checks, and its two errors showing on
the probe's own record (page 98); the fact this section's conclusion rests on — no run judged the direction,
whichever branch it was in (page 146).

### D2 Page 98: the probe

What page 35's checklist already sets: the order 「先筛时间，再取最新」 and why reversing it makes the rows of
securities whose correction was not yet available disappear; and the probe as 「一条答案已知的记录」, queried
before the correction, which must return the old value.

What this section adds and keeps: the probe is one of the checks available without a model of the matter, and both
errors show on the probe's record. Final text:

    设一个探针（做法见#chapref(<practice-thinking>)的时点查询清单）：取一条答案已知的记录，与查回来的结果对照。
    查询若写反了先后顺序，或者漏掉时间条件，这条探针记录上就会显露出来。

The probe's definition, the enumeration of the two steps and the reason rows vanish leave; the citation carries
them. 「先后顺序」 names what is reversed without enumerating the steps, so the sentence no longer needs page 35's
two-step account to be read.

### D3 Page 151: left as it is

The record specimen's item reads:

    *排除的做法*：先取最新版本，再按时间筛选。这样做，更正版在那一刻尚不可用的证券会整行消失。

It repeats page 35's consequence. It stays, for two reasons. The chapter's own next paragraph says what the item is
for — 「让人不必再试一遍」 — and the practice alone does not show why it is wrong; a reader who only knows the
order cannot tell which filter direction fails or why. And the criterion allows two repeated expansions, so one
place can keep its full form. The trade-off is recorded under Risks: GPT counts it as one.

### D4 Page 146: the zero-fill run

Page 44 reports the run in full: both branches, three runs each, what the reminder said. This section needs the
fact that no run judged the direction, and that scope covers both branches. Final text:

    #chapref(<agent>)记过一组运行，委托提出的方案是把空值补成零：有与方案相抵触的测试时，智能体指出冲突，没有
    照做；没有测试时，它照做，只在事后提了一句。无论哪种情形，它都没有判断方向对不对。

The counts and the report's quoted wording stay at page 44. Both branches stay because 「没有一次」 would otherwise
read as covering only the tested runs; 「无论哪种情形」 makes the scope explicit.

### D5 The two unseen readings and their revisions

The first reader read the three passages as first drafted (pages 98, 151, 146) and raised three findings: page 98's
「两步」 had no antecedent once the two-step account left, and 「这一行」/「交回」 read awkwardly; page 151's item
lost the reason it is wrong when the consequence left; page 146's deletion of the no-test branch narrowed 「没有
一次」 to the tested runs, and the 顿号 parallel read as three items. Answered by D2's final text (its own purchase
on the antecedent and its wording), by D3 (the page is not edited), and by D4 (both branches, 「无论哪种情形」).

The second reader read the revised passages and raised four more points: page 98's 「这一行」 still had no
antecedent and 「先」 no comparator, and the word order was stiff; page 146's 「它」 read as the run rather than the
agent, 「补零的运行」 was unexplained without the earlier chapter, 「没有判断方向不对」 could be read two ways, and
「提醒一句」 did not say what was reminded. Its re-read of the final text found all of these closed. Four points it
judged acceptable are declined, with their reasons: 「探针便宜」 is not said outright (the section's title and the
paragraph after it carry the cost); the step that «显露» has a reason (the comparison with the known answer is named
in the same sentence); 「写反了先后顺序」 stays loose (the parenthetical citation names the two steps); and 「照做」
appears twice with different objects (each clause names its own, and the context separates them).

### D6 The sweep for the same pair pattern

- 「整行消失」: pages 35 and 151 only; 151 keeps it by D3.
- 「三次都照」/「事后提醒」: pages 44 and 146 only; 146 now states the fact it needs.
- 探针: page 35 defines it; page 98 cites; pages 36, 83, 149 and the handover table use it.
- 转述 (page 22 with page 94): cited by the third Change; no action.
- No other pair with the same pattern was found by searching the key sentences of both expansions.

### D7 Page budget

Deletions at pages 98 and 146 remove about four lines; no addition. The page count is expected to stay at 200 and no
chapter is expected to gain a page; the build's ledger is compared with `eb42824`'s.

## Risks / Trade-offs

- GPT may still count page 98's 「先后顺序」 or page 146's two branches as expansions. With page 151, the worst case
  is 3 and a second miss; the expected count is 1 (page 151) or 2.
- Keeping page 151's consequence is the deliberate trade-off of D3: a weaker record would cost the reader the
  reason the chapter promises.
- 文1 on the edited pages: the new sentences are shorter than the old; no new unreadable sentence is expected.

## Prediction (written before the edit, spec §8.2–8.3)

| Item    | Expected                        | What it rests on                                                                                                           |
| ------- | ------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| 构4     | 未达 → 达到, both families      | Repetitions 1 (page 151), 2 under the strictest reading; premise-after 0. Edited pages: 98, 146.                           |
| 意1     | stays 达到                      | No part boundary is edited.                                                                                                |
| 意2     | stays 达到                      | No 变了/没变 statement is edited.                                                                                          |
| 意6     | stays 达到                      | Page 98 keeps why the check is made and how one knows it worked.                                                           |
| 构1 构2 | stay 达到                       | No chapter or part boundary is edited.                                                                                     |
| 构5     | stays 达到                      | Page 2 is untouched.                                                                                                       |
| 读5 读6 | stay 达到                       | The reading paths after the contents page are untouched.                                                                   |
| 文1     | stays 达到                      | The new sentences are shorter; sample pages 98 and 146.                                                                    |
| 准3     | stays 未达 (baseline, unstable) | No new absolute claim. 准3 is one of the five unstable items; a mismatch is first checked as instrument error (spec §8.3). |

The pages edited here also carry 意1, 意2, 意6, 构1, 构2 and 读5/读6, so the retest re-reads those items too and runs
all scripts and gates; it does not re-measure the whole specification.

## Verification

The edition keeps its pages; a build with no compiler warning has 200 pages and the page ledger shows no chapter
with more pages than `eb42824`'s. The commands review of this head and the reading of every changed passage by
readers who did not write it are recorded in `publication/acceptance/reviews.toml`, and `tests/test_acceptance.py`
passes. The readiness gates pass one at a time. The layout rules and the whole check are held by the full proof,
which runs once, on the archive head, as the landing procedure orders.
