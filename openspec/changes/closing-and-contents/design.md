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

One independent review (ocr) of the whole change, `420a2b2..bf91cae`, read 38 files and reported 11 points
(`build/evidence/closing-and-contents/ocr-review-1.json`): 3 medium and 8 low. All 11 are settled in the next
commit; none declined.

- Medium — `design.md` Settled wordings kept the pre-cold-read text of 6, 30 and 33: updated to the final
  sentences (and 8 to its final punctuation).
- Medium — `front-matter.typ` `#chapspan(<agent>, <memory>)` includes `<first>`, which has no 上手 section:
  changed to 「#chapref(<agent>)、#chapspan(<context>, <memory>)」; `agent.typ` does carry one (`== 上手`,
  line 93), so it stays.
- Medium — `model.typ` 「对第四条，仍不一致的量和额，把……」 had no predicate after 「对第四条」: reworded
  「对第四条，把仍不一致的量和额里一家的数值转成 32 位浮点数再比」.
- Low — `tasks.md` 3.2 and 3.4 were still `[ ]`: ticked.
- Low — `choice.typ` opening joined two clauses with 顿号: now 「用的人不同，要做的事也不同」.
- Low — `choice.typ` 「复原不出当时的样子」 lost the record's content and 「按它」 dangled: now 「一类被改写
  后复原不出当时的内容，按它做时点回测会出错」.
- Low — `verify.typ` 「委托要它作判断、它却没有给出判断的」 joined clauses with 顿号: now 「委托要它作判断而它
  没有给出的」.
- Low — `work.typ` 「回测要的、改版以前每一天当时的分类」 read as two objects: now 「给不了回测要的那种分类：
  改版以前每一天当时的分类」.
- Low — `practice-doing.typ` 「（推理，即……）」 repeated the term: now 「（即结论是怎么推出来的）」.
- Low — `design.md` said six passages were reworded again but listed four: now 「four of the six passages」.
- Low — `design.md` counted 52 C findings while its list held 48: the list now holds all 49, as counted.
