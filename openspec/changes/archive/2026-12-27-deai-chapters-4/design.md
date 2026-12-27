# Design: rewrite the remaining chapters of parts one and two for a human voice

## Context

See [proposal.md](proposal.md). The committee's report and the 1.0.6 page text are at
`build/evidence/deai-20261225/`; the rules the rewrite follows are `.agents/skills/book-chinese-prose/`
(`references/composition.md` after Change `deai-prose`, head `f1446dfb`). The pilot's decisions are in
`openspec/changes/archive/2026-12-25-pilot-chapters/design.md`, the earlier batches' in
`openspec/changes/archive/2026-12-25-deai-chapters-1/design.md`,
`openspec/changes/archive/2026-12-26-deai-chapters-2/design.md` and
`openspec/changes/archive/2026-12-27-deai-chapters-3/design.md`. The baseline of this lane is `dev` at
`46e406f` (after release 1.0.9): 212 pages; chapter 1 on pages 6–8, chapter 2 on 9–11, chapter 4 on 19–22,
chapter 5 on 23–26, chapter 6 on 27–28, chapter 7 on 29–32, and chapter 8 on 33–34. Chapter 3 between them
is the pilot's; chapter 9 after them is `deai-chapters-2`'s.

## Goals / Non-Goals

**Goals:**

- Every paragraph of the seven chapters reads as written by one person for colleagues: one assertion to a
  sentence, the doer as the subject, a paragraph that opens on what the reader needs and stops on the fact.
- Each chapter opens and closes in a way that differs from its neighbours.
- The facts, numbers, commands, quoted words, limits, owners and references are the same after the rewrite.

**Non-Goals:**

- Merging or renaming chapters, parts or terms; moving 「上手」; the practice chapters, the closing, the
  afterword and the appendices, and the chapters already rewritten; the reading-experience items the
  committee listed that 1.0.7 did not take (the 上手 page column of table 45, task words in the index,
  section-level contents, the 上手 strip).
- A new gate or threshold. The sentence and paragraph figures are measured before and after and read as
  evidence; no script refuses a chapter on them.
- Inventing a name, an hour, a quotation or an event.
- Release, tag, `main` or any paid run.

## Decisions

- **The whole chapter is rewritten, not the passages the committee quoted.** The same reading as the pilot:
  a passage left untouched keeps the template the rules no longer ask for.
- **The fact pillars are checked by a script and by a reader.** The pilot's scripts (`fact-pillars.py`,
  `blocks.py`, `prose-figures.py`, `extended-figures.py` in `build/evidence/pilot-chapters/`) are rerun on
  the seven files against `46e406f`. The multiset comparison of digits and number words, Latin identifiers,
  quoted strings, every Typst call and label, and index marks is a preliminary check; the independent
  reading compares each claim with its subject, value, unit, conditions and owner. A difference the script
  reports is either a defect or a deliberate removal of a repeated statement, which this design names.
- **Commands, prompts, output and quoted lines keep their exact form.** The sample commissions in chapters
  4 and 5, the recorded group-chat line in chapter 4, and every table and figure stay byte-identical; the
  prose around them is rewritten.
