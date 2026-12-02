## Context

The three rules are recorded in the reviewer's findings for Change `tool-chapters`
(`build/evidence/reader-run-next-edition/review-tool-chapters/FINDINGS-commands.md`, "Rules the readers agreed that
reach beyond these passages"), with the sheets on which each was settled. The Skill's own text says where a rule
belongs: practice that a reader must judge in `references/`, and a decidable form that recurs in the book's Vale
style, "not only here".

## Goals / Non-Goals

**Goals:**

- An editor or a reader who works from the Skill meets the three rules before writing, in the words the readers
  agreed.
- The one rule a pattern can decide is held by the gate that already reads the book's prose.
- The book's notes meet the rules the Change writes, so that the rule and the text it governs land together.

**Non-Goals:**

- No new gate, test file or Skill. The book's text changes only where the third rule, as its readers answered it,
  finds a note that does not meet it (decision 7).
- No rule beyond the three. A fourth candidate from the review of `part-six` (the book writes 他 for a person) is
  not taken here: its readers have not stated it as a rule.

## Decisions

1. **The rules stand in `references/composition.md`, under composition.** Each governs how a passage is built, not
   a name (`terms.md`) or a translated form (`translated-forms.md`), and that file already holds the nearest
   neighbour, the rule on quoting a heading as 「“…”一节」. The Skill's workflow already sends its reader to the
   whole file, so no step is added.
2. **The closing rule keeps the subject the readers agreed: a chapter's closing.** An earlier draft narrowed it to
   「a tool chapter's closing」, which would have left seven closings of the agreed shape (`tools.typ:278`,
   `memory.typ:137`, `evaluate.typ:107`, `orchestrate.typ:178`, `run.typ:207`, `diagnose.typ:122`,
   `walkthrough.typ:133`) outside it and made the proposal's 「the landed text follows all three rules」 false (two
   chapters read in the same review, `boundaries.typ` and `context.typ`, close otherwise). The rule reaches every
   chapter; it does not say every chapter has such a closing, and the two that close otherwise are not faults of the
   text the readers settled. `walkthrough.typ:133` names the two things its points rest on, 「模型和宿主会换」; the
   readers had it before them when they agreed the rule (`review-tool-chapters/sheet-round1.md` item 6) and kept
   it, so the rule names that form beside one kind's name.
3. **The pointer's form is also a Vale rule.** It recurred: two forms stood side by side in chapters 12 and 13 and
   took the readers three turns to settle. Vale reads the label in a reference call as a tag and starts the text at
   the call's closing bracket, so the rule matches from that bracket: an optional 的 or 中, one or more quoted
   names, then a count of rows from 一行 to 五行, or 几行. With 「表中」 between the bracket and the quotation it does not match. The landed
   book gives no alert. A pointer written without a reference call is not seen; the rule on derived chapter
   references already refuses a hand-written 「附录 D」. Because the pattern starts at any `)` that closes before the quotation, a sentence with any
   parenthesised call there is read as a pointer; none exists in the book, and such a sentence can be recast.
4. **The closing and the shortened output stay with the reader.** Whether a chapter rests on one kind of tool, and
   whether a block prints the whole of an output, cannot be told from the words. A check that every tool chapter
   ends on a sentence of one shape would pin prose, which the repository's tests do not do.
5. **The shortened-output rule keeps the agreed words, and two questions go to its readers.** (Superseded by decision 7.) The findings say
   「declared before the block」; the agreed text places the note before the block at seven places and in the first
   sentence after it at three (`tools.typ:97`, `context.typ:90`, `:102`, `diagnose.typ:12`, `:29`, `run.typ:163`,
   `:189` before; `evaluate.typ:70`, `:84`, `orchestrate.typ:149` after). The rule as written says 「is declared as
   shortened」 and fixes neither the side nor anything beyond 「输出有删节」: an earlier draft's 「with what was kept or
   which line to read」 and 「a block printed whole says nothing」 are dropped, because the agreed words do not carry
   them and the book's bare 「（输出有删节）」 at `run.typ:163` and `:189` would fail the first. Two questions go to this
   Change's readers, and the rule changes only on their answer: whether the note may stand beside the block, when it
   does the three places after it change to before; and whether the note should also say what was kept, when the
   ten places gain it.
