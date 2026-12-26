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

Pending: the readers, the ocr review and the owner's reading.
