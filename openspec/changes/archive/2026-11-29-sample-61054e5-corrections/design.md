## Context

See the [proposal](proposal.md). The counted places, their judges, reasons and proposed fixes are in the sampler's
`run-61054e5/errors.tsv`, `errors-detail.md` and `RESULT.md`, with its search of the book for each counted kind. The
corrections were read by a free cold reader (a Claude subagent) against the counted reasons and the acceptance
document's readings; its points and how each was taken are in the local evidence `sample-61054e5-corrections/coldread/`.

## Goals / Non-Goals

Goals: every counted place corrected, with every place of the same kinds in the book, in the book's voice and in the
fewest words, keeping each passage's facts and every chapter on its pages.

Non-Goals:

- Places of other kinds that no reading counted.
- The next sample, which needs the owner's cap.

## Decisions

1. **What is revised is the standard.** 「其他分类数据也一样」 took data for the standard that is revised. It now
   compares standard with standard: 「行业分类标准还会改版，其他分类数据所依据的标准也一样」; the first standard is named,
   so the second clause is not read as already included in it, and 所依据的 is the attributive form the book uses
   elsewhere (`invariants.typ`, `knowing.typ`).
2. **功夫 does not take 完成.** The three places that say effort was 完成 along the way now say 事, the word the same
   paragraph of the change chapter already uses (「过去顺带完成的那些事」); 工作 is not used, since the work chapter has
   just defined it. In the work chapter the sentence's opening 「有一件事」 becomes 「有一点」, so 事 is not used in two
   senses in one sentence; in the run chapter the first clause reads 「动手本身以外的许多事」, so two adjacent clauses do
   not both say 不少事. The section title 「藏在动手里的功夫」, which the growth chapter cites, keeps 功夫: effort hidden
   in the making, not a thing completed.
3. **担得起 takes the responsibility.** The invariants chapter defines when a person answers for a result; its
   conclusion now says he 担得起对这个结果的责任. The choice chapter's decision is made by 一个担得起责任的人, and its
   pointer to the definition still holds. Every other 担得起 in the book has no object or a responsibility.
4. **Ingestion time has a condition.** The knowing chapter says itself that corrections modify values and that a
   vendor may not keep the values before a correction; so the claim that ingestion time tells what the system held
   now states its condition: each value kept with its ingestion time, corrections not overwriting it. The sentence no
   longer opens with 「按上文」, which a reader could take to say the earlier section had set that condition.
5. **The choice chapter's three places.** One thing, not one use, had no substitute (「只有一件事非它不可」, which
   avoids the defined term 工作). The costs are the fee; compute and storage, an item of their own; people's time,
   which connecting, daily upkeep and tracing problems spend; and the cost of a later exit, kept whole as the judge's
   proposed fix keeps it (「将来若要退出，也有代价」). So nothing is counted twice, and a later exit is neither said to
   occupy compute nor narrowed to people's time. The first way is a small trial
   (「先做小规模的试验，投石问路」), so a decision is no longer split into trials; 「分步投入」 is dropped, since the clause
   after the colon says the same.
6. **The two queries as they are.** Both join in full on the key, as the sentence before says, and return only the
   rows of the first three classes; `reconcile.sql` names the class, `entity-reconciliation.sql` shows the values.
   The sentence now says 「都这样连接，只输出前三类的行」 rather than that they classify every row. A key present on
   one side only with a null value would be filtered by `entity-reconciliation.sql`; the bundled data has no nulls,
   so the sentence holds for the bundled files.
7. **A pointer does not introduce a table.** The agent chapter's sentence before its table ends with a full stop
   instead of a colon, as the walkthrough chapter's pointer to appendix D before its table does.
8. **The two hosts.** 「两种做法」 could be the two hosts or Codex's two sandboxes. The boundaries chapter does not
   choose between hosts; it sets each host for each kind of work. The pointer now says so:
   「两个宿主按要做的事怎样设置」. With the two hosts as that sentence's subject, the next sentence names Codex instead
   of 它.

## Risks / Trade-offs

- **Layout.** The condition added in the knowing chapter took a second line on p. 22 and split the sample box at the
  page's foot, two lines on the next page; the layout ticket of `5e18479` refused it. The paragraph above gives the
  line back (「使用数据的人」 becomes the chapter's own 「使用者」, 「全部核对过」 becomes 「都核对过」). Every chapter keeps
  its pages and every last page its lines, but the choice chapter's, one line shorter; the edition stays at 196
  pages. `tests/test_layout.py` decides in a host ticket.
- **Counts the earlier sample did not make.** Six of the eleven counted places sit on text unchanged since `01dc80a`,
  where the third sample's judges read them and counted none. They are corrected all the same: the acceptance rule
  counts any judge's yes, and none of the corrections loses meaning.
- **Wording the cold readers offered and not taken.** 「担得起这个结果的责任」 for 「担得起对这个结果的责任」: 对……的责任
  is the collocation of 对结果负责, which the paragraph opens with. 上一章 three times in the change chapter's two
  paragraphs, and 「信任的目录默认是 `workspace-write` 沙箱」 in the first-task chapter: read by every judge so far and
  not counted, outside this Change's places.
- **The run chapter's paraphrase.** The re-read of `1ced6a4` counted nothing; one note (not counted) observed that
  `run.typ` says 「动手本身以外的许多事」 where the work and change chapters say 「不少事」. It stays: the run chapter
  restates the point (「讲过」), it does not quote it, and 许多 keeps the sentence's next clause, 「同样顺带做了不少事」,
  from repeating 不少事.
