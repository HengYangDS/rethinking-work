# Design: closing and contents

## Context

Baseline `dev` at `420a2b2`, 213 pages (`build/evidence/deai-chapters-5/ledger.txt`). The report
`build/evidence/deai-20261225/report.md` §3.5 「收尾」 and §4 「结尾」 own the remaining tasks. The 结语 is
`book/parts/closing.typ`; its third paragraph (line 8) restates the six parts. The contents is
`#contents()` in `book/front-matter.typ`, drawn by `publication/layout/front.typ` from `<chapter-navigation>`
marks and `<part-opening>` marks; it lists the preface opening, one group per part, and the chapters of the
group. The rules for openings and closings are `book-chinese-prose/references/composition.md`, 「The chapter」
and 「A chapter's closing」.

## Goals / Non-Goals

**Goals:**

- The 结语 no longer restates the six parts, and the transition from its second paragraph to the four
  principles reads on.
- The contents lists each chapter's level-2 sections under its chapter entry, in reading order, each with its
  page and linked to its heading. The report gives about 2–3 pages; the built contents takes 4 pages (3–6) in
  two columns at 8.5pt, and the goal is relaxed to 4 pages: a third page would need a section size below
  8.5pt, and page 6 is about half full.
- Every chapter's opening kind and closing kind is compared across the book, and the rules hold: no kind is
  used in two consecutive chapters; no more than a third of the chapters close on a restatement or a maxim;
  no more than a third of the lead lines end on a question mark.
- After the last edit the whole book is read aloud in 30-page parts, sentence by sentence, for 达; every
  finding is settled.
- The edition stays at or below 256 pages.

**Non-Goals:**

- Rewriting chapters the comparison does not flag; renaming chapters, parts or sections; changing the four
  reading paths, the index, the tables or the figures; release, tag, `main` or a paid run.

## Decisions

- **The deleted paragraph.** The third paragraph of the 结语, 「书分六部，各答一问。…」, is the report's
  「六部复述」. It is deleted whole; the paragraph before it ends on 「最后这一项，谁也没法代他取得。」 and the
  paragraph after it opens 「书中的回答用到的四条道理……」, which still stands after it. No other paragraph of
  the 结语 or the 后记 is edited.
- **Sections under a chapter.** `contents()` reads a chapter's sections as the level-2 headings after the
  chapter's level-1 heading and before the next chapter's level-1 heading; each entry shows the heading's
  plain text (`plain-text`) and the heading's page, linked to the heading. The entry is indented under the
  chapter entry, with the page number flush right, as the chapter entry is. The preface entry, the part
  groups and the chapter entries keep their form.
- **Contents length.** The report gives about 2–3 pages. A single column with the section entries ran past
  three pages, so the section entries are set in two columns (`contents-columns = 2`, gutter 4 * space) at
  8.5pt (`type-size.contents-section`); the built contents takes pages 3–6, four pages, with the reading paths
  on page 7, and the edition is 217 pages (`build/evidence/closing-and-contents/ledger.txt`).
- **The comparison table.** A script lists the 31 chapters and 4 practices in reading order with the opening
  first sentence and the closing paragraph; the editor gives each an opening kind and a closing kind from the
  rules' list (opening: a document, a failure, a quoted line, a table of numbers, a judgment; closing: an
  action, a record, a run's output, a person's situation, a question left to the reader, a restatement or a
  maxim) and the table is saved under `build/evidence/closing-and-contents/kinds.md`. Where a kind is used
  in two consecutive chapters, or more than a third of the chapters close on a restatement or a maxim, the
  later paragraph of the pair is rewritten.
- **Rewriting a flagged paragraph.** The rewrite follows the deai batches: it changes only the opening or
  closing paragraph; facts, numbers, quoted words, limits and references stay as they were; the prose gate
  and the fact-pillar script pass on the file.
- **The cold read.** After the last edit the book is split into 30-page parts; one reader per part reads it
  aloud, sentence by sentence, for 达 only (a sentence a reader stumbles on, a sentence read twice, an
  awkward turn) and stops at every finding; the findings are settled in this design; a fresh reader then
  reads the changed passages.
- **The tests stay the judge.** `tests/test_publication.py` checks the contents' entries as a positive
  contract: the preface opener, then for each chapter its entry followed by its sections' entries, in
  reading order, each linking to the page it names; `just diagnostics` and the tests must pass on the lane's
  head.

## Risks / Trade-offs

- [The contents grows the edition past the ceiling] → the ledger is taken after each build; the ceiling is
  256 pages and the baseline 213.
