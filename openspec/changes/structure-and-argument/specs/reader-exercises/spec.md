## ADDED Requirements

### Requirement: Each practice group states how it is done and how it is known done

Each practice group SHALL open with a statement of what skill it builds, roughly how long it takes and the mark by
which a reader knows it is done, before its first question.

#### Scenario: A reader opens a practice group

- **WHEN** a reader opens one of the four practice chapters
- **THEN** its opening states the goal, the time and the completion mark, and a check fails and names the group that
  lacks one of the three.

#### Scenario: A group is added

- **WHEN** a practice group is added to the book
- **THEN** the check requires the same three of it without an edit at the check.
