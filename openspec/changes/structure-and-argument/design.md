## Context

The freeze of 2026-12-06 (`build/evidence/panel-20261206/freeze.py`) gave both panels the same candidate, `6ba63ad`,
as one PDF, its paged text, the contents and the rubric. Ten first-round opinions are in
(`build/evidence/panel-20261206/panel-{1,2}/round1/`); panel 1's round 2 has five of six. The ledger that sorts their
deductions into 部级 / 论证 / 成书 / 句子, with page deltas and point estimates, is
`build/evidence/rework-20261206/ledger.md`.

The numbers that steer this Change: mean 85.7; dimension percentages 立意 87.25, 结构 82.33, 准确 87.33, 实践 86.33,
适切 86.50, 语言 86.00, 成书 83.00; 19 of 70 dimension scores at 90 or above; panel means 86.5 and 84.5; the same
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
- No change to the author's part names, to the six-property list, or to the book's register.
- No reopening of the items the ledger classes C (a recovery-and-replay section, a tool-calling question in the
  evaluation pack, a host-acquisition section, a data-egress table, and the review's social rules). They are rank
  below what this Change can pay for in 200 pages and stay in the ledger for the next edition.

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

The additions in the ledger total about fourteen pages. Seven and a half are named in the opinions and are cut first:
merged repeated examples, condensed product runs in 验收 and the two demonstrations, a tighter Appendix D table,
the practice-four answer space, the interface transcripts on pages 50 and 55 that date fastest, and the installation
passage in Appendix A. The rest is found while editing, chapter by chapter, by removing a second statement of
something the book says once elsewhere. The ceiling is a gate on every batch's build.

### 4. The index takes its entries from marks

The index keeps its one mechanism, marks in the text with declared sort keys. Twenty to thirty subject entries are
drawn from 表 43 and the sixteen checklists, the checklists get their entries, and the low-value tool entries the
target reader named are dropped. Two pages replace one, and 表 43 keeps the same entries as the index.

### 5. A colophon page

Licence, edition, revision note, font rights and the release address move from the contents page's footer to a
colophon page at the end, after the index, where a Chinese book puts them. The contents page keeps only the contents.

### 6. Checklists carry one number through the book

Every 做法清单 card carries a number 1–16 in reading order, printed in its frame, and 表 42 lists the sixteen by
number and name. This is layout and a check, not new prose.

### 7. The argument additions are written from what the book already holds

The organisation the title promises is answered on the page where the book turns from a person to a group, and again
where it turns from a group to the reader. Responsibility's split against the classic principle is stated as a
condition, not as a rule: what a criterion must satisfy before a team may hold someone to it. A goal form is a
five-line card a team can fill in. Paying by attainment is set against the evidence the book already cites on
motivation, and the two are kept as a tension the team resolves, not as a verdict. Team measures get a table that
names what each measure can and cannot see.

### 8. Practice groups state goal, time and completion

Each of the four groups opens with a line: what skill it builds, how long it takes, and what a reader can do when it is
done. Appendix A gains one closing exercise that uses a real task from the reader's own week: write a delegation with
the five questions, check the result with a checklist, write the handoff with the five fields, and hand it to a
colleague to follow from the artefacts alone.

### 9. The measurement is run by sessions that have not seen this Change

The two panels of the re-measurement are dispatched and read by sessions other than the one that edits. This Change
prepares the frozen candidate (PDF, paged text, contents, brief, sha256) and stops there.

## Risks / Trade-offs

- **The ceiling.** Fourteen pages in and fourteen out, in a 200-page book, can crowd the layout. Mitigation: the cut
  list lands first, and each batch's build is read for page count and for the layout checks before the next batch.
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
