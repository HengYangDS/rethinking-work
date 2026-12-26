# Design: rewrite the rest of parts three and four for a human voice

## Context

See [proposal.md](proposal.md). The committee's report and the 1.0.6 page text are at
`build/evidence/deai-20261225/`; the rules the rewrite follows are `.agents/skills/book-chinese-prose/`
(`references/composition.md` after Change `deai-prose`, head `f1446dfb`). The pilot's decisions are in
`openspec/changes/archive/2026-12-25-pilot-chapters/design.md`, the last batch's in
`openspec/changes/archive/2026-12-25-deai-chapters-1/design.md`. The baseline of this lane is `dev` at
`e3786ec` (release 1.0.7): 212 pages; chapter 9 on pages 43–49, chapter 14 on 87–91, chapter 15 on 98–100,
chapter 16 on 101–104, chapter 17 on 105–111, chapter 18 on 112–120, chapter 19 on 121–126, chapter 21 on
135–139.

## Goals / Non-Goals

**Goals:**

- Every paragraph of the eight chapters reads as written by one person for colleagues: one assertion to a
  sentence, the doer as the subject, a paragraph that opens on what the reader needs and stops on the fact.
- Each chapter opens and closes in a way that differs from its neighbours.
- The facts, numbers, commands, quoted words, limits, owners and references are the same after the rewrite.

**Non-Goals:**

- Merging or renaming chapters, parts or terms; moving 「上手」; the practice chapters (`练二`, `练三`) and the
  chapters of parts one, two, five and six; the reading-experience items the committee listed that 1.0.7 did not
  take (the 上手 page column of table 45, task words in the index, section-level contents, the 上手 strip).
- A new gate or threshold. The sentence and paragraph figures are measured before and after and read as
  evidence; no script refuses a chapter on them.
- Inventing a name, an hour, a quotation or an event.
- Release, tag, `main` or any paid run.

## Decisions

- **The whole chapter is rewritten, not the passages the committee quoted.** The same reading as the pilot:
  a passage left untouched keeps the template the rules no longer ask for.
- **The fact pillars are checked by a script and by a reader.** The pilot's scripts (`fact-pillars.py`,
  `blocks.py`, `prose-figures.py`, `extended-figures.py` in `build/evidence/pilot-chapters/`) are rerun on the
  eight files against `e3786ec`. The multiset comparison of digits and number words, Latin identifiers, quoted
  strings, every Typst call and label, and index marks is a preliminary check; the independent reading compares
  each claim with its subject, value, unit, conditions and owner. A difference the script reports is either a
  defect or a deliberate removal of a repeated statement, which this design names.
- **Commands, prompts, output and hands-on steps keep their exact form.** The prose around a block is
  rewritten; the block is not.
- **Opening and closing kinds, against the neighbours.**
  - Chapter 9 keeps its opening on the export function and the delegation sent for it, and its closing on the
    three layers: what is not put in front of the agent is not known to it. Chapter 8 before it (rewritten in
    `pilot-chapters`) closes on a judgment; chapter 10 after it opens on the same export function as an action
    lead, so chapter 9's opening stops at the delegation and its result rather than repeating chapter 10's
    first step.
  - Chapter 14 keeps its opening on a reason written into a commit message that the later session did not consult, and its
    closing on memory as a question of context; the closing no longer repeats the chapter's opening phrase
    word for word.
  - Chapter 15 opens on the one-line delegation and what it leaves unknown, and ends on the delegation sample
    as the chapter already does; the closing line is not a list of points.
  - Chapter 16 opens on the two reports whose summary and detail disagree (the substitution assessment of the
    preface and a cluster inspection report), and closes on how much verification is enough, by whether a step
    can be undone and how many people it touches, and who accepts.
  - Chapter 17 opens on the researcher's snapshot and the two delegations, and closes on what a comparison can
    show and what it cannot; the closing is not a three-part list.
  - Chapter 18 opens on the inventory interrupted mid-way, and closes on progress notes and the stated goal;
    the closing drops the repeated count frame.
  - Chapter 19 opens on a write that failed to an isolated copy of the old database, and closes on the three rules that outlive the
    tools; the reading is kept and the list is carried by the sentences.
  - Chapter 21 opens on the three drafts of the assessment report whose counts cannot be compared, and closes
    on the three parts of the ruler; the closing does not repeat the three nouns as a list.
