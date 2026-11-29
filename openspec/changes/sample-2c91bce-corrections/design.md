## Context

See the [proposal](proposal.md). The counted places, their judges, reasons and proposed fixes are in the sampler's
`run-2c91bce/errors.tsv` and `RESULT.md`; Neon's reasons in full are in its `neon/NS*-neon.md`. The search of the
whole book for their kinds was six free cold reads by Claude subagents, one per group of files, each given the
counted places with the judges' reasons and told to calibrate on them rather than on its own threshold; their reports
are in the evidence under `sample-2c91bce/sweep/`. The corrections were then read again: free cold reads of each
correction round, two paid re-reads by the sampler (of `391163c` and `21832e1`), and the sampler's read-through of the
77 body pages the sample did not draw; what they counted was corrected here too (decisions 4 to 9).

## Goals / Non-Goals

Goals: every counted place corrected, with every place of the same kinds in the book, in the book's voice and in the
fewest words, keeping each passage's facts; and the places that the read-through and the re-reads of the corrections
counted, with their kinds.

Non-Goals:

- Places of other kinds that no reading in this Change counted.
- The next sample or read-through, which is the owner's decision.

## Decisions

Quotations give the wording at the head; where a later decision changed an earlier wording, the later decision
records the change.

1. **The eleven counted places.** 只读 no longer modifies 问题: the work is 答案唯一的只读问答, in the orchestrate chapter's two
   places and appendix D's account of the same trials. The evaluate chapter's standard deviation assumes the forty
   answers of the two methods independent, which both the formula and the 30-point bound need (the counted reading
   left the two groups' independence unstated); the product of probabilities there and in the run chapter assumes the
   runs or steps independent, not uncorrelated. The roles table's third column is 必须做到什么, which reads with every
   cell, and the two cells that did not read with it as phrases (对结果从头到尾负责, 把决定记在自己名下) say what the role
   does. 核实事实 is separate from 统一定义. The working environment is 这些内容的载体, as the same chapter calls skills,
   rules, instruction files and memory banks: a check carries a requirement and a permission a limit, which 存放之处
   did not cover. 规则见本章下文，其余在…… replaces the blended 除……外. Appendix C lists Magpie alone beside TeamAI, so
   等 goes. Each machine holds the clone and the copied files, so 都有副本, not 各有一份. 转化为 takes 工具 as well as
   标准; the expert's line reads 确定架构路线，定义方法论，定下难题的判断标准，对路线和标准负责，并有决定性的否决权, which
   also removes 定义……架构路线, the same kind.
2. **The kinds across the book: taken.** Sixty-two edits outside the counted places:
   - K1: 写在 for 放在 (检查、边界 are written, not placed); 从头摸索 for 重新发现 (解决过的 is not rediscovered); 的管理
     before 构建成 (节奏、风险 are not built into a system, their management is); 落到 for 落实到 (判断、证据); 用对工具，
     守住规范 and 使用工具、执行流程; 查询去算、测试核验 (agent chapter, twice); 来定 for 建立 (a responsible person is
     named, not built); 日常维护的投入 as an item of an account; 版本 变过, not 改动过; 由谁负责, not 删掉……负责人;
     通读一遍 for 会……读过.
   - K2: 学习和维护它的负担; the output of `git log --oneline -20`, not the command, is compact.
   - K3: three questions where three criteria follow (knowing); the states pass in order and 受阻 may come at any
     point (bounds); a run's log is not a part of an Inspect task; 问题 for 缺失 where two of three are not a lack; one
     原件 sent to every machine, not 只存一份 (shared, standing); 写成记录 for 写下理由 before a five-item record, and
     a five-item record of the decision in the card; the classification exercise offers the standing chapter's levels and allows two,
     as its third answer uses both; 亲手做 for 亲手计算; the five questions ask about 它的几个方面, as the growth
     chapter says; a task's content is 默认 a prompt, since `--no-agent` makes the script the content; 清理包含删除,
     since closing a terminal is not deletion; each parameter's 名称、类型、是否必填 and a default where one exists;
     appendix A lists 先读.txt among the folder's contents; the steps in `~/first-session` are named as steps; the
     five kinds of run are described in turn, not 各不相同 (the fifth shares the fourth's); 基本条件 where the
     paragraph later names the Codex runs and the reruns.
   - K4: 团队的工作安排; 初级独立运用方法，完成……任务; 那一问问偏了，直接的原因是 for the 之所以……原因是 blend; first.typ
     states the rule (做过的事先当作没有做，给出的结果先当作未经核实) and then the example; the conclusions table's item
     在动手前决定无法撤回的事 takes the form of its neighbours.
   - K7: 它让工具做什么 (practice-agent); the 已核验 cell states its basis; 怎样运作 for 要解决的问题 (orchestrate, whose
     third column holds the problem); 这一层涉及什么 (agent); 人离开以后，靠什么接替 and 为结果负责 (run); 完整运行过一遍
     (tools); 像样说明什么 (change); 先查什么 (diagnose); 照旧写十二份简报 and nouns in the stage table's 要留下什么
     column (improve); the review comment's 在哪里 names the subquery and the outer query (practice-collaborating);
     要用到的工具, as the sentence before the table says; the quick reference's 怎样做 column and its rows as things to
     do.
3. **The kinds across the book: answered, not changed.**
   - front-matter.typ:20, 22: the book's 做出来 takes 一件事, and 数据处理 is a piece of work; the one thing the book
     says is a thesis whose clauses are its consequences (因此, 也).
   - work.typ:25, 27: a table's boundary includes what it classifies by; other classification data are revised with
     their standards.
   - team.typ:5, 9: 提及 is exact. The two platforms share one data dependency; their documents, code and
     configuration never mention each other. 涉及, the proposed word, would contradict the dependency.
   - leading.typ:3 (建立……能力) and leading.typ:23 (不只为……还要): standard usage.
   - practice-agent.typ:60: a unit is part of a value's format (bps or %).
   - evaluate.typ:36: 记录 heads the whole list (请求、工具调用、失败和耗时记录).
   - standing.typ:21 and memory.typ:8: 理由 in the broad sense the section opens with (why, what was excluded, on what
     it rests); the four carriers are named by what each keeps, line by line.
   - orchestrate.typ:10: 交代 and 等待 are intransitive here; 结果 is the object of 核验并合并.
   - orchestrate.typ:47 (本书所用的工具 over 宿主里的子智能体) and appendix C's 工具 and 职能 columns: tool in the broad
     sense appendix C's opening sets, the ways of extending an agent that the tools chapter lists; the columns are
     labels, not phrases.
   - agent.typ:87 (它的手 with 钩子): 它 is the agent, and hooks are one of the four ways the tools chapter gives it a
     capability.
   - run.typ:85, 93: original records are facts as they stand now; the row's reader is the person the next row's
     通知 reaches. The run chapter's last page is full.
   - boundaries.typ:15, 23: the note's 边界 covers the delegation's limits and controls, as its title 划边界 does; a
     cell may carry a note on its mode.
   - tools.typ:101: the hook events are named by when they fire, as the host's own names are (`PreToolUse`,
     `PostToolUse`, `PostCompact`).
   - back-matter.typ:29: distributive; Hindsight, AIGW and Bitwarden use a model or an account.
   - back-matter.typ:91: 等 holds; three `Edit` forms admitted the write (the agent-practice evidence's `FINDINGS.md`,
     row E10w: `Edit(out/**)`, `Edit(/out/**)`, `Edit(./out/**)`).
4. **The free cold read of `7f62a2d`** (`sample-2c91bce/coldread/cold-reader-7f62a2d.md` in the evidence) found one
   error and one place of the same kind left, both taken: the layer table's header is 这一层涉及什么, which reads with
   the 编排 and 评测 cells as well; the Inspect sentence glosses its parts without 即. Its notes, all taken: under the
   stated independence a per-question comparison does not narrow the spread, so the sentence says what it removes
   (难易的影响); 每个决定 in the card; 定义方法论，定下难题的判断标准; 标出 for 排出 in the review comment; 那条消息
   for the doubled 那一问问; the three trials are 答案唯一的只读问答, the term the chapter's own card body uses
   (只读问答), so no task has an answer; 靠什么接替, which reads with the means and the person in the run table and
   agrees with the prose (由什么接替); 怎样运作 for the orchestration table, whose cells describe how each kind works;
   first.typ keeps 结果 as its paragraph names it; the standing chapter names what is written up (把理由连同其他几项写成
   一条记录); and the conclusion 在动手之前决定无法撤回的事 now reads alike in the root chapter, the closing chapter and
   appendix D.
5. **The free cold read of `e75f250`** (`coldread/cold-reader-e75f250.md`) found no error. Of its three notes, two
   are taken: the figure assumes independent answers, while per-question comparison helps where questions differ in
   difficulty, so the sentence says so (题目难易不一时，还可逐题对照); the conclusion on irreversible steps reads 在动手前
   决定无法撤回的事 in the root and closing chapters, as appendix D does (appendix D's 动手之前 left one character alone
   on its last line). Not taken: 它的手 opens the 工具 cell and the list that follows names what the layer covers, which
   the reader found reads with the header.
6. **The paid re-read of `391163c`** (the sampler's `reread-391163c/RESULT.md`) counted three places, all corrected:
   删掉 does not take the clause 由谁负责, so the writing chapter reads 不写条件、限度和由谁负责 (写 takes both); the card
   in the collaboration exercises asks for five items only in a decision left to a successor, as the choice chapter
   says (留给接手者的决定); and Git, a product's name, is written as the first-session chapter writes it, in all seven
   cells of appendix A's tool table. Its kinds: no other verb in the book governs a 由谁 clause it cannot take (the
   definition of 信 lists 由谁做、由谁负责 as topics of 不走样; roles.typ's 无法确定……由谁负责 takes a clause); every other
   mention of the five items concerns a record left to a successor or names the delegation's five items; lowercase
   git stays where it names the command (`git worktree`, as in the orchestration chapter's heading and appendix C),
   and the other tools are written in their own form (jq, npm, curl).
7. **The read-through of the 77 unsampled body pages at `391163c`** (the sampler's
   `readthrough-391163c/errors-detail.md`) counted 25 items at 19 places, all corrected with their kinds:
   - Figure captions end without a full stop (GB/T 15834—2011 A.1) in all six figures, not only figure 1; the
     centring test's note no longer says that a caption ends with a mark.
   - The six direct questions in the question chapter's column 听到时可以问 take a question mark. The book's other
     question-shaped cells name a matter to settle or a thing to check (要定的事项, 先查什么, 它改的是什么) and stay.
   - Figure 2's first filter names the research range (范围内，公布、入库都不晚于冻结时刻), so S99 leaves where the text
     says it does; the caption no longer counts six securities, and the description names the range.
   - Asking vouches for what explicitness is for, not for writing down: the invariants chapter says asking
     替显性要做到的“传到对方手里”作保, the phrase of the 别人 paragraph. This answers the point left in
     `both-halves-of-the-stance` (作保 for 显性), which a judge has now counted; the frame's word 作保 stays, and so
     does the section's reasoning built on it (decision 8).
   - The invariants chapter writes checks for the errors (针对可能出现的错误事先写好检查) and gives the query and the
     script parameter their own reasons (a query changes nothing; a parameter can be undone). The knowing chapter
     says the field does not always hold the disclosure time (some of its records were checked), writes the range as
     逐条比对过的三千多条, and heads its section 入库时间的限度: the recorded ingest time is true, and it does not show
     what could be had at the time. The choice chapter's 其影响 replaces 划定的影响 (what is 划定 is the range).
   - The first-session chapter sets the trust option in code type without quotation marks, as it sets the other
     options (prompt texts stay quoted, as across the book), and closes the colon's scope with a full stop.
   - token 数 is compared with 字数. The exercise pack's third section, and its cell in the table, point to where the
     command is: the pack's note names the reader note, and only the source repository gets a `just` command. MCP is
     glossed 模型上下文协议 at its first use (p. 59); the other letter words in prose (API, JSON, CSV, SQL, UTC, URL,
     PDF) are in common use in a data department, and RTK and AIGW are names. 做事的方法 is passed on 在带教中;
     every other 带教 takes a person or stands alone. 这几条是否都已具备 replaces 每个人是否具备这几条, since the first
     three are conditions of the task. The collaboration card says 停下受影响的那一部分，并向上报告, as the roles
     chapter does; no other place restates the five situations. The exercise calls the one line a 请求; the document
     it asks for is the 请示.
8. **The free cold read of `7ae414f`** (`coldread/cold-reader-7ae414f.md`) found one error, taken: the first wording
   said asking 代替了显性 and split the frame into practices that vouch for a condition 或者代替它, while the section's
   next paragraphs (作保却失效了, the three questions, the cost of replacing) speak of 作保 only. The wording now in
   decision 7 keeps one relation throughout. Of its nine notes, five are taken: 其影响 for 这些影响 (its antecedent
   is the defect); the exercise pack's command 在何处给出, in the sentence and in the cell, which now joins two
   clauses; token 数与字数并不相等; 把 semble 接入, since the gloss put 协议 nearest to 它; 不作改动 for 不改动什么.
   Four are answered: the text states the range in its own sentence (第 11 行的 S99 不在研究范围内，不计入), so the
   figure's first box may name it; the caption's 当时可用的版本 and the box 4 只有值 are unchanged and read in the
   figure's sequence; and short questions joined by commas under one question mark are the table's question form.
9. **The paid re-read of `21832e1`** (the sampler's `reread-21832e1/RESULT.md`) counted one place, corrected; the
   commands review of `21832e1` found nothing. Decision 6's card wording 留给接手者的决定 reads first as decisions left
   for the successor to make, the opposite of the card's meaning. The card now reads 已作的决定要留给接手的人，就按五项
   写成记录, with the choice chapter's 留给接手的人, and its three items take semicolons. Its kind: every other 留给 in
   the book names something handed over (理由, 检查, 判断 left to the reader) or something left for the other side to
   do on purpose (留给人的就是一件事, 留给对方的只有两件事); none has a noun the receiver could be read as making
   against the meaning. The card's item now takes two lines on p. 178, the chapter's last page, which has room.

## Risks / Trade-offs

- **Layout.** A scratch build of the corrections has 198 pages, every chapter on its pages with the same last-page
  line count as `2c91bce`'s, and the three early layout rules pass. The first draft's wording for the orchestrate
  chapter (只读不写就能答出的问题) pushed it to an eighth page, 199 in all; 只读任务 keeps it at seven. The first wording of
  the 已核验 cell left one character alone on p. 29. The evaluate chapter's last page is full: the cold read's
  sentence on per-question comparison fits by shorter wording in the same paragraph (同一种做法再做一遍, 两者之差, 也限制).
  With the read-through's corrections the scratch build keeps 198 pages and every chapter's last-page line count;
  figure 2's nodes are 60 mm wide, not 46, because the range label wrapped across the arrow in the narrower box.
- **Answered places.** Twenty-four of the places the search reported are answered, not changed; a judge may read one of
  them otherwise.
