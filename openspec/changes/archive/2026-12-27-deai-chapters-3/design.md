# Design: rewrite the rest of parts five and six for a human voice

## Context

See [proposal.md](proposal.md). The committee's report and the 1.0.6 page text are at
`build/evidence/deai-20261225/`; the rules the rewrite follows are `.agents/skills/book-chinese-prose/`
(`references/composition.md` after Change `deai-prose`, head `f1446dfb`). The pilot's decisions are in
`openspec/changes/archive/2026-12-25-pilot-chapters/design.md`, the last batches' in
`openspec/changes/archive/2026-12-25-deai-chapters-1/design.md` and
`openspec/changes/archive/2026-12-26-deai-chapters-2/design.md`. The baseline of this lane is `dev` at
`e09f86c` (release 1.0.8): 212 pages; chapter 22 on pages 145–147, chapter 23 on 148–151, chapter 24 on
152–154, chapter 25 on 155–158, chapter 26 on 159–162, chapter 28 on 169–173, chapter 29 on 174–175, and
chapter 31 on 186–190.

## Goals / Non-Goals

**Goals:**

- Every paragraph of the eight chapters reads as written by one person for colleagues: one assertion to a
  sentence, the doer as the subject, a paragraph that opens on what the reader needs and stops on the fact.
- Each chapter opens and closes in a way that differs from its neighbours.
- The facts, numbers, commands, quoted words, limits, owners and references are the same after the rewrite.

**Non-Goals:**

- Merging or renaming chapters, parts or terms; moving 「上手」; the practice chapter `练四` and the
  chapters of parts one and two and the remaining chapters of parts three and four; the reading-experience
  items the committee listed that 1.0.7 did not take (the 上手 page column of table 45, task words in the
  index, section-level contents, the 上手 strip).
- A new gate or threshold. The sentence and paragraph figures are measured before and after and read as
  evidence; no script refuses a chapter on them.
- Inventing a name, an hour, a quotation or an event.
- Release, tag, `main` or any paid run.

## Decisions

- **The whole chapter is rewritten, not the passages the committee quoted.** The same reading as the pilot:
  a passage left untouched keeps the template the rules no longer ask for.
- **The fact pillars are checked by a script and by a reader.** The pilot's scripts (`fact-pillars.py`,
  `blocks.py`, `prose-figures.py`, `extended-figures.py` in `build/evidence/pilot-chapters/`) are rerun on
  the eight files against `e09f86c`. The multiset comparison of digits and number words, Latin identifiers,
  quoted strings, every Typst call and label, and index marks is a preliminary check; the independent
  reading compares each claim with its subject, value, unit, conditions and owner. A difference the script
  reports is either a defect or a deliberate removal of a repeated statement, which this design names.
- **Commands, prompts, output and hands-on steps keep their exact form.** The prose around a block is
  rewritten; the block is not. Chapter 25 carries three shell blocks and three output blocks; chapter 26
  carries a note and a figure; chapter 29 carries a note template.
- **Opening and closing kinds, against the neighbours.**
  - Chapter 22 keeps its opening on the two production platforms that never mention each other, and its
    closing on what a small team needs from its second reader; chapter 21 before it closes on the three
    parts of the ruler, so chapter 22 opens on the example rather than on a judgment.
  - Chapter 23 keeps its opening on the alarm button and the two rules the manual states about it, and
    closes on where an agent must stop and where that is written down.
  - Chapter 24 keeps its opening on the generated minutes whose to-do column is empty, and closes on the
    vague wording that hides an unthought question.
  - Chapter 25 keeps its opening on the study whose structure a reviewer asked to change and the author's
    own revision that still failed, and closes on the two ways a review is misused.
  - Chapter 26 keeps its opening on the handover document of more than twenty projects, and closes on what must be
    removed and what cannot replace understanding.
  - Chapter 28 keeps its opening on the twelve briefs whose drafting became fast and whose review did
    not, and closes on what waits when a change is really switched.
  - Chapter 29 keeps its opening on the member's three evaluations and the three things the lead reviews
    with him, and closes on guidance that shows the gap without filling it.
  - Chapter 31 keeps its opening on the newcomers who deliver a report in days, and closes on why
    understanding stays each person's own choice; chapter 30 before it is the pilot's (rewritten in
    `pilot-chapters`) and closes on the lead's standard.
- **What the rewrite removes by name.**
  - Road maps and paragraphs that announce what a section will do (「这一章讲……」「下文……」), where a short
    pointer to a section is not needed.
  - 「称为」 as the way conditions are named.
  - Paragraphs that open or close by stamping a judgment of fifteen characters or fewer, where it only
    labels what the paragraph says.
  - Sentences that restate the previous one, and closings that restate the chapter's points.
- **Sentences.** A colon that opens a list and semicolons between its items stay where the reader must hold
  the items side by side (tables, the five roles, the five stop conditions); elsewhere a chain becomes two
  or three sentences of subject and verb.
- **Register.** Standard written Chinese, not officialese: 应当、须、不得 without a doer are replaced by a
  person doing something or by a plain statement with its reason. No first person, no slogan, no ornament,
  no new four-character phrase that only sounds like style.
- **Reviews.** A reader who did not write the passages reads every changed passage against
  `.agents/skills/book-chinese-prose/references/reading-brief.md`; the printed commands are reviewed against
  the run records. Both are recorded in `publication/acceptance/reviews.toml` through
  `just --justfile publication/justfile record-review`. The owner reads the result and decides.

## Risks / Trade-offs

- [A fact changes during the rewrite] → the fact-pillar script compares the old and the new text as
  multisets; a difference is read and either repaired or named in this design.
- [A good passage is flattened] → the committee's calibration passages keep their form; recorded lines (the
  interface output of `ocr delegate`, the `git diff` and difftastic diffs, the note samples) stay quoted.