- **What the rewrite removes by name.**
  - Road maps and paragraphs that announce what a section will do (「这一章讲……」「下文……」), where a short
    pointer to a section is not needed.
  - 「称为」 as the way conditions are named.
  - Paragraphs that open or close by stamping a judgment of fifteen characters or fewer, where it only
    labels what the paragraph says.
  - Sentences that restate the previous one, and closings that restate the chapter's points.
- **Sentences.** A colon that opens a list and semicolons between its items stay where the reader must hold
  the items side by side (tables, three layers, the six properties); elsewhere a chain becomes two or three
  sentences of subject and verb.
- **Register.** Standard written Chinese, not officialese: 应当、须、不得 without a doer are replaced by a
  person doing something or by a plain statement with its reason. No first person, no slogan, no ornament, no
  new four-character phrase that only sounds like style.
- **Reviews.** A reader who did not write the passages reads every changed passage against
  `.agents/skills/book-chinese-prose/references/reading-brief.md`; the printed commands are reviewed against
  the run records. Both are recorded in `publication/acceptance/reviews.toml` through
  `just --justfile publication/justfile record-review`. The owner reads the result and decides.

## Risks / Trade-offs

- [A fact changes during the rewrite] → the fact-pillar script compares the old and the new text as
  multisets; a difference is read and either repaired or named in this design.
- [A good passage is flattened] → the committee's calibration passages keep their form; recorded lines (the
  inspection reports, the delegation sample, the run outputs) stay quoted.
- [The page count grows past the ceiling] → the ledger is taken after the batch; the ceiling is 256 pages
  and the baseline 212.
- [A command is altered by a prose edit] → `blocks.py` compares every code block and output block byte for
  byte against `e3786ec`.
- [The reading finds a point that needs the rules changed] → the rule is changed in the Skill first, then
  the passage; the rules own the standard, the passage follows.

## Review

One independent review (ocr, ucloud-gpt gpt-6.3-astra) read `e3786ec..6e547da` on 2026-12-26
(`build/evidence/deai-chapters-2/ocr-review-1.json`): complete, 12 files selected, 10 comments (three
medium, seven low). Two readers who did not write the passages read the eight chapters whole against
`references/reading-brief.md` and the old text at `e3786ec` (`build/evidence/deai-chapters-2/reader-a.md`,
`reader-b.md`): 13 points each, 26 in all. Every point was checked against the old text and the rules;
the answers are grouped here. Twenty-six reading points and all ten ocr comments are settled.

- **Chapter 9 opening and its two examples** (reader A; ocr). The lead now names what is handed over:
  「把这件事交给 Claude Code，委托是这样写的」, and the table is 「按这份委托运行一次的经过」 again. The
  six-properties paragraph opens 「归结起来是两点，各配上……一件事实」 instead of 「每点」 before the
  points are named, and 「另外，」 no longer stands for 其二; the 「不可靠」 section says 「因此测试要让
  智能体读得到、改不到」, and 「不能靠再问它一遍来确认」 keeps the limit the chapter argues for. The
  two-row example now begins 「有一次，提示里写明了两行数据」 (ocr: 「那一次」 had no antecedent), and
  the model-choice section opens 「先看模型能否完成这件事」 rather than calling model tier a criterion.
  「所以它做错了事」 and 「两种情形下，它同样拿不到数：」 carry their subject again.
