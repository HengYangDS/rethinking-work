# layout Specification

## Purpose

Set the book from one declared layout, so that its pages, blocks, lines and fonts keep to stated typographic rules within the declared page ceiling.

## Requirements

### Requirement: Typeset output without typographic faults

The PDF SHALL embed only the fonts that the layout declares, SHALL compile without warnings, SHALL end no wrapped line of a body paragraph, a table cell or a sample box with a single character alone, SHALL leave on each page of a table, sample box or code block that continues on the next page at least the least part the layout declares, and SHALL open the space between two Chinese characters of a justified body line by no more than the bound the layout declares.

#### Scenario: A glyph is missing from the declared fonts

- **WHEN** a printed character has no glyph in the faces the layout declares and is set in another face
- **THEN** a check fails and names that face; the faces a declared face falls back to are declared with it.

#### Scenario: A change leaves a character alone on a line

- **WHEN** a change makes a body paragraph, a table cell or a sample box wrap with a single character on its last line
- **THEN** a check fails and names the page.

#### Scenario: A block splits with too little on one page

- **WHEN** a table or sample box continues on the next page and one of its two parts is shorter than the least part the layout declares
- **THEN** a check fails and names the page and the part's height.

#### Scenario: A justified line reads as letter-spaced

- **WHEN** a Latin word, a time or a command too long for the rest of a body line makes justification open the line's Chinese characters past the declared bound, whether they stand in one word with marks or alone between two commands
- **THEN** a check fails and names the page and the line.

#### Scenario: A code block splits with too little on one page

- **WHEN** a code block continues on the next page with fewer printed lines than the least part on one of its pages, whatever its first line holds
- **THEN** a check fails and names the page and the lines on each page.

#### Scenario: The layout's measure changes

- **WHEN** the layout declares a different type size or baseline
- **THEN** the spacing checks follow the declaration without a change of their own.

### Requirement: Edition within its page ceiling

The built PDF SHALL hold no more pages than the ceiling that the layout declares.

#### Scenario: A change makes the book longer

- **WHEN** a change makes the PDF exceed the declared ceiling
- **THEN** a check fails and names the page count and the ceiling, and room is made by removing a second statement of something the book says once elsewhere, not by removing substance.

### Requirement: Layout rules declared once

The layout SHALL declare once, and the checks SHALL hold: horizontal alignment by kind of element, the text block's
width as a declared number of characters a line, curly quotation marks set in full character cells, a number kept with
第 before it and with its date, week or time unit after it, and a lead-in that ends with a colon, after a run of marks or
not, kept on the page of the block it introduces and spaced as a paragraph, whether or not it holds a link or opens
inside an element.

#### Scenario: A table is set

- **WHEN** a table is laid out
- **THEN** its first column and text columns are flush left, a column of numbers is flush right on its units digit with its heading over it, and nothing in it is centred.

#### Scenario: A body line is full

- **WHEN** a body line runs the full measure
- **THEN** it holds the declared number of Chinese characters, and a curly quotation mark in it takes a full cell, two marks side by side one and a half.

#### Scenario: A lead-in falls at a page foot

- **WHEN** a paragraph ending with a colon, or with a closing quotation mark and a colon, would end a page
- **THEN** it moves with the block it introduces, and stands a paragraph step from the text before it.

#### Scenario: A lead-in under a heading links to the block it introduces

- **WHEN** a paragraph ending with a colon stands directly under a heading and holds a link to the block it introduces
- **THEN** the block stands on the page where it stands under the same lead-in without the link, and the compile gives no warning.

#### Scenario: A lead-in opens inside an element with an opening mark

- **WHEN** a paragraph that opens inside bold, emphasis or a link with an opening mark ends with a colon and would end a page
- **THEN** it moves with the block it introduces, stands as a paragraph above it, and steps as a paragraph from the text before it.

#### Scenario: A week range meets a line end

- **WHEN** a range such as 第 2～3 周 falls where a line may break
- **THEN** it stays on one line: no line ends with 第 or inside the range, and none begins with its unit.

### Requirement: Presentation facts declared once

The layout SHALL declare once the Typst packages and their versions, the type sizes by role, the paper and its margins,
the language, the faces and sizes of the cover and the contents, and the marks and patterns the checks apply. The
manuscript, the figures, the colophon, the guides and the checks SHALL read them rather than restate them.

#### Scenario: A package or a size changes

- **WHEN** the layout declares another version of a Typst package, another type size for a role or another paper that holds the text block
- **THEN** the entrypoint, the figures, the cover, the contents and the colophon follow without another edit, and a check fails when the compile reads a package file that the supply manifest does not pin.

#### Scenario: A check applies a layout rule

