## MODIFIED Requirements

### Requirement: An index taken from marks

The edition SHALL close with an index whose entries are taken from marks in the text, whose page numbers are the pages
of those marks in the same compile, and whose order is taken from sort keys declared once. The build SHALL fail when a
mark names an entry that has no declared sort key, when a declared key has no mark, or when a subentry mark's parent
entry has no declared key.

#### Scenario: A marked passage moves

- **WHEN** an edit moves a marked passage to another page
- **THEN** the index gives the new page without an edit at the index.

#### Scenario: A mark and the keys disagree

- **WHEN** a mark names an entry that has no declared sort key, or a declared key has no mark
- **THEN** the build fails and names the entry.

#### Scenario: A subentry's parent entry has no key

- **WHEN** a mark names a subentry whose parent entry has no declared sort key
- **THEN** the build fails and names the parent entry.
