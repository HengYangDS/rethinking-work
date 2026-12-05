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
- **截止时间** keeps three of its four places (P2#3 declined). question.typ:88 and practice-thinking.typ:19 mean 知道到
  哪一刻 but come before the term is defined, so the ordinary word is right; context.typ:18 means a deadline. The
  fourth, context.typ:22, was read by the re-reader as the as-of moment and now says 时点 (Decision 5).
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
- P6#2: the pointer stays. The re-reader found it connected and read without strain, so this is not a fault of the
  reading. The author asked on 2026-12-05 whether the passage states it too absolutely (「话是否要讲那么死，不留
  余地？」); the editor first read that as a wish to remove the pointer and did, then put the invariants chapter's
  own sentence (「不论风险高低都要守住的只有两条」) to him, which his 「保持」 settles. He also answered 保留 to the
  same concern as the reviewer put it (「《带领》章新加的「底线（第三章）」指向保留吗？」, relayed by the reviewer,
  15:20), so the pointer is restored to its wording at `96dd23c` and the invariants chapter is unchanged.
- Passages lengthened by a taken point were folded back by shorter wording elsewhere in the same paragraph or cell,
  never by dropping a point, so that the edition keeps 200 pages.

### 4. Declined points

| Point | Reason                                                                                                                                      |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| P1#22 | The chapter order in that sentence follows the argument; the reader rated the trouble 不太可能.                                             |
| P2#3  | Decision 1: the book-terms Change settled these four places.                                                                                |
| P2#10 | The sixth property is quoted word for word in appendix D; the editor reads it correctly in place.                                           |
| P2#20 | The heading carries the section's claim.                                                                                                    |
| P2#24 | Rated 不太可能 by the reader.                                                                                                               |
| P3#19 | The book-terms Change kept 工作副本 as an ordinary word; the index names the Git term beside it.                                            |
| P3#21 | A note rated 可能. Both its wording and a shorter one opened lines on p. 69; the same paragraph says that Codex needs `--codex`.            |
| P4#12 | The reader's wording needs the default of `--catch-up`, which the record does not hold.                                                     |
| P4#23 | Rated 不太可能 by the reader.                                                                                                               |
| P5#9  | The reader's wording needs a consequence that only the run record could give; the reader declined to draft it.                              |
| P5#18 | Rated 不太可能 by the reader.                                                                                                               |
| P6#2  | Decision 3: the pointer is withdrawn, and the chapter's own 越过底线 / 底线之上 carry the sense.                                            |
| P6#5  | The fix needs the form of the department's rules, which the book's sources do not show.                                                     |
| P6#9  | Whether one of the three answers is enough is the author's own judgement, not the editor's.                                                 |
| P6#10 | Listing the four kinds again would add lines in a chapter with none to spare.                                                               |
| P6#14 | The reader notes that the ground is already stated two source lines earlier; restating it would add a line in a chapter with none to spare. |
| P6#20 | The wording is probably the department's own; the editor keeps it.                                                                          |
| P6#24 | The reader's bridge would add a metaphor the book does not have.                                                                            |
| P7#17 | The longer gloss of 作保 cost a line the appendix does not have; the entry keeps its wording.                                               |
| P7#22 | The reader's wording rests on an inference about who signs in; it needs the author.                                                         |

### 5. The re-read of this revision

Seven readers who had not seen these passages read the 120 changed pages of the revision at head `96dd23c` and
reported 22 points; the reviewer checked 12 of the factual claims against the frozen sources and found them as
stated. All 22 are settled: twenty as proposed, two in other words, none declined.

| Point | Landed as                                                                                                                                                                                                                                            |
| ----- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| P1#1  | work.typ:25 reads 「却给不了回测所要的，即改版以前每一天当时的分类」; the 顿号 had let 「回测所要的」 stand as an object of its own.                                                                                                                 |
| P1#2  | invariants.typ:39 breaks after 「接着往下做」 and drops 凭: 「依据不外两种：…」.                                                                                                                                                                     |
| P2#1  | agent.typ:91, where MCP first appears, reads 「命令、MCP（模型上下文协议）工具、技能、钩子」; the cell gives up its 「它的手：」 prefix so that the gloss costs no line. The expansion at context.typ:79 follows it with 「一种接入工具的通行协议」. |
| P2#2  | first.typ:9 reads 「换成练习包“实战练习”的位置」: the pack directory is 实战练习 itself, as `PACK=@PACK_PATH@` in the pack shows.                                                                                                                    |
| P2#3  | practice-thinking.typ:60 reads 「公司或个人」.                                                                                                                                                                                                       |
| P2#4  | context.typ:79 reads 「目录越大，索引越大，服务保留的也越多」. The reader's 「占用的内存」 would assert what the service holds in memory, which the source does not say; naming the retainer settles what was dangling.                              |
| P2#5  | choice.typ:16 gives the condition once: 「要看的是剔除它以后还剩多少：覆盖的证券大幅减少…」.                                                                                                                                                         |
| P3#1  | tools.typ:110 opens 「把凭据文件发往外部地址这样的意图，写在脚本里」, so that the intent is not read as an event.                                                                                                                                    |
| P3#2  | tools.typ:11 reads 「表中的名称按现在的叫法」; 通行 stood twice on one page.                                                                                                                                                                         |
| P4#1  | walkthrough.typ:88 reads 应当, as context.typ:20 does.                                                                                                                                                                                               |
| P4#2  | run.typ:149 reads 「该查、查了、通过各多少」, the book's other form.                                                                                                                                                                                 |
| P5#1  | evaluate.typ:17 reads 「约 32 个百分点」: two standard deviations of the 16 stated in the same sentence are 31.6, and 30 was the editor's own slip.                                                                                                  |
| P5#2  | writing.typ:35 reads 「作出的决定和负责的人」, the name the six items use.                                                                                                                                                                           |
| P5#3  | evaluate.typ:75 ends its first clause with a full stop, so the sentence has one colon.                                                                                                                                                               |
| P5#4  | orchestrate.typ:5 drops the comma that broke the parallel with the two clauses before it.                                                                                                                                                            |
| P5#5  | practice-doing.typ:54 reads 「同时给出该查多少」.                                                                                                                                                                                                    |
| P5#6  | review.typ:8 joins two clauses with a comma; the 顿号 had read as a list.                                                                                                                                                                            |
| P6#1  | closing.typ:25 ends the third item at 「只讲做成了的事。」 and gives the reason in its own sentence: 「没有达到预期的做法，同样可以用来说明道理…」.                                                                                                  |
| P7#1  | back-matter.typ:51 reads 「`/fork` 从当前会话分出一个新会话」, distinct again from `/new`.                                                                                                                                                           |
| P7#2  | back-matter.typ:64 names the program: 「由 `bw` 从中取出密钥」.                                                                                                                                                                                      |
| P7#3  | back-matter.typ:128 reads 「#chapref(<question>)所陈述的六种性质」.                                                                                                                                                                                  |
| P7#4  | back-matter.typ:55 lets 核对 govern the list: 「亲手核对一小部分、前后的数是否一致、分项之和是否等于总数」. The verb costs no character, so appendix B keeps its two pages.                                                                          |

### 6. The round that read `9b6082c` (five readers)

Five readers read the revision at `9b6082c` before the later commits, and the reviewer mapped their points onto the
current head. Settled as follows.

| Point         | Disposition                                                                                                                                                                                                                                  |
| ------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| B, p.104      | Taken. The conclusion box, the deliverable to the researcher, accounted for S01, S02, S05 and S06 but not S04. It now says 「S04 当时没有值，快照里也没有这一行，委托没有规定这种情形」 after the S06 sentence. p.104's layout did not move. |
| D, E, p.21–36 | Taken: Decision 1, 可用时间. Two readers found the same clash without knowing of each other's report.                                                                                                                                        |
| C, p.131      | Taken. 「快照里的值，与时点实际已有的数据不一致」 now says 值, so that both sides of the comparison are named alike.                                                                                                                         |
| A, p.57       | Taken earlier, in the 22: context.typ:22 reads 时点, which now sits after the definition.                                                                                                                                                    |
| C, p.170      | No change. Reader C read the passage without the pointer and found it sound; the author answered 保留, and the pointer is his.                                                                                                               |
| A, p.20       | Declined. question.typ:88 keeps 截止时间. 时点 is defined at p.36 and p.20 stands sixteen pages before it; p.21 now defines 可用时间, so the reason A gave for the change — that p.21 explains the word on the next page — no longer holds.  |
| A, p.35       | Declined, for the same reason: practice-thinking.typ:19 is one page before the definition, and the book names a thing after it has used the ordinary word for it.                                                                            |
| A, p.59       | Declined. 「某一刻可用」 is the exercise's own convention, quoted; the table's other use of the cutoff wording is not a second name for it.                                                                                                  |
| E, p.128      | Declined. orchestrate.typ:171 sits inside a verbatim record of a task's latest summary; a quotation stays as spoken.                                                                                                                         |

### 7. The small round (F and G)

Two more readers took the sentences this Change changed: F the 22 receipts of Decision 5, G the four folds. Neither
found a fault of fact; F found nothing to change, G one sentence.

| Point             | Disposition                                                                                                                                                                                                                                                                                                                                                                                                        |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| G, p.60           | Taken. 「服务保留的也越多」 repeated the sentence above and stopped at quantity, so the 「所以」 rested on a cost the reader had to supply. It now says 「服务保留的索引也越大」, which names what is kept and stays inside what the source supports; the stronger claim about memory is not in the source.                                                                                                        |
| F, 22 receipts    | No change. Every receipt reads through.                                                                                                                                                                                                                                                                                                                                                                            |
| F, p.22 and p.32  | Declined. 时点 appears there in its everyday as-of sense before p.36 names it. That is the book's order — the ordinary word first, the name later — and it is the same order that kept 截止时间 at p.20 and p.35: a reader who has just met 可用时间 on p.21 could take 时点 for it, but the next clause, 回测所模拟的每一天, settles it. The suggested six characters would fall on a page with no line to spare. |
| G, p.185 and p.46 | Declined. 「前后的数字」 and 「命令行」 would each align a word with another page's spelling at the cost of a character on a page with none free; the reader who raised them rated both 非必需.                                                                                                                                                                                                                    |

F's report leaves one thing unproved and says so: whether `/fork` is Codex's command. The book prints it in the
commands table; the reading that produced that cell is in `f6cfe7a` and was not re-run here.

## Risks / Trade-offs

- A point taken in other words may still read wrong to a reader; 2.2 has every changed passage read by readers who
  did not write it, and their points are settled before the commit.
- Folding back for the page ceiling shortened some taken points (the Codex sandbox sentence, the bounds chapter, the
  tool map cells). The re-readers see the folded text, not the first draft.
- The four 截止时间 (Decision 1) are the one place where the editor chose between readings; they are put to the
  re-readers.
- 时点 replaces 截止时点 in forty-seven places, and the word also carries its ordinary sense in several of them; the
  re-readers see the whole book at this head and can say where the replacement reads wrong.
- Two folds in this round cost something: the agent chapter's table cell gave up 「它的手：」 to pay for the MCP
  gloss, and appendix B's checklist lets 核对 govern three items rather than repeating it. Both are visible to the
  next reader as they are, not as they were first written.
- The round that settles these points has not read the sentences it changed; the reviewer runs a small round on
  them before the archive.
