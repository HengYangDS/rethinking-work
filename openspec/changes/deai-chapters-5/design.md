# Design: rewrite the practice chapters and the closing for a human voice

## Context

See [proposal.md](proposal.md). The committee's report and the 1.0.6 page text are at
`build/evidence/deai-20261225/`; the rules the rewrite follows are `.agents/skills/book-chinese-prose/`
(`references/composition.md` after Change `deai-prose`, head `f1446dfb`). The pilot's decisions are in
`openspec/changes/archive/2026-12-25-pilot-chapters/design.md`, the earlier batches' in
`openspec/changes/archive/2026-12-25-deai-chapters-1/design.md`,
`openspec/changes/archive/2026-12-26-deai-chapters-2/design.md`,
`openspec/changes/archive/2026-12-27-deai-chapters-3/design.md` and
`openspec/changes/archive/2026-12-27-deai-chapters-4/design.md`. The baseline of this lane is `dev` at
`5580228` (after Change `deai-chapters-4`): 212 pages; 「思考的练习」 on pages 35–41, 「智能体的练习」 on
92–96, 「交与收的练习」 on 140–143, 「协作的练习」 on 180–184, 「结语」 on 189 and 「后记」 on 190.

## Goals / Non-Goals

**Goals:**

- Every paragraph of the four practice chapters and the closing reads as written by one person for
  colleagues: one assertion to a sentence, the doer as the subject, a paragraph that opens on what the
  reader needs and stops on the fact.
- The four practice chapters' opening and closing sentences differ from their neighbours' (the last chapter
  of each part before them), and the 结语 and 后记 open and close in kinds of their own.
- The facts, numbers, commands, quoted words, limits, owners and references are the same after the rewrite.

**Non-Goals:**

- Merging or renaming chapters, parts or terms; moving 「上手」; the chapters already rewritten; the back
  matter (随书练习, 速查, 工具地图, 条件与依据, 索引).
- A new gate or threshold. The sentence and paragraph figures are measured before and after and read as
  evidence; no script refuses a chapter on them.
- Inventing a name, an hour, a quotation or an event.
- Release, tag, `main` or any paid run.

## Decisions

- **The whole prose of the five files is rewritten, not the passages the committee quoted.** The same
  reading as the pilot: a passage left untouched keeps the template the rules no longer ask for. This
  includes the prose inside `#question[...]`, `#answer(<id>)[...]` and `#checklist[...][...]`; their ids,
  titles, labels and structure stay as they are.
- **What stays byte-identical.** Every fenced code block and command, every `#matrix`, `#reader-figure`,
  `#note`, `#practice-plan`, `#question(<id>, [...])` label, `#answer(<id>)`, `#checklist[...]` name, the
  `#chapter(...)` call (kind, title, lead, label), the `#import` lines, the author line and the index marks.
  `blocks.py` compares the blocks and `fact-pillars.py` the calls and pillars against `5580228`.
- **The fact pillars are checked by a script and by a reader.** The pilot's scripts (`fact-pillars.py`,
  `blocks.py`, `prose-figures.py`, `extended-figures.py` in `build/evidence/pilot-chapters/`) are rerun on
  the five files against `5580228`. The multiset comparison of digits and number words, Latin identifiers,
  quoted strings, every Typst call and label, and index marks is a preliminary check; the independent
  reading compares each claim with its subject, value, unit, conditions and owner. A difference the script
  reports is either a defect or a deliberate removal of a repeated statement, which this design names.
- **Opening and closing kinds, against the neighbours.**
  - 「思考的练习」 opens on what the part's method becomes here — steps a reader can follow — and closes on
    the five questions as a person's own way of understanding, handing the reader to part three. Chapter 8
    before it closes on sunk effort not deciding the next choice; so the practice chapter opens on a
    practice, not on a judgment.
  - 「智能体的练习」 opens on the steps of the part's hands-on sections that are done in the reader's own
    `~/first-session`, and closes on handing the reader to 「交出去以后」 with a question. Chapter 14
    before it (rewritten in `deai-chapters-2`) closes on what memory keeps.
  - 「交与收的练习」 opens on the three exercises as the order of one piece of work, and closes on a
    person's bandwidth as the limit that sends the reader to 「一群人」. Chapter 21 before it closes on the
    three parts of the ruler.
  - 「协作的练习」 opens on the four exercises mapped to chapters 23 to 26, and closes on each person's
    understanding as what the group rests on, sending the reader to 「人本身」. Chapter 30 before it (the
    pilot's) closes on culture: it cannot be written into a rule and is only done consistently in daily
    practice.
  - 「结语」 opens on the four hard questions and the one answer the parts share, and closes on the reader's
    own next step and on choosing to understand. 「后记」 opens on the five items of a record and closes on
    the book being put down when the reader can reason out what it does not cover.
- **What the rewrite removes by name.**
  - Road maps and paragraphs that announce what a section will do, where a short pointer is not needed.
  - 「称为」 as the way conditions are named.
  - Paragraphs that open or close by stamping a judgment of fifteen characters or fewer, where it only
    labels what the paragraph says.
  - Sentences that restate the previous one, and closings that restate the chapter's points.
  - 「其一……其二……」-style ordinals where the items are not a record; the four principles of the 结语
    keep their numbered list and the five items of the 后记 keep their headed paragraphs, because they are
    a record.
- **Sentences.** A colon that opens a list and semicolons between its items stay where the reader must hold
  the items side by side (checklists, the numbered principles); elsewhere a chain becomes two or three
  sentences of subject and verb.
- **Register.** Standard written Chinese, not officialese: 应当、须、不得 without a doer are replaced by a
  person doing something or by a plain statement with its reason. No first person, no slogan, no ornament,
  no new four-character phrase that only sounds like style. In the 结语 the book's own terms (弄明白,
  做出来, 带宽, 时点) keep the senses `references/terms.md` gives them.
