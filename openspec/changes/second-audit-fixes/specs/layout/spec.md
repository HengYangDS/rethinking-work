## MODIFIED Requirements

### Requirement: Layout rules declared once

The layout SHALL declare once, and the checks SHALL hold: horizontal alignment by kind of element, the text block's
width as a declared number of characters a line, curly quotation marks set in full character cells, a number kept with
第 before it and with its date or week unit after it, and a lead-in that ends with a colon, after a run of marks or
not, kept on the page of the block it introduces and spaced as a paragraph, whether or not it holds a link.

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

#### Scenario: A week range meets a line end

- **WHEN** a range such as 第 2～3 周 falls where a line may break
- **THEN** it stays on one line: no line ends with 第 or inside the range, and none begins with its unit.
