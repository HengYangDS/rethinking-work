## MODIFIED Requirements

### Requirement: Book prose keeps its decided wording

The book's sources, the figures' text among them, SHALL use none of the words that the book-wide decisions replaced or avoid, and SHALL set full-width punctuation against Chinese characters where GB/T 15834 decides it. The rules SHALL be held in one declared style, each with its source, date and cases that show it alerting and passing, and a proof gate SHALL run the cases and the rules on every change.

#### Scenario: A replaced word comes back

- **WHEN** a change brings a replaced or avoided word, or half-width punctuation against a Chinese character, into the book's prose
- **THEN** the gate fails and names the file, the line and the decided form.

#### Scenario: A quotation keeps a speaker's words

- **WHEN** the book quotes a speaker whose own words a rule would flag
- **THEN** the quotation stands where the declared style skips a speaker's words, and the prose around it, every other sample box, figure description and table cell, and the prose after a code block, is still read.

#### Scenario: A decision depends on sense

- **WHEN** a decision cannot be told from the words alone
- **THEN** it is left to the reader, and the rules do not claim it.

#### Scenario: A word holds a replaced word's characters

- **WHEN** an ordinary word holds the characters of a replaced word, as 可能碰到 holds 能碰 and 回头一看 holds 头一
- **THEN** the rule passes it, and flags the replacement only where the style's lists put it: 能碰 standing alone, and 头一 before a measure word the style lists, as in 头一回 and 头一份, unless one of the listed characters precedes it; a 头一 before any other word passes.

#### Scenario: A quoted question

- **WHEN** the book quotes the words asked after 问, 追问 or 反问
- **THEN** the question mark stands inside the quotation marks and no mark follows the closing one, while a question used as a name takes none.
