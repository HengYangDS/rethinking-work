# Design: rewrite the next five chapters for a human voice

## Context

See [proposal.md](proposal.md). The committee's report, the verifier's corrections and the 1.0.6 page text are
at `build/evidence/deai-20261225/`; the rules the rewrite follows are `.agents/skills/book-chinese-prose/`
(`references/composition.md` after Change `deai-prose`, head `f1446dfb`), and the pilot's decisions and
answers are in `openspec/changes/archive/2026-12-25-pilot-chapters/design.md`. The baseline of this lane is
`dev` at `54e8ccb7`: 211 pages; chapter 10 on pages 50–57, chapter 12 on 67–76, chapter 13 on 77–86, chapter
20 on 127–134, chapter 27 on 163–168 (`build/evidence/pilot-chapters/round3-ledger.txt`).

## Goals / Non-Goals

**Goals:**

- Every paragraph of the five chapters reads as written by one person for colleagues: one assertion to a
  sentence, the doer as the subject, a paragraph that opens on what the reader needs and stops on the fact.
- Each chapter opens and closes in a way that differs from its neighbours.
- The facts, numbers, commands, quoted words, limits, owners and references are the same after the rewrite.

**Non-Goals:**

- Merging or renaming chapters, parts or terms; moving 「上手」; narrowing the type area; changing the
  running head, the index or the part pages (a separate Change for reading experience).
- A new gate or threshold. The sentence and paragraph figures are measured before and after and read as
  evidence; no script refuses a chapter on them.
- Inventing a name, an hour, a quotation or an event.
- Release, tag, `main` or any paid run.

## Decisions

- **The whole chapter is rewritten, not the passages the committee quoted.** The same reading as the pilot:
  a passage left untouched keeps the template the rules no longer ask for.
- **The fact pillars are checked by a script and by a reader.** The pilot's scripts (`fact-pillars.py`,
  `blocks.py`, `prose-figures.py`, `extended-figures.py` in `build/evidence/pilot-chapters/`) are rerun on the
  five files against `54e8ccb7`. The multiset comparison of digits and number words, Latin identifiers,
  quoted strings, every Typst call and label, and index marks is a preliminary check; the independent reading
  compares each claim with its subject, value, unit, conditions and owner. A difference the script reports is
  either a defect or a deliberate removal of a repeated statement, which this design names.
- **Commands, prompts, output and hands-on steps keep their exact form.** The pilot rewrote chapter 11's
  hands-on prose and kept every command, prompt and printed output. Here the same holds for chapters 10, 12,
  13, 20 and 27, which carry more code blocks: the prose around a block is rewritten; the block is not.
- **Opening and closing kinds, against the neighbours.**
  - Chapter 10 keeps its action lead for a first session and its opening on the previous chapter's export
    function; chapter 9 before it opens on a case and closes on a principle, and chapter 11 after it opens on
    a scene and closes by returning to the session record. The chapter keeps its closing on the three things
    the reader does by hand, restated as what they are rather than as a list.
  - Chapter 12 opens on the copy-and-paste routine before tools, and its closing on three parallel clauses
    is replaced by a closing that names what the reader can do after the chapter: confirm a tool works in the
    host it runs in, and check a format against the returned result. Chapter 11 before it closes on the
    record; chapter 13 after it closes on who enforces a boundary.
  - Chapter 13 keeps its opening on a failed authentication and its closing on who enforces a boundary, as
    two concrete checks.
  - Chapter 20 keeps its opening on the report read by three agents, and its closing on what the newer
    boards and gateways do not change, folded into a sentence and a half rather than three parallel clauses.
  - Chapter 27 keeps its opening on the five people and the one convention and its closing on the shared
    environment as a fact the session record shows.
- **What the rewrite removes by name.**
  - Road maps and paragraphs that announce what a section will do (「这一章讲……」「下文……」), where a short
    pointer to a section is not needed.
  - 「称为」 as the way conditions are named.
  - Paragraphs that open or close by stamping a judgment of fifteen characters or fewer, where it only
    labels what the paragraph says.
  - Sentences that restate the previous one, and closings that restate the chapter's points.
- **Sentences.** A colon that opens a list and semicolons between its items stay where the reader must hold
  the items side by side (tables, three circles, the four ways); elsewhere a chain becomes two or three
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
- [A good passage is flattened] → the committee's calibration passages keep their form; chapters 10, 12 and
  20 contain recorded lines (the approval prompt, the scanner result, the board output) that stay quoted.
- [The page count grows past the ceiling] → the ledger is taken after the batch; the ceiling is 256 pages
  and the baseline 211.
- [A command is altered by a prose edit] → `blocks.py` compares every code block and output block byte for
  byte against `54e8ccb7`.
- [The reading finds a point that needs the rules changed] → the rule is changed in the Skill first, then
  the passage; the rules own the standard, the passage follows.

## Review

Pending: one independent review (ocr) and the readings of the five chapters are answered here.
