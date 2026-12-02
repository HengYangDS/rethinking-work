## ADDED Requirements

### Requirement: A pointer to a table row names the table

Where the book points from a reference to a row of an appendix's table by the row's quoted name, it SHALL write 「表中」 between the reference and the name, in the form the book's declared style holds.

The gate that reads the book's prose SHALL refuse a reference call followed directly by a quoted name and a count of rows (一行 to 五行, or 几行) without 「表中」.

#### Scenario: A row is pointed to without the table

- **WHEN** a change writes a reference call followed directly by a quoted row name and 「一行」, without 「表中」
- **THEN** the gate fails and names the file, the line and the decided form.

#### Scenario: A paragraph of the same appendix is pointed to

- **WHEN** a sentence points to a paragraph of an appendix and, with 「表中」, to a row of its table
- **THEN** the gate passes.

#### Scenario: A pointer the gate cannot see

- **WHEN** a pointer has no reference call before it, a space after the call, a name longer than thirty characters,
  or 「这一行」
- **THEN** the gate does not decide it, and the Skill's editing rule governs it.
