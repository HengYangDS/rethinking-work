# Design

## Context

Baseline: dev head `24b16f8`, 200 pages. In the r2 measurement for group 1, both families judged 构4 未达.
Both wrote their grounds in an exchange (spec §5.5), so the counted instances below are the verdicts in force.

| Family | Repeated expansions counted                                                                                                              | Premise stated after its conclusion counted                                 | Ruled out                                                     |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------- | ------------------------------------------------------------- |
| Claude | 3: page 2 with page 11 (one point, an example and a derivation in each); page 16 with page 73 (a cost); page 22 with page 94 (retelling) | 1: the conclusion at page 2, the two bases at page 14, in another paragraph | page 53 (an application of pages 44–45), page 99 (a citation) |
| GPT    | 3: page 2 with page 11; page 44 with page 53; pages 12–13 with page 99                                                                   | 1: the same page 2 / page 14 pair                                           | —                                                             |

The common pair is pages 2 and 11; the common premise-after is the page 2 / page 14 pair. Both families count
three repetitions against a limit of two, so each family must lose at least one counted pair, and the pages each
family alone counted should lose theirs as well: a retest re-reads the whole book, and a pair left in place can
replace the one repaired.

Root cause: one point is argued in two places, each carrying its premise and its example, instead of being
expanded once and cited elsewhere. The previous Change for this group (`argument-skeleton-repair`, archived)
treated the places an earlier reading had named, but not this class.

## Goals / Non-Goals

### Goals

- 构4 turns 达到 in both families: 0 or 1 repeated expansions (limit 2), 0 premise-after.
- Every item carried by the edited pages stays 达到: 意1, 意3, 意4, 意6, 构1, 构2, 构5, 读6, 文1, 准3.
- The edition stays at 200 pages, and no chapter gains a page.

### Non-goals

- No criterion is changed or reinterpreted.
- No other group's repairs; no change to a page that carries no counted instance.
- No new fact, number or claim: every new sentence restates a sentence the book already holds.

## Decisions

### D1 The class rule

