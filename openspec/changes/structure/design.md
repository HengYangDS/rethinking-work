## Context

The committee's suggestions 3 and 5 (report of 2026-11-30, `build/evidence/expert-committee-20261130/report.md`). The
whole Change was first built as a trial on scratch exports of the first batch's lane and re-keyed to each of its
heads; on the first batch's final text it compiles without a warning at 192 pages
(`build/evidence/committee-structure/README.md`). The lead-in rule that lets this layout settle landed before it
(Change `lead-in-settles`).

## Goals / Non-Goals

**Goals**

- A reader who closes chapter 3 can say the four conditions by name and see, in one figure, which part of the
  definition of work and which fact each comes from.
- No chapter ends on a page of five or six lines where concise rewriting can fold it.
- A reader attempts a question before seeing its answer, and finds the answer from the question.

**Non-Goals**

- No change to what the conditions say, to the criteria, or to any exercise's data, command or expected result.
- No new exercise and no new section; those belong to later Changes.
- Pages 23, 171 and 189 are not folded: later additions land there.

## Decisions

1. **The names are 分寸 and 着落.** Three readers of different roles named the two conditions independently, read each
   other's choices and a typeset draft, and accepted this pair in three rounds
   (`build/evidence/committee-structure/naming/`). 分寸 is the fitting limit of what one says or does and cuts both
   ways; 着落 is the opposite of the book's own word for the failure, 悬空, and carries both a source to rely on and a
   person who answers. The author accepted the pair on 2026-12-01.
2. **One figure carries the derivation.** `diagrams/derivation.typ` has four rows: the part of the definition, the
   fact on the arrow, the condition, the criterion. It takes the place of the four-item list, so chapter 3 keeps its
   six pages. The four conditions also stand as the first row of the quick reference's checklist table, where a rule
   file can copy them.
3. **Pages are folded by concise rewriting, not by tighter setting.** The owner's choice of 2026-11-22 holds: a
   chapter gives up a page only when its last page folds, and the saving comes from sentences that say the same in
   fewer words (`fold/`). Leading, margins and the least parts of split blocks are unchanged.
4. **Answers stand at the chapter's end.** Each exercise chapter closes with a section 参考答案. A question is numbered
   within its chapter by the layout; its answer reads the number from the question's label, and each links to the
   other. The pairing lives in the two helpers `question` and `answer` of `publication/layout/style.typ`: an answer
   whose question does not exist, or a question whose answer does not exist, fails the compile, as do a second
   answer to one question and an answer whose label marks something that is not a question. A specimen test holds
   these refusals (decision 7).
5. **The declared page turn retires.** Its only use was to end a page before an answer. With no user left,
   `page-turn()` and its mark are removed, the layout requirement on page feet loses its last sentence and that
   scenario, and `tests/test_layout.py` no longer asserts that some page turn is marked nor leaves such a page out of
   the check of short pages. OpenSpec refuses a MODIFIED block that drops a scenario, so the delta removes the
   requirement "Page feet without false endings" and adds it again as "No false endings at page feet", with the
   statement less its last sentence and the three other scenarios word for word. Where an extension would join: a
   later need to end a page on purpose would restore the helper, its mark and the exemption together; nothing is
   kept for it now.
6. **Two layout faults that the moved answers exposed are answered in the text.** A question whose line opened past
   the bound gains two characters before its long code span; a six-line command block that left its page short
   becomes two blocks of three lines, the second under its own lead-in.
7. **The independent review of the code is answered before the archive.** A reviewer that had not seen the change
   read the layout helpers, the tests, the figure and the spec delta. Taken: the tests' guide no longer describes
   the retired exemption; the pairing of question and answer becomes a requirement of `manuscript-structure` with
   a specimen test in `tests/test_layout.py`, since the design rested on a compile failure that nothing showed;
   `answer` refuses a label that marks no question; one function sets a question's title for both helpers; the
   comments on the helpers, on the figures' look and on the figure's column width say what the code does. The
   release edition is byte for byte the one before these edits. Declined, with reasons: `answer` does not check
   that it stands in its question's chapter or order, because its number is derived either way and a misplaced
   answer is a matter of reading, not of numbering (it would join in `answer`'s context, beside the check that is
   there); the figure's width is not computed from its longest line, because a wrapped line shows at once on the
   page, and a comment now says what the width is set to; the four facts stay written in the figure, its alt text and the
   appendix's table, because the three forms differ on purpose and no reader of one is served by the other's
   wording. Outside this Change and recorded for a later one: scenarios of the layout requirement on page feet
   that no test holds (a code block of at most six lines moves whole; a heading has room for three body lines; a
   table repeats its header and keeps each row whole). They predate this Change and only changed their name here.

## Risks / Trade-offs

- A name the readers accepted may still read oddly to someone who has not followed the discussion; the dictionary
  senses were given from memory. Mitigation: the reading of the changed passages.
- Answers at the chapter's end cost the reader a page turn or a click. The link in both directions is the mitigation.
- Folded chapters are denser. The reading of every changed passage checks that nothing a reader needs was cut.
