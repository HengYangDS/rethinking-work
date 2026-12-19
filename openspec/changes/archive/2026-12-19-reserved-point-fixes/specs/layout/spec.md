## MODIFIED Requirements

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
