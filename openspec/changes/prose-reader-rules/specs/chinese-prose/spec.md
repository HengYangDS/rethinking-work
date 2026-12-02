## ADDED Requirements

### Requirement: A pointer to a table row names the table

Where the book points from a reference to a row of an appendix's table by the row's quoted name, it SHALL write 「表中」 between the reference and the name, in the form the book's declared style holds.

The gate that reads the book's prose SHALL refuse a reference call followed directly by a quoted name and 一行, 两行 or 几行 without 「表中」. The forms it cannot see — a pointer with no reference call before it, or a space between the call and the name — stay the editing rule the Skill states.

#### Scenario: A row is pointed to without the table

- **WHEN** a change writes a reference call followed directly by a quoted row name and 「一行」, without 「表中」
- **THEN** the gate fails and names the file, the line and the decided form.

#### Scenario: A paragraph of the same appendix is pointed to

- **WHEN** a sentence points to a paragraph of an appendix and, with 「表中」, to a row of its table
- **THEN** the gate passes.