Each point is expanded in one place only. Every other place that needs it cites that place, and keeps the one
thing only it adds: a condition not stated at the expansion (page 73's cap not yet set), a use the expansion does
not make (page 22's reason a colleague's words count as a clue), a rule in the form the reader needs there
(page 53), or the endpoint of the chapter's own chain (page 99).

### D2 The preface: keep the conclusion, move its bases before it

The sentence 「工作可以交给智能体，责任和弄明白却交不出去」 stays at page 2. 意3 reads its 点明处 at that page,
and 构5's first item rests on this sentence in one family's reading; deleting it would trade a met item for a
missed one. The two bases page 14 itself names for the responsibility half — 「后果落不到它身上」 and 「谁决定，谁
负责」 — are written in the same paragraph, before the sentence. The criterion's third condition for a
premise-after (the two are not in the same paragraph) then fails, and the premise no longer stands after its
conclusion.

This choice, and the cost of the alternative (dropping the sentence breaks 构5's first item in one family), was
put to an unseen reader before the edit; the reader chose this form and its reasons are in
`build/evidence/criteria-90-20261211/briefs-r3/reader-1-answer.md` (worktree copy; the measuring session keeps the
canonical copy). Its wording corrections are applied:

- 「也没有谁替它承担」 is not written: page 14 makes no such assertion.
- 「按本书的约定」 precedes 「一件事由谁决定，就由谁负责」, matching page 14's 「本书采用的约定是」 and its
  condition that the conclusion be reconsidered if either basis changes.
- Page 73 cites 第三章's 「三条判据」 section, not 表 3: the table has no cost row, and the exception is written in
  the section's prose.
- Page 53 cites 第九章 with 「有一例」, not 「第五条」, which reads like a statute number.
- Page 22 keeps 「丢失了什么、改变了什么」; page 99 uses 「一条」 throughout and keeps 「三点」 as page 12 has it.

### D3 Page 2, first paragraph

The sentence 「做出来可以很快，弄明白依旧费时，而且做出来不再迫使人去弄明白」 stays word for word; 意3's 判据
names it together with the next paragraph as the 点明处. What leaves is the account of the past era, its
scripted-report exception, and the closing pointer 「如今的许多新问题……列出了其中最明显的四个」, which page 11
writes again as 「最明显的有四个」 before chapter 3 lists them.

### D4 The four citations

| Page | Keeps                                                                | Cites                                                                              |
| ---- | -------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| 73   | the middle-circle placement and 「还没有上限的，先请决策负责人定下」 | 第三章 「三条判据」 for why the consent can be given once; 第十八章 for the detail |
| 22   | why a colleague's words count as a clue                              | 第十五章 for how meaning is lost in retelling                                      |
| 53   | the rule itself (treat what has no record as not done)               | 第九章 for the example already expanded at page 44                                 |
| 99   | the two places the chain can stop: a person, a check                 | 第三章 「着落」 for the three points the check must meet                           |

### D5 The first unseen reading and its revisions

A reader who did not write the change read the twelve pages before any further edit (packet and answer under
`build/evidence/argument-skeleton-repair-2/` and `build/evidence/criteria-90-20261211/briefs-r3/`). Its verdict:
all six edits acceptable; repeated expansions 0 (1 under the strictest reading), premise-after 0; 意3 and 构5
intact; 文1 unreadable 0, two sentences needing a second look over twelve pages. It named one borderline: the
premise-after test could be read as met for the conclusion's 弄明白 half, whose basis page 14 states without
labelling it as one of "两个依据". Four revisions followed, all restating the book's own sentences:

- Page 2: 「弄明白只能由人自己完成。」 joins the two bases before the conclusion, so neither half can be a
  premise-after under any reading.
- Page 73: 「还没有上限的」 becomes 「还没有定下花费上限的」, giving the referent the moved words used to carry.
- Page 22: 「每一步单看都说得通，连起来就错了」 stays, joined by a semicolon, because chapter 15 demonstrates
  the compounding but does not state it; deleting it would lose a point the book makes nowhere else.
- Page 99: 「那一条」 becomes 「“着落”一条」, which the reader can find without looking back.

### D6 Page budget

Deletions at pages 2, 22, 53 and 99 remove about five lines; additions at pages 2 and 73 add about three. The
page count is expected to stay at 200 and no chapter is expected to gain a page; the build's ledger is compared
with `24b16f8`'s to confirm it.

## Risks / Trade-offs

- A strict reader may still count two places: the kept page 2 sentence against page 11, and the page 2 bases
  against the page 14 expansion. Both counted is 2, at the limit, and still 达到; 0–1 is expected.
- The conclusion's 弄明白 half had no basis in its paragraph before the first reading; the added sentence supplies
  one, at the cost of one more clause on the page.
- 甲案 keeps a conclusion 构5 rests on instead of deleting it; the cost is that page 2 states premises page 14
  expands, which a strict repetition count can read as 1.

## Prediction (written before the edit, spec §8.2–8.3)

| Item | Expected                   | What it rests on                                                                                                                                                                                                             |
| ---- | -------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 构4  | 未达 → 达到, both families | Repetitions 0–1 (limit 2); premise-after 0. Edited pages: 2, 22, 53, 73, 99.                                                                                                                                                 |
| 意3  | stays 达到                 | The 点明 sentence is kept word for word; it and the next paragraph still form one place with all three components.                                                                                                           |
| 构5  | stays 达到                 | All three items remain at page 2: what is kept and redesigned, and the question the book answers. The sentence 构5 rests on stays; its bases move before it.                                                                 |
| 构1  | stays 达到                 | 「全书沿一条主线展开」 is untouched.                                                                                                                                                                                         |
| 构2  | stays 达到                 | No part boundary is edited.                                                                                                                                                                                                  |
| 意1  | stays 达到                 | No part title page is edited.                                                                                                                                                                                                |
| 意4  | stays 达到                 | The layer content of chapters 9, 13, 15 and 16 is kept; page 73 keeps the boundary rule.                                                                                                                                     |
| 意6  | stays 达到                 | Pages 73 and 99 keep why a change is needed, what it looks like, and how one knows it worked.                                                                                                                                |
| 读6  | stays 达到                 | The four reading paths after the contents page are untouched.                                                                                                                                                                |
| 文1  | stays 达到                 | No new unreadable sentence in the sample. Page 2 may leave one sentence needing a second look: the conclusion has two halves and the two bases written before it carry the responsibility half. That is within 0.3 per page. |
| 准3  | stays 达到 (unstable item) | No new absolute claim. 准3 is one of the five unstable items; a mismatch on it is first checked as instrument error (spec §8.3).                                                                                             |

The pages edited here also carry 意1, 意4, 意6, 构1, 构2, 构5 and 读6, so the retest re-reads those items too and
runs all scripts and gates; it does not re-measure the whole specification.

## Verification

- Build in a scratch output with no compiler warning; compare the page ledger with `24b16f8`'s: 200 pages, no
  chapter with more pages.
- Commands review (`publication/acceptance/reviews.toml`), and the reading of every changed passage by readers who
  did not write it; `tests/test_acceptance.py` passes.
- Readiness gates pass one at a time on the reviewed head; the full proof and `tests/test_layout.py` run once on
  the archive head, as the landing procedure orders.
- The measuring session dispatches the r3 retest of 构4 and the touched items after this Change lands on dev.