- [A section entry breaks the contents' page fit] → the contents is measured after the build; the section
  entries are set smaller or in two columns if it runs past three pages.
- [The deleted paragraph leaves a gap] → the 结语 is read whole after the deletion.
- [A rewritten opening or closing changes a fact] → the fact-pillar script compares the old and new text;
  the reader reads the changed paragraph against the old.

## Settled wordings

- 8 取舍 opens: 「同一款工具，用的人不同，要做的事也不同，值不值得就不同。」 The two trials follow as before.
- 23 评测 opens: 「问题一稿比一稿少：二十二组、十八组、十三组。一份数据源评估报告先后改了三稿，每一稿都请
  一个智能体对照原始记录核对事实，看上去起草的做法在改进。」 The recount follows in its own paragraph.
- 26 谁来做，谁负责 opens on the manual's rule: 「值班手册里有一条：上游数据确实没有到达时，不要把失败的任务
  标记为成功，否则下游会在缺少这份数据的情况下照常运行。」 The alarm scenario, with 「设想」, follows as one
  paragraph.
- 30 共用的环境 opens on the request and its two outcomes: 「“空值补成零吧。”同一句话交给五个人的智能体，处理
  却分成了两种：两个人连同测试命令一起交出，智能体指出这样做与测试中的约定相抵触，没有照办；另外三个人
  没有测试可附，智能体照办了。五个人用的是同样的宿主和模型。」 The second paragraph opens 「设想一个五人的数据
  团队……」 as before.
- 33 带领 opens: 「一次以放手为目标的调整，没有达到预期。设想一位带领团队的人改变了做法：分派的工作更成
  体系，也要求大家走出熟悉的范围；对过程的细节少加干预，更多地看结果。」
- 6 建一个够用的模型 closes: 「遇到这样的模型，放下它，换一个能预测、也能被数据推翻的模型。」
- The comparison table and the counts are `build/evidence/closing-and-contents/kinds.md`.

## Cold read

Seven readers, one per 30-page part of the 217-page edition at `3e9f8de`, read the book aloud for 达 only; the
reports are `build/evidence/closing-and-contents/cold-{1-30,31-60,61-90,91-120,121-150,151-180,181-217}.md`.
The 121–150 part was read again on the build that followed the wording fixes.

- A findings (1): 21 「五问」 used before it is defined — fixed in `book/manuscript.typ` (「五个问题」).
- B findings (44): fixed, one per sentence, without changing a fact, number or limit:
  p2, 9, 10, 30 (×2); 31, 36 (×2), 41, 48, 50, 53, 56, 59; 63, 65, 68, 72, 78; 95, 100 (×2), 102, 105,
  106, 111, 120; 121, 122, 126, 138, 139, 140, 147; 151, 174, 179; 182 (×2), 183, 192, 193, 198, 211.
- C findings (49): reviewed and left unchanged; each is understandable as written, and the suggested wording is
  a matter of taste (p7, 9, 15–16, 16, 17, 18, 24, 27; 34, 37, 38, 48, 58; 75, 77, 79 (×2), 81, 82, 84; 91,
  93, 105, 108, 119; 128, 131, 135, 142; 158, 168, 174, 175, 178, 179; 181 (×2), 183 (×2), 188, 191, 194,
  199 (×2), 202, 206 (×3), 209).
- The changed passages were read by a fresh reader at `5fb5bfb`
  (`build/evidence/closing-and-contents/reader-fresh.md`): 12 points, one of them a block finding (the preface
  lost the 智能体 chapter from the list of chapters with 上手) and one a reread; all fixed in `bf91cae`, and
  four of the six passages were reworded again (the shared team's people are 「两个人」「另外三个人」; 带领
  restores 「改变了做法」; the 评测 parenthetical no longer repeats 「不调用模型」; the model's closing drops
  「先」). A second fresh reader read the delta `bf91cae..e98120c` and reported two C points (a sentence over
  sixty characters in `work.typ` and the 「量和额里」 of `model.typ`); both are fixed in the next commit. The
  final edition is built and its ledger and diagnostics are `build/evidence/closing-and-contents/ledger.txt`
  and `diagnostics.txt`.

## Review

Independent reviews by ocr of the whole change (`420a2b2..HEAD`), one after each round of fixes; every point is
settled in the next commit, none declined. The reports are in `build/evidence/closing-and-contents/`.

- Round 1 (`ocr-review-1.json`, `420a2b2..bf91cae`): 38 files, 11 points (3 medium, 8 low). Settled: the design's
  settled wordings matched the final prose; the preface listed the chapters with a 上手 section; the model's
  sentence had its predicate; two 顿号 joins became commas; two wording losses were restored; the design counts
  and the task ticks were corrected.
- Round 2 (`ocr-review-2.json`, `420a2b2..e98120c`): 31 of 38 files completed, 6 points (1 medium, 5 low).
  Settled: the design's contents decision states the final layout and length; 「若……才……」 became 「再查」;
  「按它」 became 「拿这类记录」; 「放到下一步」 became 「留到下一步再做」; the inline parenthesis took 「；」;
  the proposal's `reviews.toml` claim is met by the record entries of this Change.
- Round 3 (`ocr-review-3.json`, `420a2b2..e83979d`): 33 of 38 files completed, 8 points (5 medium, 3 low).
  Settled: the manual's rule keeps 「直接」; the model's residual check is back under the third cause as the
  original had it; the contents guard handles a missing chapter mark without adding to none; 「这种错误」 became
  「要查的那种错误」; the 带领 clause takes a comma; the design records the contents goal relaxed to four pages
  with its reason; 3.3 is ticked with the record entries.
- Round 4 (`ocr-review-4.json`, `420a2b2..dd44629`, targeted at the 10 files changed since round 3 or timed
  out there): 8 completed, 1 point (low) — the preface's 智能体 modifier covered the later part groups; each
  group now names its part (`#partref("交出去以后")`, `#partref("一群人")`). Four files timed out on the LLM
  request.
- Round 5 (`ocr-review-5.json`, `420a2b2..a265a48`, targeted at the preface and the four files that timed out):
  7 items, complete, 0 findings. The other 33 files are unchanged since their completed review in round 3 or 4.

The changed passages were also read by readers who did not write them: two readers of the six rewritten
openings/closings (`reader-a.md`, `reader-b.md`, 17 points) fixed in `5fb5bfb`; a fresh reader of the 45 reworded
sentences (`reader-fresh.md`, 12 points) fixed in `bf91cae`; a fresh reader of the delta `bf91cae..e98120c`
(2 C points) fixed in `e83979d`. All settled, none declined.
