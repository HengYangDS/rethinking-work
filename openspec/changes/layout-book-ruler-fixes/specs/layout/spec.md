## MODIFIED Requirements

### Requirement: Layout rules declared once

The layout SHALL declare once, and the checks SHALL hold: horizontal alignment by kind of element, the text block's
width as a declared number of characters a line, curly quotation marks set in full character cells, a number kept with
第 before it and with its date or week unit after it, and a lead-in that ends with a colon, after a run of marks or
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

## ADDED Requirements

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