- **WHEN** a check needs the marks that never open a line, the pattern of a number cell or the language
- **THEN** it reads them from the layout, and a check that guards against finding too little derives what it must find from other facts of the edition rather than from a fixed count.

### Requirement: No false endings at page feet

The layout SHALL keep what is read as one piece on one page only while it is short. A table or sample box no taller than the declared whole lines of body text, and a code block of at most that many lines, SHALL move to the next page whole; a taller one SHALL continue there when a split keeping the declared least and each row whole is possible, and otherwise start on the next page whole. A section heading SHALL start the next page unless the declared heading lines fit under it.

#### Scenario: A tall table meets the foot of a page

- **WHEN** a table or a sample box taller than the declared whole lines does not fit in the space left on a page, and a split that keeps the declared least on both pages and each row whole is possible
- **THEN** it begins on that page and continues on the next; a table repeats its header there and keeps each row whole.

#### Scenario: A short block does not fit

- **WHEN** a table, a sample box or a card no taller than the declared whole lines, or a paragraph that introduces such a block, does not fit in the space left on a page
- **THEN** it moves to the next page whole, and the page it leaves is short by no more than the declared whole allowance: a block of the whole lines' height, one paragraph step and the body's edges.

#### Scenario: A short code block meets the foot of a page

- **WHEN** a code block of at most the declared whole lines does not fit in the space left on a page
- **THEN** it moves to the next page whole, and the page report names the page of any such block that is split.

#### Scenario: A section heading meets the foot of a page

- **WHEN** fewer than the declared heading lines of body text fit under a section heading on its page
- **THEN** the heading starts the next page; the layout holds the room under the heading with the heading, so no split leaves it alone.

#### Scenario: A rule keeps a tall block whole again

- **WHEN** a change makes a table or a sample box of any height move to the next page whole
- **THEN** a check fails on a page left emptier than a whole block allows before such a block, and names the page.

### Requirement: Openly licensed faces from pinned archives

Every face the layout declares SHALL be under an open font licence and SHALL be built into the locked Typst or taken
from a font archive that the publication supply pins by its address and SHA-256, with the SHA-256 of each face taken
from it. The supply task SHALL supply every archive the supply names and SHALL fail when a listed face is missing from
its archive or does not match its checksum.

#### Scenario: A runner without the faces builds the edition

- **WHEN** a macOS runner whose system holds none of the body faces runs the supply task and then the publication build
- **THEN** the PDF embeds only the declared faces, and the rights notice names a source and an open licence for each.

#### Scenario: An archive changes upstream

- **WHEN** a runner whose system holds none of a font archive's faces runs the supply task and that archive at its pinned address no longer matches its checksum
- **THEN** the supply task fails before it installs any face from that archive; on a runner that already holds the faces, matched by their checksums, the archive is not fetched.

### Requirement: Page reports of a built edition

The repository SHALL report an edition's pages from the built PDF and the book's own chapter marks: one ledger row per
chapter, the free body lines a page has left, the paragraphs whose last line is short, and the five layout rules a
candidate must meet before a layout run.

#### Scenario: A chapter's pages are reported

- **WHEN** the report runs on a built edition
- **THEN** one row prints the chapter's ledger row, its title as the page opens, its first and last page, its page
  count and the body lines on its last page, with the practice chapters, the closing and the appendices counting as
  rows of their own.

#### Scenario: Pages move

- **WHEN** the report runs against a baseline ledger and a chapter's page count or last-page line count changed
- **THEN** it prints that row alone, with its pages and line count before and after and the pages it now occupies, and
  prints no row whose two counts held.

#### Scenario: A rule is broken

- **WHEN** a page carries a closing character alone on a line, a justified line opens past the bound, a code block or
  a marked block is split below the least part, or a page is left short before a block that opens the next page
- **THEN** the report names that page and the rule's figures on one line.

### Requirement: Page reports read one evaluation and the declaration

The reports SHALL read one evaluation of the book and the built PDF's own pages, whatever an invocation reports, and
SHALL take every length and line-break mark of a layout rule from the declaration in `publication/layout/style.typ`.
The precision with which they compare the PDF's coordinates, and Unicode's classes of Chinese characters and
punctuation, are the reports' own.

#### Scenario: A layout number changes

- **WHEN** `publication/layout/style.typ` changes a length the reports measure with
- **THEN** the reports read the new length from its declaration without an edit in `publication/diagnostics/`, and a
  test fails when a report module names a length or mark that the layout declares.

#### Scenario: An invocation reports several things

- **WHEN** one invocation prints the ledger and the five rules together
- **THEN** the book is evaluated once and the PDF is read no more than once for its page boxes and once for its text,
  and a test holds the reports to a fixture built for them.

### Requirement: The page report and the layout test share their rules