- **Reviews.** A reader who did not write the passages reads every changed passage against
  `.agents/skills/book-chinese-prose/references/reading-brief.md`; the printed commands are reviewed against
  the run records. Both are recorded in `publication/acceptance/reviews.toml` through
  `just --justfile publication/justfile record-review`. The owner reads the result and decides.

## Risks / Trade-offs

- [A fact changes during the rewrite] → the fact-pillar script compares the old and the new text as
  multisets; a difference is read and either repaired or named in this design.
- [A good passage is flattened] → the committee's calibration passages keep their form; recorded lines (the
  report sample, the tool notes, the rewritten notes, the review comment sample, the request) stay quoted.
- [The page count grows past the ceiling] → the ledger is taken after the batch; the ceiling is 256 pages
  and the baseline 212.
- [A code block or table is altered by a prose edit] → `blocks.py` compares every code block, matrix, note
  and plan block byte for byte against `5580228`.
- [The reading finds a point that needs the rules changed] → the rule is changed in the Skill first, then
  the passage; the rules own the standard, the passage follows.

## Review

Two readers who did not write the passages read the five files whole against
`references/reading-brief.md` and the old text at `5580228`
(`build/evidence/deai-chapters-5/reader-a.md`, `reader-b.md`): Reader A raised 12 points, Reader B 7, and the
points they share agree. One independent review (ocr, ucloud-gpt gpt-6.3-astra) read `5580228..e133ac8` on
2026-12-28 (`ocr-review-1.json`): complete, 9 files selected, 4 comments (one medium, three low). Every point
was checked against the old text and the rules. All reader points and all 4 ocr comments are settled.

- **Readers' wording findings** (A, B): written register restored where the rewrite had turned colloquial —
  没了→消失了, 带着→带有, 归成→归为, 应有而缺了→应有而缺失, 盖住→掩盖, 答不了→回答不了, 又没说→没有说明,
  自己加上→自行加上, 可要是→但如果, 它不算→它不会计入, 不用问/也不问→无须询问/也不询问, 跑查询/比结果→运行查询/比对结果,
  弄坏→损坏, 没人→无人, 值得想→值得思考, 得→须; 「汇总数据」 gains 对 to keep the parallel with 「明细数据」; 「关键在
  连接条件里要带上时间」 becomes 「关键是连接条件里要带上时间」. Committed as `60f2b8c`.
- **ocr 1** (proposal.md): `practice-doing.typ` has three code blocks and two notes, not two and three; the
  proposal now gives the right counts.
- **ocr 2** (design.md): the 后记's five items are headed paragraphs, not a numbered list; the design now
  says so.
- **ocr 3** (design.md): chapter 30 closes on culture, not on the lead's standard; the neighbour description
  now matches `leading.typ`.
- **ocr 4** (design.md): the proposal said each practice chapter's lead is rewritten while the design keeps
  the `#chapter(...)` call byte-identical. The lead was not rewritten; the proposal now lists it with what
  stays byte-identical.

After these answers the fact-pillar script reports no difference in all five files, and the protected
blocks stay byte-identical to `5580228`.

The rebuilt edition is 213 pages, one more than the 212 at `5580228`: 协作的练习 runs to a sixth page
(180–185) and the chapters after it move one page later; the ceiling is 256. The page ledger (`ledger.txt`)
and diagnostics (`diagnostics.txt`) report no layout rule. The sentence and paragraph figures before and
after are in `figures-before.txt` and `figures-after.txt`: mean sentence length falls in three of the five
files (practice-agent from 34.7 to 34.1, practice-doing from 23.8 to 23.4, closing from 38.2 to 36.6), and
rises slightly in practice-thinking (31.5 to 31.8) and practice-collaborating (27.6 to 27.5); sentences over
sixty characters fall in practice-agent (16.7% to 15.5%) and closing (12.2% to 9.3%), hold in practice-doing
(2.3%) and practice-collaborating (7.1%), and rise slightly in practice-thinking (12.3% to 12.5%). The
first full check found three justified lines opened past the bound (`opened`, pages 37–38); restoring the old
wording of the two paragraphs whose shortened text had moved the line breaks cleared it.
