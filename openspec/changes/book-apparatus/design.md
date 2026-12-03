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
   are; it stands two units under the text above, a lead-in or not, and one and a half over the top line. The table's
   header begins with
   a row that spans every column and has no rule above it: empty on the table's first page, it reads 「表 N（续）」 on
   every later page, because Typst evaluates a repeated header on each page it is set on
   (`committee-structure/book-apparatus/lane/spec-header-repeat-measured.typ`). The column heads are therefore the
   header's second row, and `matrix` sets them in the sans face at the head size, a rule the book's design held for the
   first row of every table. A title set as the header's first row instead was measured at 205 pages: it enters the
   measure that decides whether a table moves whole or continues. Cells are ragged but broken by the optimizing line
   breaker, under which alone the book's cost of a character alone on a last line holds there.
   `matrix` takes the title as an argument and refuses a table without one; the number is a counter stepped in reading
   order. A table that the text cites from elsewhere carries a label, and the citation (`tabref`) prints 「表 N」 from
   it; a pointer to a row passes the row's name and prints 「表 N 中“名”一行」, and the compile fails when no cell of
   the table reads that name, or that name with a bracketed gloss after it. The book-prose rule that a row pointer
   write 「表中」 sees only the text after a call's closing bracket, so a row named by `tabref` passes it by printing the
   whole phrase itself; on the lane the check found 「歧义先问」 standing for the row 「歧义先问（丙组、丁组）」.
4. **Mentions.** Each table follows the paragraph that introduces it, which the layout keeps with it; those paragraphs
   stay as they are (「下表……」, 「……如下：」). The fifteen places that cite a table at a distance, by its chapter and
   「那张表」, 「表中“…”一行」 or 「的依据表」, cite it by its number instead, so the reader can find it. The book has
   no list of tables, so a citation of a table in another chapter, practice or appendix names that place every time,
   without 的 (「附录 D 表 46」, 「第十九章表 30」); `tabref` reads the place from the opening the table stands under
   and writes it as `chapref` does, and a table of the same opening is cited by its number alone. Where the sentence has
   just named the place (「附录 D 的第二种运行和表 46」), `place: false` leaves it out. Table 7 holds table 3's cells
   without the row 合计, so it says 「（取自表 3）」 after its title (`source`), the number read from table 3's label;
   its lead-in names table 3's chapter. These, eight titles and the index's points below were settled by two unseen
   readers in four rounds (`committee-structure/book-apparatus/review/agreed.md`).
5. **The index is taken from marks.** A mark (`idx`) in the text names an entry at the passage that explains it; it
   prints nothing and stands mid-sentence after the words it marks, since a tag at a paragraph's start keeps two marks
   of punctuation from closing up. A practice card is marked from its title (「做法卡：……」), under the entry 做法卡. The
   index collects the marks, prints each entry once with the printed pages of its marks, each page linked to its mark,
   and orders the entries by sort keys declared once in `book/index.typ`: Hanyu Pinyin with tone numbers for a Chinese
   entry, so that 先, 显 and 线 stand in dictionary order, and the name for a Latin one, grouped by initial letter. A
   mark whose entry has no key, or a key without a mark, fails the build (`lane/refusals.md`). Its entries are the
   terms and named lists the book explains: the quick reference's glossary, the four conditions and the three criteria
   with their names, the five roles, the four kinds of things to understand beforehand, the five questions, the five
   cases to stop, the layers of the system, the six properties and 「先约化，再推演」; the tools the tool map lists (Git
   by its working copies, the one passage that explains it); and the sixteen practice cards: 88 entries with pages
   from 89 marks (73 in the text, 16 from card titles), under 90 keys. Each entry is a block, not a paragraph, so the
   checks of body paragraphs pass the index by. The entry for the six properties reads 「六个性质（模型的）」, which
   keeps it apart from table 4's 「六种性质」 of a statement. The index stands after the appendices without a label: the
   contents leave its number column empty and its head reads 「索引」 alone, while the closing sections keep 「终」 and
   「记」; the last part is named 「结语、后记、附录与索引」.
   Appendix B's paragraph that listed the practice cards by chapter is dropped, since the index lists them with their
   pages.
