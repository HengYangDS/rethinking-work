## Context

The freeze of 2026-12-06 (`build/evidence/panel-20261206/freeze.py`) gave both panels the same candidate, `6ba63ad`,
as one PDF, its paged text, the contents and the rubric. Twelve first-round opinions are in
(`build/evidence/panel-20261206/panel-{1,2}/round1/`), each round directory holding its six. The ledger that sorts
their deductions into 部级 / 论证 / 成书 / 句子, with page deltas and point estimates, is
`build/evidence/rework-20261206/ledger.md`.

The numbers that steer this Change: mean 85.63; dimension percentages 立意 87.29, 结构 81.11, 准确 88.06, 实践 85.83,
适切 87.08, 语言 86.11, 成书 82.92; 26 of 84 dimension scores at 90 or above; panel means 86.5 and 84.75; the same
instrument's reading of 0.2.10 was 83.17 and 83.00. The gate of 90 with a standard deviation of 2.3 is a floor
requirement: every reader must reach 88, not the mean alone.

## Goals / Non-Goals

**Goals**

- The part structure is visible to a reader who opens the book anywhere, and the five parts stand in proportion to what
  the book's claim needs.
- The apparatus a reader uses to get back into the book exists and is discoverable: index, colophon, numbered
  checklists, figures that read at print size.
- The arguments a lead would test first are present and answered: the organisation, responsibility's split, a goal
  form, motivation against pay.
- Every practice group tells a reader what it is for, how long it takes and how they know they are done.
- The book stays within 200 pages with no loss of substance.

**Non-Goals**

- No new example, case or number; where an argument needs evidence the record does not hold, it is written from
  sources the book already cites.
- No change to the six-property list or to the book's register; the author's part names stand, except part six's
  (Decision 12).
- No reopening of the items the ledger classes C. Each has its reason: a recovery-and-replay section with duty
  alerting states how to re-run a period, which is a promise this edition cannot keep in the pages left; a
  tool-calling question in the evaluation pack belongs to the pack, not the book, and the pack changes on its own
  cycle; a one-page classification of architectures needs a survey the book does not hold; a host-acquisition section
  tells a reader to buy or build, which the record does not settle; a data-egress table states a policy only the
  department can set; promoting the concurrency rule to tables, queues and external systems widens the claim beyond
  what the book tests; the review's social rules, the decision record's retrieval path, an interface's owner and a
  larger team each need their own chapter; the organisational policy for chapter 27 is the department's document, not
  the book's; the four extra practice items need the pack rebuilt; the security-code mapping exercise and the deadline
  restatement wait on the same; and table 28's identity-and-credentials row with TeamAI's per-person count waits for
  the review that will fix the count. They stay in the ledger for the next edition.

## Decisions

### 1. Parts open on pages of their own

Each numbered part gets a title page: number, name, one sentence saying what the part asks, and a reading hint naming
its place and what it presupposes. The page costs about half a page per part; the publisher's estimate of three pages
for six parts is the basis. The unnumbered back group (closing, afterword, appendices, index) gets none.

Alternative rejected: part names written as sentences. The nouns carry the author's design, and 一个人 / 一群人 is a
deliberate mirror, not an accident of naming. The sentence under the name does the work the publisher wanted.

### 2. Part three keeps its chapter order and gains a map

Part three's chapters already follow the model outward: what an agent is, the first run, context, tools, boundaries,
memory. Reordering them under the six properties would move 47 pages for a gain the map itself delivers: the part's
title page names the six properties and the chapter that answers each, and the first-run chapter, which serves as the
part's demonstration, stays second.

Catalogue material in the tools chapter that Appendix C repeats moves there. The publisher's estimate of about four
pages returned is the target; the design does not fix a count before the move is made.

### 3. Pages are cut before they are added

The lane's build measures 200 pages at this head (2026-12-08, no compiler warning), and the 215-page argument batch
before it was measured chapter by chapter to see where the fifteen pages went. The ceiling is therefore met with no
room to spare: only the work still open is counted. It adds about 3.8 pages — the three-path table 1.0, the
three-criteria table 1.0, the sample tasks in the evaluation chapter 1.0, the six-question recall 0.5 and the team
measures table 0.3 — and cuts about 5.5 to 9.5, of which one page is the advancement-level restatement now told once
and 4.5 are the named cuts not yet taken (the Appendix D table, the practice-four answer space, the two interface
transcripts and the margin of two compressions); what the sparse pages yield is not counted, since none of them was
measured to yield a page. The projection is therefore 194 to 198, about 197 if the sparse pages yield nothing, and the
chapter-by-chapter squeeze stays a reserve rather than a requirement. Two estimates were withdrawn after measurement:
the afterword already stands on one page with the appendix starting a new one, so compressing it saves nothing, and
the figure work of this batch cost no page. Every batch's build is gated at 200.

Outcome (2026-12-09): the open work landed at 200 pages without the named cuts. The evaluation tasks moved text within
their chapter and added no page, and part six kept its pages (Decision 11), so the Appendix D table and the
practice-four answer space were not cut; they stay in the ledger as the next edition's reserve.