- **Chapter 9 capitals and pointers** (readers A and B). 「工具是真正接触现实的一层」 keeps 真正; 「第六条
  既然随事先给的规则而变」 keeps 既然; 「以只为演示而设的服务商 `example` 为例」 drops 下面; and 「最后看
  本机的模型。`ollama list`……」 no longer has two colons in one sentence.
- **Chapter 14 examples** (readers A and B). 「提交说明里记下了排除的做法：把空值补成零」 keeps the
  colon that makes the second half the explanatory one; 「凭据不存入。只与这一次会话有关的内容……」 is
  two sentences again; the sample output sentence starts 「11 月 18 日一次运行中第一条命令的输出如下」.
  The closing keeps its thesis and reads 「记忆仍是上下文的问题。不论换哪一套记忆系统，要答的还是存
  什么、存在哪里、何时放回来。」
- **Chapter 15 links and requirement** (reader A, B). 「所以交的时候要写清楚」 and 「因为那条限制他自己
  仍然记得」 keep the links; 「要求它在某处停下，就明确写出」 keeps the requirement without 若……就;
  「见后文的放手一节」 and 「回到前文说的」 replace 下一节 and 上面.
- **Chapter 16 limits and colons** (readers A and B). 「分出哪几条真正要紧」「哪里真正困难」「真正要查
  的那个库」 restore 真正; 「要核得过来，先得理解这件事。」 is one plain sentence; 「有些记录照样会得到
  正确的答案」 puts the actor back; 「核对前后是否一致。开头那两份报告的问题……」 is one colon again.
- **Chapter 17 accuracy** (readers A and B; ocr). 「第一行与#chapref(<first>)中的相同」 names the line,
  not the whole command; 「还应当选好一条探针」 keeps the requirement; 「核对这份回答，没有发现错误」
  reports what the check found instead of asserting the answer error-free; 「再读查询。查询在
  `session/query.sql` 里……」 and 「亲手核对一只：S01……」 have one colon each; the closing reads
  「委托写齐五项，选一条探针，先验收样品，再扩大范围。算出来的，对照查询和原始记录核验，推断的
  先搁置。一组对照能说明多少，以次数、模型和任务为限。」 (ocr: no three-part list after the title,
  and no colon frame).
- **Chapter 18 script and table** (readers A and B; ocr). 「只能全部重做。问题在于没有记下做到了哪里。」
  states the cause without repeating it after a colon; 「对照这张表，前面的脚本只做到了第一行要求的
  一半：……」 avoids the nested colon; 「真正理解这件事的人」 restores 真正; 「试一试不调用模型：在应有
  产出而没有时，怎样让人知道。」 is a sentence again; 「出现以下八种情形之一，出现一种，脚本就输出
  一句」 keeps the count; 「把最后一行换成随后代码块的第一行」 names the line; 「章末“上手”一节」 drops
  本章.
- **Chapter 19 opening and hands-on** (reader A). 「例子分两步。第一步，……」 and 「可以在本机用 DuckDB
  做一遍，不调用模型；准备见#chapref(<companion>)。」 carry their own sentences.
- **Chapter 21 wording and closing** (readers A and B; ocr). 「运行下面这条命令」 keeps its antecedent;
  「旧做法量出的成绩」 names the third part as a thing; the closing starts with the actions,
  「一次只改变一项，修改做法的一方不能同时掌握题目和评分。换一套评测软件，这把尺子的三个部分仍要一样
  样备齐。」 and drops the colon list of the three nouns.
- **Declined: the `#closing` shape across chapters** (reader A). Seven of the eight chapters end on a
  restatement under `#closing`, three of them on 「换代／照旧」; reader A reads that against the rule
  of one closing kind per chapter. The pattern predates this Change and runs through the book's
  chapters, so choosing new closing kinds is the reader's reading, not a repair this Change makes.
  The same holds for 下面 still standing in a sentence this Change did not rewrite.

After the fixes the fact-pillar script reports no difference for any of the eight files, and every code
block is byte-identical to `e3786ec`. No number, command, quotation, limit, owner or reference changed.