6. **Pages.** The placeholder measure of the titles (+3 pages) set its line with no space above it, so it understated
   the cost. Measured on the lane: titles two units under the text and one and a half over the table give 200 pages;
   with one unit under the title, 200; with three units over it, 201; at a paragraph step, 205
   (`committee-structure/book-apparatus/lane/tables-3*.pdf`). Column shares that wrap fewer lines in tables 27, 32 and
   34 bring it to 199, and clear a header that left 「具」 alone on a line. The index in two columns took two pages
   (200); in three columns at 9 pt it takes one, and appendix B, without its paragraph on the cards, one page fewer:
   199 pages (`lane/index-4.pdf`). The layout checks on `284adc9` found three characters alone on a line, on pages
   102 and 123, and two pages left short before a table, pages 113 and 123 (`lane/layout-284adc9b5a7d.out`). Clearing
   them, with the parts of split blocks kept above the least, took the optimizing line breaker in table cells, column
   shares in tables 29, 32 and 44, the paragraph of 「多个智能体」 split before 「合并回来，再清理：」, and the practice
   「思考的练习」 opened by 「五个练习：」, as the other practices open by 「四个练习：」 and 「三个练习：」: 199 pages
   (`lane/head-5.pdf`). No chapter is shortened in this Change; three chapters that the titles pushed a few lines onto
   a new page (07, 18 and 20) are where the next Change's pages are found first. The readers' agreed wording keeps 199
   pages (`lane/head-562297f.pdf`). On it the check of paragraph steps failed on p. 83, where a line opens with the
   command 「echo … >> 文件」: the check read a line's top from its first word that opens with an ideograph, here
   「文件」, set smaller in the code face, so the step measured 2.9 pt short, while the line's body characters stand
   exactly one line under the line above. The check now reads the top of the line's first word that opens with an
   ideograph and stands one body size tall: a word inside a command is shorter, and a word joined to a Latin quotation
   mark is taller (taking the highest such top instead was tried and misread 185 lines with quotation marks). p. 83's
   line has no word at the body size, so the check does not measure it; its step was measured by hand, 16.0 pt
   (531.65 → 547.65 → 563.65 pt).
7. **What the independent review found is answered in code or here.** The review of `95bba2c..b12f34f` found nothing
   that prints a wrong number, page or label. Of its five suggestions, three are taken: the continuation check now
   bounds a continued page between its own table's start and the next table's (a repeated header carrying the wrong
   number would have passed); the running-head check asserts that the chapter marks it reads are not empty; and
   `chapter-name` refuses a mark that is neither a digit, a practice nor a letter, so a citation of the closing,
   the afterword or the index fails the compile instead of printing 「附录 终」. Two are answered here. The layout
   check's step from a line to a following line without a body-size word stays skipped, not measured from the old
   first ideograph: that word sits lower in the code face, and measuring from it is exactly the 2.9 pt misread on
   p. 83 this Change repairs; the review's own scan found no body paragraph line in the book that the skip hides, and a
   paragraph set wholly in the code face is recorded as the one case it would hide. 「作保」's mark stays at
   `invariants.typ:50`, the sentence that says what it is (a practice that stands surety for a condition, with three
   examples); the quick reference's one-line entry is a summary of that passage, not its explanation.

## Risks / Trade-offs

- Every page's head changes, so every page is looked at (task 4.2).
- The titles and the index are new text in the book; they are read and reviewed as the book's text is, which spends
  from the edition's model budget.
- A table's title row adds height to its header. A table that moved to the next page whole may now continue, or the
  reverse; the layout's rules on split tables hold either way and are checked on the head.