### 4. The index takes its entries from marks

The index keeps its one mechanism, marks in the text with declared sort keys. Subject entries are drawn from 表 43
and the sixteen checklists, the checklists get their entries, and five low-value tool entries the target reader named
are dropped. The index stays one page in three columns: two columns or a second page would cost a page the ceiling
does not have (review A7). The check compares each printed entry whole, name and pages, so an entry cannot pass as
part of a longer one (带宽 inside 认知带宽).

### 5. A colophon page

Licence, edition, revision note, font rights and the release address move from the contents page's footer to a
colophon page at the end, after the index, where a Chinese book puts them. The contents page keeps only the contents.

### 6. Checklists carry one number through the book

Every 做法清单 card carries a number in reading order, printed in its frame. The number comes from a counter, so a
card moved in the text takes its new place's number, and the back matter reads the count from the same counter. The
index's 做法清单 entry lists the cards by name; review item A8 chose that entry over a list in 表 42. This is layout
and a check, not new prose.

### 7. The argument additions are written from what the book already holds

The organisation the title promises is bounded once, where the book first names it (chapter 1): the book reaches
as far as the four conditions can say, and the design above the team does not rest on it (review A13; the account
owed upwards was withdrawn, since it argued that layer). Responsibility's split against the classic principle went
with that boundary; what stands is an attribution check, putting another person in the same arrangement, and
appraisal set apart from reward as two steps (A14). A goal form is a five-line card a team can fill in. Paying by
attainment is set against the view that reward crowds out interest, stated in general terms since the book holds no
source entry for that research (A16), with the book's answer and its cost, kept as a tension the team resolves, not
as a verdict. Team measures get a table that names what each measure can and cannot see.

### 8. Practice groups state goal, time and completion

Each of the four groups opens with a line: what skill it builds, how long it takes, and what a reader can do when it is
done. Appendix A gains one closing exercise that uses a real task from the reader's own week: write a delegation with
the five questions, check the result with a checklist, write the handoff with the six items of the scheduled-run
chapter's handoff note, and hand it to a
colleague to follow from the artefacts alone.

### 9. The measurement is run by sessions that have not seen this Change

The two panels of the re-measurement are dispatched and read by sessions other than the one that edits. This Change
prepares the frozen candidate (PDF, paged text, contents, brief, sha256) and stops there.

### 10. Quotations and command output do not obey the third-person rule

The register rule asks for the objective third person. Two editors found that printed session transcripts and command
output carry the first person, and both held that this is right: the transcript is evidence, and turning it into
reported speech would cost it that standing and weaken the appendix D runs a reader can repeat. The rule is therefore
stated once, here: the third-person rule governs the book's own prose, not the quotations and command output it
prints. The reviewer of the command blocks reads them by this rule.

### 11. Part six and the closing take structure, not pages

The proposal had part six grow to 6–8 pages in two chapters and the closing to 2–3. The author decided on 2026-12-09
to take the structural half only: the closing numbers the four predecessors and sets the step the book takes beyond
them in a paragraph of its own (`9974276`). The growth is left to the next edition. No content was settled for part
six's second chapter; the form the review ledger first proposed for it, the three things the book does not answer,
runs against the book's rule of stating its positions without defensive qualification; and the book stands at its
200-page ceiling, which the paragraph split alone pushed to 201 until a one-line merge returned it. The part of
review item A3's estimated gain that rests on the added pages is given up.

### 12. Part six is named 人本身

Part six was named 人, two characters from part two's 一个人; in the contents the two entries stood a page apart and
read as one word cut short, the near-identical pair review item A1 names. The proposal answered it with pages for
part six instead of a new name, and Decision 11 gives part six no pages, so the editor renamed it under the author's
standing delegation (12-09, `ab4879d`): 人本身 is the phrase the preface already used for the part, every reference
prints 第六部, and the mirror 一个人 / 一群人 that Decision 1 keeps is untouched. The author can restore 人 with one line
in `book/manuscript.typ`.

## Risks / Trade-offs

- **The ceiling.** The book stands at 200 pages, so a batch that adds before it cuts breaks the ceiling at that batch.
  Mitigation: the cut list lands first, and each batch's build is read for page count and for the layout checks
  before the next batch.
- **Page numbers move.** Contents, index, cross-references and the running heads derive from the layout; the checks
  hold them. Any hand-written page number introduced by the rework fails a check.
- **Part three's map without reordering.** If the map reads as decoration, the structure score will not move.
  Mitigation: the map is one sentence per property and the chapter that carries it, and the part's first chapter is
  named as the demonstration.
- **The argument additions lengthen the book in the chapters a reader skims least.** Mitigation: each addition is one
  to three paragraphs, and the page returns are taken in the same chapter.

## Migration

The book's own checks hold the migration: chapter and part numbers are derived, references by number are derived,
relative references are checked, tables and figures are numbered in reading order, and the index derives from marks.
New checks are added for the two new requirements (part title pages; checklist numbering) and for the practice fields.
`publication/acceptance/reviews.toml` records the commands review and the reading of the changed passages before the
archive, and one reviewer who has not seen the Change reviews it whole.
