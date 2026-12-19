# manuscript-structure Specification

## Purpose

Give each kind of publication input one editable owner, keep reproducible generated output out of tracked source, and derive the book's parts, numbering and references from the one declared reading order.

## Requirements

### Requirement: Cohesive publication inputs

The publication SHALL maintain one editable owner for manuscript meaning, edition identity, presentation, diagram sources, synthetic exercises and reader references. Reproducible generated output SHALL stay outside tracked source unless another capability requires a tracked copy and checks it against its editable source.

#### Scenario: Editor follows a figure

- **WHEN** an editor selects a figure in the manuscript
- **THEN** its editable source is discoverable, and the figure is drawn from it in the same compile as the book, with the book's fonts and the layout's colours, without a browser.

#### Scenario: A figure is set in the column

- **WHEN** the book is built
- **THEN** each figure and its caption stand centred in the text column, each figure no wider than the text block, and a check fails and names the figure that does not.

#### Scenario: A reader starts the exercises

- **WHEN** a reader opens the practice pack
- **THEN** the companion appendix is the one index of the exercises, and the pack holds no second copy of an exercise or its answer.

#### Scenario: A chapter joins a part

- **WHEN** a chapter is added to a part or moved between parts
- **THEN** only the parts declared in `book/manuscript.typ` change, and the chapter heads, the contents and the checks follow them, apart from a relative reference (上一章, 下一章) that the move leaves pointing elsewhere, which a check names.

### Requirement: Chapter references are derived

The manuscript SHALL take each chapter's, practice's and appendix's number, counted within its kind, and each part's number from the reading order that `book/manuscript.typ` declares, SHALL derive every reference to a chapter, a practice, an appendix or a part by its number from that order, and SHALL point each relative reference, 上一章 or 下一章, 上一部 or 下一部, at the chapter or part just before or after the one it stands in.

#### Scenario: A chapter is renumbered

- **WHEN** a chapter or a part is inserted, removed or moved in the reading order
- **THEN** every number and every reference by number reads the new order without an edit at the chapter, the part or the reference.

#### Scenario: A reference is written by hand

- **WHEN** a change writes 「第X章」, 「第X部」, 「练X」 or 「附录 X」 in the manuscript's prose outside a quotation of someone's words
- **THEN** a check fails and names the file and the line.

#### Scenario: A relative reference points elsewhere

- **WHEN** 上一章 or 下一章 names a chapter other than the chapter just before or after it in the reading order, counting only openings of the chapter kind, or names none
- **THEN** a check fails and names the file, the reference and, for a linked reference, the chapter it should name.

#### Scenario: A relative part reference points elsewhere

- **WHEN** 上一部 or 下一部 names a part that is not adjacent in the reading order, or names none
- **THEN** the build or a check fails and names the reference.

### Requirement: Practice questions pair with their answers

The manuscript SHALL number each practice question within its chapter, SHALL take an answer's number from the question it names, and SHALL link each to the other. The build SHALL fail when a question has no answer, when an answer names no question or something that is not a question, and when two answers name one question.

#### Scenario: A question is added or moved

- **WHEN** a practice question is inserted, removed or moved within its chapter
- **THEN** every later question and each answer read the new numbers without an edit at an answer.

#### Scenario: A partner is missing

- **WHEN** a question has no answer, or an answer names a label that no question carries
- **THEN** the build fails and names the label.

#### Scenario: Two answers name one question

- **WHEN** a second answer names a question that already has one
- **THEN** the build fails and names the label.

### Requirement: Running heads name the chapter

The edition SHALL head each page from the first part's title page on with the label that the contents give the chapter,
practice, appendix or closing section the page belongs to, and with its title. A numbered part's title page SHALL be
headed with the part's number and name instead, and the colophon page, which belongs to no chapter, with the book's
title alone.

#### Scenario: A page is headed

- **WHEN** the book is built
- **THEN** each page from the first part's title page on carries in its running head the book's title and the label and title of
  the last chapter, practice, appendix or closing section that opens at or before it, a part's title page carries the
  part's number and name in their place, the colophon page carries the book's title alone, and a check fails and
  names the page whose head reads otherwise.

### Requirement: Tables numbered in reading order

The edition SHALL number every table through the book in reading order and SHALL set the number and a title centred
above the table's top line. Where a table continues on the next page, the edition SHALL repeat its header under
「表 N（续）」, and a reference to a table SHALL print its number from the table and, when the table stands in another
chapter, practice or appendix, that place, unless the sentence names that place itself and the reference is written
without it.

#### Scenario: A table is added or moved

- **WHEN** a table is inserted, removed or moved in the reading order
- **THEN** every table's number, and the number and place in every reference to a table, follow the new order without
  an edit at a table or a reference, and the build fails and names the table when a table has no title.

#### Scenario: A table continues on the next page

- **WHEN** a numbered table is split across pages
- **THEN** its number and title stand above it on its first page only, and its header on each later page stands under
  「表 N（续）」 with the same number.

### Requirement: An index taken from marks

The edition SHALL close with an index whose entries are taken from marks in the text, whose page numbers are the pages
of those marks in the same compile, and whose order is taken from sort keys declared once. The build SHALL fail when a
mark names an entry that has no declared sort key, when a declared key has no mark, or when a subentry mark's parent
entry has no declared key.

#### Scenario: A marked passage moves

- **WHEN** an edit moves a marked passage to another page
- **THEN** the index gives the new page without an edit at the index.

#### Scenario: A mark and the keys disagree

- **WHEN** a mark names an entry that has no declared sort key, or a declared key has no mark
- **THEN** the build fails and names the entry.

#### Scenario: A subentry's parent entry has no key

- **WHEN** a mark names a subentry whose parent entry has no declared sort key
- **THEN** the build fails and names the parent entry.

### Requirement: Each numbered part opens on its title page

The edition SHALL open each numbered part on a page of its own that carries the part's number, its name and one
sentence saying what the part asks, with a reading hint when the part needs one, and SHALL begin the part's first
chapter on the following page. The unnumbered closing group SHALL open on no such page.

#### Scenario: A part begins

- **WHEN** the book is built
- **THEN** the page before each numbered part's first chapter carries that part's number and name and no chapter head,
  and a check fails and names the part whose title page is missing or carries a chapter head.

#### Scenario: A part is added or removed

- **WHEN** a numbered part is added to or removed from the reading order
- **THEN** every part's number and every reference to a part follow the new order, and the title-page check requires
  a title page of each numbered part without an edit at the check.

### Requirement: Checklists numbered in reading order

The edition SHALL print on each 做法清单 card one number, taken in reading order through the book, and SHALL list the
cards by name under the index's 做法清单 entry. A check SHALL fail and name the card when a card carries no number, two
cards carry one number, or the numbers do not run in reading order.

#### Scenario: A checklist is added or moved

- **WHEN** a 做法清单 card is inserted, removed or moved in the reading order
- **THEN** every later card's number reads the new order without an edit at a card, and the index lists the card by
  name.

#### Scenario: A card's number breaks the reading order

- **WHEN** a card carries no number, two cards carry one number, or a number is out of reading order
- **THEN** a check fails and names the card.
