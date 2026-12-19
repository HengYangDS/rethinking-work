## MODIFIED Requirements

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