- **Opening and closing kinds, against the neighbours.**
  - Chapter 1 keeps its opening on the industry classification table that went green on Friday while the
    researcher's backtest rested on the wrong standard, and its closing on a team that does not wait for the
    organization to set its own requirements, checks and owners. Chapter 2 after it opens on a judgment; so
    chapter 1 opens on an event.
  - Chapter 2 keeps its opening on the full comparison of two vendors' daily quotes and the week needed to
    find out what the differences mean, and closes on the sentence it starts from: what was once finished
    in passing can no longer be trusted to finish in passing. Chapter 3 after it (the pilot's) closes on the
    two bottom lines.
  - Chapter 4 keeps its opening on the coverage ratio that fell from 42% to 18% and the message in the
    group chat that asked whether the vendor had a problem, and closes with a #closing note on the two
    ways the question gets lost: forcing a question that has not formed, and waiting for a question that
    never gets clear enough. Chapter 3 before it closes on the two bottom lines; chapter 5 after it closes
    on why a clue one likes is worth checking more, not less.
  - Chapter 5 keeps its opening on the alternative-data field the vendor said recorded the disclosure time
    and that a later comparison showed was sometimes earlier, and closes with a #closing note on checking
    what matters and leaving the rest as unverified clues.
  - Chapter 6 keeps its opening on four million four hundred thousand differing records that no one can read
    one by one, and closes on the model that only has to be good enough and on the suspicion owed to one
    that explains everything. Chapter 5 before it closes on the mentioned clue; chapter 7 after it opens on
    two tests with opposite conclusions.
  - Chapter 7 keeps its opening on one dataset tested twice two years apart with opposite conclusions, and
    closes on a conclusion that states its basis and its range, so that when a condition changes the reader
    knows which sentence to revise. Chapter 6 before it closes on a suspect model; chapter 8 after it opens
    on a paid tool tried twice.
  - Chapter 8 keeps its opening on the paid tool tried twice with opposite conclusions, and closes on
    sunk effort not deciding the next choice, with the two answers: a small trial first, and a reserved
    share of time for exploration. Chapter 9 after it (the earlier batch's) opens on the model and its
    shell.
- **What the rewrite removes by name.**
  - Road maps and paragraphs that announce what a section will do (「这一章讲……」「下文……」), where a short
    pointer to a section is not needed.
  - 「称为」 as the way conditions are named.
  - Paragraphs that open or close by stamping a judgment of fifteen characters or fewer, where it only
    labels what the paragraph says.
  - Sentences that restate the previous one, and closings that restate the chapter's points.
  - 「其一……其二……其三……」 enumerations of first, second and third where the items are not a record
    (chapter 1's three meanings and three things left behind).
- **Sentences.** A colon that opens a list and semicolons between its items stay where the reader must hold
  the items side by side (tables, the six kinds of statement, the statuses); elsewhere a chain becomes two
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
  group-chat message, the sample commissions, the quoted report openings) stay quoted.
- [The page count grows past the ceiling] → the ledger is taken after the batch; the ceiling is 256 pages
  and the baseline 212.
- [A table or figure is altered by a prose edit] → `blocks.py` compares every matrix, note, closure and
  quoted block byte for byte against `46e406f`.
- [The reading finds a point that needs the rules changed] → the rule is changed in the Skill first, then
  the passage; the rules own the standard, the passage follows.

## Review

Two readers who did not write the passages read the seven chapters whole against
`references/reading-brief.md` and the old text at `46e406f` (`build/evidence/deai-chapters-4/reader-a.md`,
`reader-b.md`): Reader A raised 4 points, Reader B 12, and the points they share agree. One independent
review (ocr, ucloud-gpt gpt-6.3-astra) read `46e406f..afa64ac` on 2026-12-27 (`ocr-review-1.json`):
complete, 11 files selected, 4 comments (two medium, two low). Every point was checked against the old text
and the rules. All 16 reader points and all 4 ocr comments are settled.

- **Chapter 1** (readers A, B; ocr 4). 「交付与做完之间还隔着一个人：使用它的人」 is restored (B and ocr:
  「点了头」 added an acceptance criterion and contradicted the opening case); 「动手本身以外的不少事，是在
  动手时顺带完成的」 restores the qualifier chapter 2's closing relies on (A, B); 「但如果用表的人还要自己
  去查」 (B).
- **Chapter 2** (readers A, B; ocr 1). 「一件事让它重做十遍」 drops the added 故意 (B, ocr); 「便估计一份
  材料是认真做的」 (A, B).
- **Chapter 4** (readers A, B; ocr 3). 「派不上用场」 (A, B, ocr); 「被甲类的占比掩盖了」 (B); 「就先不要
  动手」 (B); 「调查可以无休无止」 (A).
- **Chapter 5** (reader B; ocr 2). 「换一份数据，情形也一样。」 joins the fragment to the sentence after it
  (ocr); 「记录记载的是哪段日子」 and 「后果小、随时可以改正、后面也不以它为基础的」 restore the written
  forms (B).
- **Chapter 7** (reader B). 「也要防备同一类问题」 and 「读者仅凭这一句能否采取行动？」 (B).
- Chapters 6 and 8: no finding.

After these answers the fact-pillar script reports no difference in six chapters; chapter 1 reports only the
named removals: the ordinal labels 「其一」「其二」「其三」 and 「第一项」「第二项」「第三项」 are gone (the
items are named again — 表本身, 说明, 检查), 「第三层」 became 「三层里」, and the quoted term “别人可以依靠”
appears twice (in the definition and again when the third layer is named). Every table, figure, the sample
commissions, the recorded message and the chapter headers are byte-identical to `46e406f`.

The rebuilt edition is 212 pages, as at `46e406f`, and every chapter keeps its first page; the page ledger
(`ledger.txt`) and diagnostics (`diagnostics.txt`) report no layout rule. The sentence and paragraph
figures before and after are in `figures-before.txt` and `figures-after.txt`: mean sentence length falls in
every file (chapter 6 from 40.7 to 34.3), and the share of sentences over sixty characters falls in six of
the seven (chapter 6 from 16.3% to 6.9%).
