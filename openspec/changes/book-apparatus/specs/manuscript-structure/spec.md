## ADDED Requirements

### Requirement: Running heads name the chapter

The edition SHALL head each page from the first chapter on with the label that the contents give the chapter,
practice, appendix or closing section the page belongs to, and with its title.

#### Scenario: A page is headed

- **WHEN** the book is built
- **THEN** each page from the first chapter on carries in its running head the label and title of the last chapter,
  practice, appendix or closing section that opens at or before it, and a check fails and names the page whose head
  reads otherwise.

### Requirement: Tables numbered in reading order

The edition SHALL number every table through the book in reading order and SHALL set the number and a title centred
above the table's top line. Where a table continues on the next page, the edition SHALL repeat its header under
「表 N（续）」, and a reference to a table SHALL print its number from the table and, when the table stands in another
chapter, practice or appendix, that place.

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
of those marks in the same compile, and whose order is taken from sort keys declared once.

#### Scenario: A marked passage moves

- **WHEN** an edit moves a marked passage to another page
- **THEN** the index gives the new page without an edit at the index.

#### Scenario: A mark and the keys disagree

- **WHEN** a mark names an entry that has no declared sort key, or a declared key has no mark
- **THEN** the build fails and names the entry.
