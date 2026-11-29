## Context

See the [proposal](proposal.md). The counted places, their judges, reasons and proposed fixes are in the sampler's
`run-01dc80a/errors.tsv`, `errors-detail.md` and `RESULT.md`; its search of pp. 9–59 for the counted kinds, and the
places a stricter reading would add, are in the same `RESULT.md`. The search was then extended to the whole book for
each kind, and the corrections were read by a free cold reader (a Claude subagent) against the counted reasons and the
acceptance document's readings, in three rounds; its points and how each was taken are in the local evidence
`sample-01dc80a-corrections/coldread/`.

## Goals / Non-Goals

Goals: every counted place corrected, with every place of the same kinds in the book, in the book's voice and in the
fewest words, keeping each passage's facts and each page's lines.

Non-Goals:

- Places of other kinds that no reading counted.
- The next sample or read-through, which is the owner's decision.

## Decisions

1. **撤回 takes an action or what was sent.** The list of things that cannot wait reads 删除数据、发出内容 (actions),
   not 删除的数据 (a thing that is restored or lost, not withdrawn). The same kind: 费用同样无法撤回 becomes 它同样无法撤回,
   whose antecedent is the action 产生费用; 无法撤回的损失 in the boundaries chapter becomes the standard 无法挽回的损失.
   The book's other uses of 撤回 take an action, a step or a matter done (事、操作、动作、那一步), or what was sent
   (凭据的值一经送出就无法撤回, the same use as 撤回发出的内容), and stay.
2. **The criteria correspond to the conditions.** The section says each criterion 出自 a condition, and then that
   转述有损 is itself the supplementary fact behind 显性, so the derivation runs both ways. The four places now say
   对应: a pairing without direction, which the paragraph of each criterion then explains. The sentence on a team rule,
   which asks which condition the rule 出自, is a derivation in the right direction and stays.
3. **The case's coverage figures take the formula's form.** In the question chapter's case the formula writes 50%,
   10% and 80%; the prose beside it wrote 一半、一成、五成、八成 for the same quantities. They are written as
   percentages throughout the case (GB/T 15835—2011 4.3), with 覆盖率 named where 五成 stood alone. The same kind
   elsewhere: the evaluate chapter's 正确率都在一半上下 stands beside 0.5 in its formula and becomes 50%. The book's
   other fraction words have no other form of the same quantity beside them (下降了一半以上, a relative drop the chapter
   gives as 24 percentage points; 九成以上、不足九成; 只读了一半; 缩短了一半) and stay. The point at 79 now asks
   whether 甲类's coverage is too low, as the paragraph before does, rather than naming the figure again.
4. **A count beside the same count in a formula takes the formula's form.** The cold read found the evaluate
   chapter's 二十道题、四十次作答 beside ÷ 20 and 五次 beside the exponent 5, and the same search the run chapter's 二十步
   beside the exponent 20; they are written in Arabic, with the section's 十到二十道 that the 20 questions instantiate.
   The next section restates that range beside 各运行六次 in words; it now says 起步所需的数量, so that neither form
   splits a quantity. The section's 三个数、三次不一 match the opening case's words and no Arabic form, and stay; 共六次
   beside the quoted output's 6 test cases stays, the output being a display in its own form.
5. **One subject for both predicates.** 报告的解释是……，并称…… makes the explanation claim; the report now attributes
   the difference and claims, and the next sentence's 这个解释 refers to that attribution. The second 差异 goes: 原因
   refers to the difference just named.
6. **The rule holds for most records.** 规则中有一种情形只对大部分记录成立 made the case hold; the judge's own reading,
   规则在一种情形下只对大部分记录成立, is taken: it keeps the length, and so the page.
7. **人手有限.** 受人手所限 blends 受人手限制 and 为人手所限; no other 受……所限 is in the book.
8. **The third check takes the form of the first two.** Under 压缩之后，查三项 the first two items ask 是否 and end in
   。; the third asked a choice question with 还是 and ended in 。, which one judge read as needing ？. It now asks 是否
   too: 是否依据压缩之后重新查看的结果，而不只凭摘要. The book's other choice questions with 还是 that end in 。 are
   governed by a verb that introduces what is to be found (查、看、分清、核对) or are embedded in a sentence, the
   acceptance document's reading. The two the sampler listed under its stricter reading, introduced by 写清, are lists
   of alternatives; they are now joined by 或者, which asks nothing.

## Risks / Trade-offs

- **The kinds are searched, not proved absent.** The whole-book search and the cold read cover the counted kinds as
  each reason states them; a judge may read a kind more widely. The paid re-read covers the changed passages only.
- **Each page keeps its lines.** The wordings were chosen so that no paragraph gains or loses a line; the bounds
  chapter's longer first draft moved a table across a page and was replaced by the judge's own shorter reading.
