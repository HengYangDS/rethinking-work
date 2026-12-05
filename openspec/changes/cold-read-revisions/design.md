## Context

The cold read of 2026-12-04 split the frozen candidate `cf2d021` into seven parts by PDF page (P1 pp. 1–30 to P7
pp. 181–200). Each reader followed `build/evidence/freeze-candidate-20261204/cold-read/brief.md` and the book's prose
Skill (`.agents/skills/book-chinese-prose/`). Their reports, with line numbers on `cf2d021`, are in
`build/evidence/freeze-candidate-20261204/cold-read/readers/`. The lane starts from `f6cfe7a`, whose book differs from
`cf2d021` only in the two licence lines.

## Goals / Non-Goals

**Goals**

- Every point is settled: fixed as proposed, fixed another way, or declined with its reason.
- A name used across chapters is settled for the whole book in one decision.

**Non-Goals**

- No new fact, example or number; where a reader's wording needs a fact the record does not hold, the point is
  declined or fixed without it.
- No move of a passage across chapters.

## Decisions

The editor settled every point on 2026-12-05. Points are named by part and number, as in the readers' reports. Of
the 163, 143 are taken, as proposed or in other words, and 20 are declined; each declined point is listed below with
its reason. One change is the author's, not a reader's point: 时点 replaces 截止时点 (Decision 1).

### 1. One name for one thing across the book

- **MCP 工具** replaces 结构化工具 wherever the book named a capability reached through MCP (P3#1, and the term notes
  of P3 and P7): the four ways of reaching a capability in the tools chapter, its table, the heading and table of
  the section on what such a tool is made of, the agent chapter, and the MCP and context-mode rows of the tool map.
  The common name already appeared in three other chapters, so the book had one thing under two names.
- **删减**, not 压缩, names what RTK does to command output (P3#2; P3#4 also names RTK instead of 它 in the same
  sentence); 压缩 keeps its one sense, the host replacing the conversation by a summary. The tools chapter already
  described RTK as removing output by rule.
- **No count is used as a name** (P2#19, P4#9, P5#16, P7#9). The three counts are spelled out as 该查、查了、通过
  where a sentence refers to them; the thinking exercise and its part blurb are named 看清分母, after what its answer
  teaches, because the spelled-out name wrapped the part's blurb and split the box below it.
- **大模型** is the one name for the model that drives an agent (P1#3); the place that called it 语言模型 follows.
- **步步过问** replaces 逐步过问 in both chapters (P4#6).
- **截止时间** stays in its four places (P2#3 declined). The book-terms Change of 2026-12-04 decided that these four
  are an ordinary time limit; the reader reads them as the cutoff. The re-readers of 2.2 are asked to judge whether
  any of the four is the cutoff.
- **时点**, not 截止时点, names the moment a dataset is restored to (the author's decision of 2026-12-05: 「截止时点是在
  领域内的专有名词，我们一般叫时点」). The book already used 时点 for this sense from the knowing chapter on, and
  the forty-seven places that said 截止时点, the glossary entry, the index and the reconcile figure now say 时点.
  `decided-terms.yml` lists 截止时点 beside 冻结时刻 and 截止时刻 as a form the book has replaced, so the check
  refuses it.

### 2. Chapter closings

The closings of seven chapters (context, memory, orchestrate, evaluate, diagnose, agent, walkthrough) no longer open
with a frame that announces what will change or how many points follow (P2#5, P3#3, P4#21, P5#3, and the term notes
that point at the same frame). `composition.md` asks that a closing state its points without such a frame; each
closing now starts from its first point.

### 3. Points taken in other words or in part

- P3#14: the first sentence now says the two runs used an earlier version of the brief, worded differently at the
  end of its second step; the second sentence the reader named reads correctly once the first is settled.
- P7#16: the Phoenix cell of the tool map now opens with what the tool does; the OpenSpec cell keeps its wording,
  because the tool map has no line to spare on that page.
- P7#3: the Paperclip cell takes the chapter's own words, 越出权限的事交给管理这个组织的人, and drops its gloss of
  “心跳”, which the chapter gives, so that the cell keeps three lines.
- P6#2: the point is declined (see the table). The leading chapter keeps 底线 as a general word.
- Passages lengthened by a taken point were folded back by shorter wording elsewhere in the same paragraph or cell,
  never by dropping a point, so that the edition keeps 200 pages.

### 4. Declined points

| Point | Reason                                                                                                                                                                                                                         |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| P1#22 | The chapter order in that sentence follows the argument; the reader rated the trouble 不太可能.                                                                                                                                |
| P2#3  | Decision 1: the book-terms Change settled these four places.                                                                                                                                                                   |
| P2#10 | The sixth property is quoted word for word in appendix D; the editor reads it correctly in place.                                                                                                                              |
| P2#20 | The heading carries the section's claim.                                                                                                                                                                                       |
| P2#24 | Rated 不太可能 by the reader.                                                                                                                                                                                                  |
| P3#19 | The book-terms Change kept 工作副本 as an ordinary word; the index names the Git term beside it.                                                                                                                               |
| P3#21 | A note rated 可能. Both its wording and a shorter one opened lines on p. 69; the same paragraph says that Codex needs `--codex`.                                                                                               |
| P4#12 | The reader's wording needs the default of `--catch-up`, which the record does not hold.                                                                                                                                        |
| P4#23 | Rated 不太可能 by the reader.                                                                                                                                                                                                  |
| P5#9  | The reader's wording needs a consequence that only the run record could give; the reader declined to draft it.                                                                                                                 |
| P5#18 | Rated 不太可能 by the reader.                                                                                                                                                                                                  |
| P6#2  | The reader's reading of 底线 as the invariants chapter's two lines is available, and the author declined to make it explicit on 2026-12-05: the word stays general, and the chapter's own 越过底线 / 底线之上 carry the sense. |
| P6#5  | The fix needs the form of the department's rules, which the book's sources do not show.                                                                                                                                        |
| P6#9  | Whether one of the three answers is enough is the author's own judgement, not the editor's.                                                                                                                                    |
| P6#10 | Listing the four kinds again would add lines in a chapter with none to spare.                                                                                                                                                  |
| P6#14 | The reader notes that the ground is already stated two source lines earlier; restating it would add a line in a chapter with none to spare.                                                                                    |
| P6#20 | The wording is probably the department's own; the editor keeps it.                                                                                                                                                             |
| P6#24 | The reader's bridge would add a metaphor the book does not have.                                                                                                                                                               |
| P7#17 | The longer gloss of 作保 cost a line the appendix does not have; the entry keeps its wording.                                                                                                                                  |
| P7#22 | The reader's wording rests on an inference about who signs in; it needs the author.                                                                                                                                            |

## Risks / Trade-offs

- A point taken in other words may still read wrong to a reader; 2.2 has every changed passage read by readers who
  did not write it, and their points are settled before the commit.
- Folding back for the page ceiling shortened some taken points (the Codex sandbox sentence, the bounds chapter, the
  tool map cells). The re-readers see the folded text, not the first draft.
- The four 截止时间 (Decision 1) are the one place where the editor chose between readings; they are put to the
  re-readers.
- 时点 replaces 截止时点 in forty-seven places, and the word also carries its ordinary sense in several of them; the
  re-readers see the whole book at this head and can say where the replacement reads wrong.
