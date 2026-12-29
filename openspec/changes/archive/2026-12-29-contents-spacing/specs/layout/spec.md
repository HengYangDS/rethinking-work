## ADDED Requirements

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