The layout rules that the page report applies to a built PDF SHALL be written once, in the page diagnostics module,
with the document facts and the declarations they read, and the layout test SHALL hold the edition to them by calling
the same functions on its own build.

#### Scenario: A shared rule changes

- **WHEN** a rule the report and the test share, or a fact or declaration it reads, changes in the module
- **THEN** the report and the layout test both apply the change, with no second copy to edit.

#### Scenario: The report runs on a built candidate

- **WHEN** the page report checks a PDF already built
- **THEN** it prints each shared rule's result in its own line, and a rule it reports clean is one the layout test
  finds clean on the same build.

### Requirement: The page ledger counts no page outside a chapter

A ledger row SHALL end on the page before the next chapter, part title page or colophon begins, so that a page that
stands outside every chapter is counted in no row, and a baseline whose row names another chapter than the build's row
of the same number SHALL be refused.

#### Scenario: A part opens on its own page

- **WHEN** a chapter is followed by a part's title page or by the colophon
- **THEN** the chapter's row ends on the page before it, with that page's body lines as its last-page lines.

#### Scenario: Chapters moved since the baseline

- **WHEN** a baseline's row names a chapter other than the one the build sets at that row
- **THEN** the report refuses the baseline and names the row and both chapters.

### Requirement: A chapter's closing stays with the paragraph before it

The layout SHALL keep a chapter's closing block on the page of the paragraph directly before it when the paragraph
fits at the foot of a page and the closing block does not. A table, list, enumeration, code block, heading, figure or
a quote, grid or block holding a paragraph between the two separates the paragraph from the closing; a bare vertical
space or page break does not.

#### Scenario: A chapter's closing meets a page foot

- **WHEN** the paragraph before a chapter's closing block fits at the foot of a page and the closing block does not
- **THEN** the paragraph moves with the closing block to the next page, and keeps its step above.

#### Scenario: A block stands between the paragraph and the closing

- **WHEN** a table, list, enumeration, code block, heading, figure or a quote, grid or block holding a paragraph stands between a paragraph and a chapter's closing block
- **THEN** the paragraph stays on the page it reaches on its own, as it does with no closing after it.

#### Scenario: The paragraph before the closing opens inside an element

- **WHEN** the paragraph directly before a chapter's closing block opens inside bold, emphasis or a link with an opening mark
- **THEN** it moves with the closing block to the next page as any other paragraph before a closing.

### Requirement: References name what they mark

A reference to a table row SHALL name a data row of the table and SHALL fail the build when the name matches only a
column heading or a table footer cell. A reference to a figure SHALL name exactly one label that marks an image
figure and SHALL fail the build when the label marks another kind of figure, a table or several elements.

#### Scenario: A row pointer names a column heading or footer cell

- **WHEN** `tabref` is called with a row that only a heading cell or a footer cell of the table holds
- **THEN** the build fails and names the row.

#### Scenario: A figure reference names a target of another kind

- **WHEN** `figref` is called with a label that marks a table, a figure of another kind, or more than one element
- **THEN** the build fails and names the label.

### Requirement: Contents set apart by level

The layout SHALL declare once the contents' type sizes and steps, and SHALL set the contents' entries at them: a
section entry at the section step, a chapter entry under its chapter step, and a part's row under its part step.

#### Scenario: A part's row opens a group

- **WHEN** the contents sets a part's row above the entry that follows it
- **THEN** the space under the part's row is no wider than the space above any chapter entry, and the space above the part's row is wider than the space above a chapter entry.

#### Scenario: The contents declares its steps once

- **WHEN** the layout declares another step for the contents
- **THEN** the contents follows the declaration without another edit, and the check reads the steps from the layout.

### Requirement: Chapter entries stand nearer their own sections

A chapter entry SHALL stand farther from the entry above it than from its first section, and nearer to its first
section than to the entry above it; a part's row SHALL stand farther from the entry above it than a chapter entry
does.

#### Scenario: A chapter follows the sections of the chapter before it

- **WHEN** the contents sets a chapter entry under the last section entry of the chapter before it
- **THEN** the space above the chapter entry is wider than the space between it and its own first section, and both are wider than the step between two section entries.

#### Scenario: Two section entries stand together

- **WHEN** the contents sets a section entry under another section entry of the same chapter
- **THEN** the two stand apart by the declared section step.

### Requirement: Contents titles clear of their page numbers

Every contents entry's title SHALL keep the declared gap from its page number, wrapping within its column rather
than running into it.

#### Scenario: An entry's title fills its column

- **WHEN** an entry's title is as wide as the room its column leaves
- **THEN** the title wraps within its column and leaves the declared gap before its page number; no title reaches the page numbers of its column.
