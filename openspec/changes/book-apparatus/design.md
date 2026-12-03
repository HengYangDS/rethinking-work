## Context

The committee's route to the next edition (stage B2) asks for an index, table numbers and running heads that carry the
chapter number; second-half figures follow in their own Change. On `95bba2c` the edition has 195 pages, 47 tables set
by `matrix` without number or title, and Neat Book's running head, which names the chapter's title only. The page costs
were measured with placeholders, each alone on `95bba2c` (`build/evidence/committee-structure/book-apparatus/plan.md`):
a one-line title over each table adds three pages, an index of 260 entries in two columns at 9 pt three.

CY/T 170—2019 (read from the issuing administration's PDF on 2026-12-03; clauses in
`build/evidence/committee-structure/book-apparatus/cyt170-2019-clauses.txt`) asks that each table have a number and be
mentioned in the text (4.2.1.1), allows numbering through the whole text or by chapter and prefers by chapter for books
(4.2.1.2, 4.2.1.3), asks that tables be numbered as figures are (4.2.1.6), that each have a title (4.2.2.1), that the
number and title stand above the top line, preferably centred, with one character's space between them (7.2.1.1,
7.2.1.2), in type smaller or lighter than the body and heavier than the table's other parts (7.3.2), and that a table
continued on the next page repeat its header under 「表××（续）」 or 「续表」 (7.4.2.2).

## Goals / Non-Goals

**Goals:**

- A reader finds the chapter of any page from its head, any table by its number, and the page where a term, a named
  list, a tool or a practice card is explained from the index.
- Every number and page the apparatus prints is derived in the compile; none is written by hand.
- The edition stays within 200 pages.

**Non-Goals:**

- No change to the tables' rules or widths: CY/T 170—2019 7.3.1 asks for heavier frame lines than inner lines, while
  every table here uses one weight; that is a look of its own, left to a later Change.
- No new mention is written for a table that its preceding paragraph already introduces (decision 4).
- No figure is added here.

## Decisions

1. **The running head is the book's own.** A `set page(header: …)` in `publication-design` replaces Neat Book's head
   (`src/book.typ`) without editing the package; it keeps that head's size, colour and rule. The right side names the
   last chapter opening at or before the page by `chapter-label`, the label the contents use, and its title; before the
   first chapter it names the last top-level heading, as Neat Book's did (序, 目录). On `95bba2c` the new head differs
   from the old on pages 5 to 195 only by the label.
2. **Tables are numbered through the book, as figures are.** The seven figures are numbered 图 1 to 图 7 through the book;
   4.2.1.6 asks that tables follow figures, and 4.2.1.2 allows through numbering. Numbering by chapter, which 4.2.1.3
   prefers for books, would give 表 练一-2 and 表 终-1 beside 表 3-1 and renumber every figure; a book of 47 tables
   does not need it.
3. **The number and title stand over the table, and its continuation under 「表 N（续）」.** The title is a block
   kept with the table's first page, centred, in the sans face, bold, at the table's size, as the sample boxes' titles
   are; it stands two units under the text above and one and a half over the top line. The table's header begins with
   a row that spans every column and has no rule above it: empty on the table's first page, it reads 「表 N（续）」 on
   every later page, because Typst evaluates a repeated header on each page it is set on
   (`committee-structure/book-apparatus/lane/spec-header-repeat-measured.typ`). A title set as the header's first row
   instead was measured at 205 pages: it enters the measure that decides whether a table moves whole or continues.
   `matrix` takes the title as an argument and refuses a table without one; the number is a counter stepped in reading
   order. A table that the text cites from elsewhere carries a label, and the citation (`tabref`) prints 「表 N」 from
   it; a pointer to a row passes the row's name and prints 「表 N 中“名”一行」, and the compile fails when no cell of
   the table reads that name, or that name with a bracketed gloss after it. The book-prose rule that a row pointer
   write 「表中」 sees only the text after a call's closing bracket, so a row named by `tabref` passes it by printing the
   whole phrase itself; on the lane the check found 「歧义先问」 standing for the row 「歧义先问（丙组、丁组）」.
4. **Mentions.** Each table follows the paragraph that introduces it, which the layout keeps with it; those paragraphs
   stay as they are (「下表……」, 「……如下：」). The fifteen places that cite a table at a distance, by its chapter and
   「那张表」, 「表中“…”一行」 or 「的依据表」, cite it by its number instead, so the reader can find it.
5. **The index is taken from marks.** A mark in the text names an entry at the passage that explains it; the index
   collects the marks, prints each entry once with the pages of its marks, and orders the entries by sort keys declared
   once beside it (Hanyu Pinyin for a Chinese entry, the name for a Latin one), grouped by initial letter. A mark whose
   entry has no key, or a key without a mark, fails the build. Its entries are the terms that the quick reference's
   glossary lists, the named lists the book uses (the four conditions of a result, the five questions, the five roles,
   the layers of the system), the tools that the tool map lists, and the sixteen practice cards. It stands after the
   appendices with the label 「索」 under the head 「索引」, as the closing sections stand under 「终」 and 「记」, and its
   pages carry its own running head.
6. **Pages.** The placeholder measure of the titles (+3 pages) set its line with no space above it, so it understated
   the cost. Measured on the lane: titles two units under the text and one and a half over the table give 200 pages;
   with one unit under the title, 200; with three units over it, 201; at a paragraph step, 205
   (`committee-structure/book-apparatus/lane/tables-3*.pdf`). Column shares that wrap fewer lines in tables 27, 32 and
   34 bring it to 199, and clear a header that left 「具」 alone on a line. Where the sum with the index passes 200,
   chapters are shortened by concise rewriting before any leading is changed.

## Risks / Trade-offs

- Every page's head changes, so every page is looked at (task 4.2).
- The titles and the index are new text in the book; they are read and reviewed as the book's text is, which spends
  from the edition's model budget.
- A table's title row adds height to its header. A table that moved to the next page whole may now continue, or the
  reverse; the layout's rules on split tables hold either way and are checked on the head.
