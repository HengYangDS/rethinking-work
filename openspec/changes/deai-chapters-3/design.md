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
    own revision that still failed, and closes on the two ways a review is misused; the closing is two
    sentences, not a list.
  - Chapter 26 keeps its opening on the handover document of twenty projects, and closes on what must be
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
  interface output of `ocr delegate`, the difftastic diff, the note samples) stay quoted.
- [The page count grows past the ceiling] → the ledger is taken after the batch; the ceiling is 256 pages
  and the baseline 212.
- [A command is altered by a prose edit] → `blocks.py` compares every code block and output block byte for
  byte against `e09f86c`.
- [The reading finds a point that needs the rules changed] → the rule is changed in the Skill first, then
  the passage; the rules own the standard, the passage follows.

## Review

To be recorded after the readers and the independent review have read the change.