- [The page count grows past the ceiling] → the ledger is taken after the batch; the ceiling is 256 pages
  and the baseline 212.
- [A command is altered by a prose edit] → `blocks.py` compares every code block and output block byte for
  byte against `e09f86c`.
- [The reading finds a point that needs the rules changed] → the rule is changed in the Skill first, then
  the passage; the rules own the standard, the passage follows.

## Review

Two readers who did not write the passages read the eight chapters whole against
`references/reading-brief.md` and the old text at `e09f86c` (`build/evidence/deai-chapters-3/reader-a.md`,
`reader-b.md`): Reader A raised 11 points, Reader B 13. One independent review (ocr, ucloud-gpt
gpt-6.3-astra) read `e09f86c..58c8397` on 2026-12-27 (`build/evidence/deai-chapters-3/ocr-review-1.json`):
complete, 12 files selected, 16 comments (seven medium, nine low). Every point was checked against the old
text and the rules. All 24 reader points and all 16 ocr comments are settled.

- **Chapter 22** (readers A, B; ocr 3, 37). The opening restores the hypothetical cue 「设想一个数据团队
  有两套运行生产任务的平台」 and no longer repeats 分担劳动 in adjacent sentences: 「如今一个人带着智能体
  就能独自把一件事做完，这个理由正在减弱。#partref("交出去以后")讲的交出、收回、核验，正是把一件事
  从头做到尾的办法」 (A and B asked opposite changes to this sentence; both are met by shortening the
  first and keeping the second). The paragraph before the three gaps opens again with 「数量之外，还有
  三处缺口，一个人无法自行弥补。」, and the three gaps are named again (「自己的错看不见。」 「自己弄明白
  的留不下。」 「自己的标准守不住。」) so that 「这三处缺口」 and 「补这三处缺口」 have their antecedent;
  「这三种帮助」 becomes 「这几种帮助」. The boundary sentence reads 「数据部门和需求方之间的界线，按
  “谁负责”来划，不看“谁做得出来”」.
- **Chapter 23** (readers A, B; ocr 3, 39). The alarm scene opens 「设想值班的人收到一条告警」 (ocr 3);
  「人也不让智能体给它自己授权」 (B); 「核查一遍也可以」 (B); 「如果只有他本人知道这些，别人就接不上
  手」 keeps the condition (ocr 39); 「没有送进去的，智能体不知道」 restores the old wording after the Vale
  gate refused 东西; the closing reads 「所以对智能体要特别交代在哪里停……这些地方要写在明处」 without
  the triple 停 and 写 (A).
- **Chapter 24** (readers A, B; ocr 35). 「它写的是说得通的下文」 (A); the minutes closing reads 「写纪要
  时要留意两种常见的错误：把“表示理解”写成“批准”，把“谈过了”写成“解决了”」, dropping the doubled 常 /
  常见 (B) and the "prediction" phrasing (ocr).
- **Chapter 25** (readers A, B; ocr 5, 120). The study's opening reads 「作者这才在回应中列出这一版的
  问题。他调整仓库结构时，这些问题就已存在，他却没有看出来」 (ocr 5). The closing reads 「评审的毛病
  有两种。一种是评审用得过多：……花的力气要与后果相称：……从简即可。另一种是过度依赖评审：……」
  (A and B on symmetry and the doubled 即可; ocr on the missing antecedent of 一种 and on the design's
  sentence count, which now says 「two misuses」).
- **Chapter 26** (readers A, B; ocr 55). 「要求找得到，是指……」 (A); 「补救时，系统上是完善重连机制」
  and 「阻塞在哪里，有一个地方可以查」 (B); 「差别在于环境」 drops the added 只 (ocr).
- **Chapter 28** (readers B; ocr 20, 34). 「但评价一个人要看他做成的工作」 and 「比较各自省了多少」 (B);
  「团队把四项合起来看趋势，据此决定下一件事往哪里加力；单看一项，不足以评价一个人」 (ocr 20:
  「才能」 read as a prerequisite); the status-table path reads 「改变提交审阅的内容，是几条路里值得细想
  的一条。……为此，团队可以提交一张覆盖全部十二个来源的状态表……」 (ocr 34).
- **Chapter 29** (readers A, B; ocr 12, 46). The tier list is one sentence again, the levels held side by
  side (A, B); 「规则写下了，团队还要经团队仓库把它送到各人的机器上，宿主读得到才算生效」 names the
  route and the destination (B, ocr; A's repetition note is met by the earlier sentence keeping its
  "written and sent" clause); 「下半年，这名成员把取舍写在每件评估前」 names the member (ocr 46).
- **Chapter 31** (readers A, B; ocr 36). 「隐患在于」 restores the link (A); 「要看一个人是否学会了一种
  方法，可以换一个条件，看他还能不能做对」 (B, ocr); 「智能体和记录能接过去的有两样。一样是动手：
  ……」 (B); 「绝了」 no such; 「两样」 restored.
- **Design document** (ocr 58, 59, 91): the three documentation comments are applied — the chapter 26
  lead says 「more than twenty projects」, the chapter 25 closing is described as the two misuses, and
  the abridged diff is named `git diff`.

After these answers the fact-pillar script reports only the named removals (the same list as before the
answers), every code block and output block is byte-identical to `e09f86c`, the Vale book gate passes on
63 files, and the credited reading is settled: the reading counts 24 points, none declined.

The first rebuilt edition split two notes across pages (chapter 25's 「评审意见示例」 and chapter 29's
「目标模板」); a few words trimmed before each note keep both whole (commit `79769cc`). The rebuilt
edition is 212 pages as at `e09f86c`, and the ledger and diagnostics saved under
`build/evidence/deai-chapters-3/` report no layout rule.
