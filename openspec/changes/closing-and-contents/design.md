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
  page and linked to its heading; the contents stays at about 2–3 pages.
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
- **Contents length.** The report gives about 2–3 pages. The first build measures the contents' page count;
  if a single column runs past three pages, the section entries are set in two columns (or at a smaller size)
  and measured again; the ledger records both readings.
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

(To be filled after the comparison and the rewrites.)

## Review

(To be filled after the reviews.)