6. **The requirement is added, not folded into an existing one.** "Book prose keeps its decided wording" speaks of
   replaced words and punctuation; a pointer's form is neither, and a MODIFIED requirement would have to restate
   that requirement's four scenarios to add one.
7. **The readers' answers to decision 5 make the rule.** The unseen readers M1 and M2 of Change `leaders` answered
   both questions over the book's 21 places (`build/evidence/committee-structure/prose-rules/review/readers-answers-d5.md`):
   the note stands before the block, or in a bracket in the command's lead-in where the output follows its command
   directly; after the block only where nothing stands between and the block marks its cuts with 「…」; 「有删节」
   suffices where every cut is marked, and a block cut by whole lines without a mark says what was kept. The rule takes
   these words, and the book changes at six places, each 「what was kept」 read from that block's run record:
   `run.typ` (two notes), `diagnose.typ` (two), `context.typ` (the colon now introduces the command), `shared.typ`
   (「路径有删节」, the only cut in the notice being its path). The point left to readers, whether a sentence after an
   unmarked block that says which line to read is enough (M2) or the note moves before the block (M1), was settled on
   2026-12-03 by two unseen readers who stood in for M1 and M2, whom the reviewing session could no longer reach
   (`build/evidence/committee-structure/prose-rules/a3/readers-exchange.md`); what M1 and M2 would have said is not
   known. Both read the block as the whole output and wanted the note before it, so the rule keeps no after-the-block
   clause and names a third place, a sentence of its own between the command and the block. `evaluate.typ:70` now
   reads 「输出有删节，关键的是下面这两行：」 there, and its last sentence, which read as if the printed command carried
   `--repeat 2`, becomes an option (T1's proposal in round 3 of `exercises`). `orchestrate.typ`'s Hermes block, the
   book's other note after its block, takes the same place, and its note names the two groups that the block's own
   run shows dropped (`agent-practice/editors/D-runs/logs/kanban/03-book-exp.txt`, card t_089d6919). `evaluate.typ:84`'s note had left the book
   with Change `exercises`.
8. **The independent review of `883b4ea` is answered in the rule, the gate and this design.** An unseen reviewer
   read the whole change (`build/evidence/committee-structure/prose-rules/code-review/report-1-883b4ea.md`): no
   must-fix point and six should-fix points. `run.typ:189`'s note now names the two lines it drops after the failed
   run's exit code (`handson18/03.txt`); decision 2 cites `evaluate.typ:107` and says why the closing rule names
   「模型和宿主」; the Vale rule counts 一 to 五 and 几 rows, drops a prefix that changed no match, and its cases cover
   the 中 form and a `link: false` call with 表中; the risks below name what the pattern cannot see. The reviewer did
   not build the book; the scratch build of `0279b68` has 195 pages.

## Risks / Trade-offs

- The Vale rule keys on the shape of a closing bracket followed by a quoted name and a count of rows; a sentence
  that quotes something else directly after a reference, or after a half-width parenthesis in prose, and ends in
  「一行」 would be refused (「（……）中“X”一行代码」). None exists in the book or the practice pack's Markdown; such a
  sentence can be recast. A reference call always ends in a half-width bracket, so a full-width 「）」 is not a
  pointer's end.
- What the pattern cannot see stays the editing rule: a pointer with no reference call before it, a space after
  the call, a name over thirty characters (the longest the book points to has twenty-one), and 「这一行」.
- The rule covers every reference call, not only those to the appendix on conditions, because Vale does not see
  the label. A row of any appendix's table is pointed to in the same form, so the wider reach is the rule's intent.
