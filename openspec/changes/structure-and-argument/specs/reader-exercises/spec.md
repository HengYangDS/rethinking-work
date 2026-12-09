## ADDED Requirements

### Requirement: Each practice group states how it is done and how it is known done

Each practice group SHALL open with a statement of what skill it builds, roughly how long it takes and the mark by
which a reader knows it is done, before its first question.

#### Scenario: A reader opens a practice group

- **WHEN** a reader opens one of the four practice chapters
- **THEN** its lead states the goal, and before its first question it declares the time and the completion mark; a
  check fails and names the group whose declaration is missing or follows a question.

#### Scenario: A group is added

- **WHEN** a practice group is added to the book
- **THEN** the check requires the same declaration of it without an edit at the check.

## MODIFIED Requirements

### Requirement: A returned query is scored as it was returned

The ruler SHALL score a query against one task of the case, each task with its own expected file written before the run; take the query from the first fenced block of an answer that has one; pass a query only when its output equals that task's expected file line by line and it printed nothing on standard error; and offer a check that calls no model and succeeds only when each task's known correct query passes and its known wrong one fails. No repository check SHALL call a model.

#### Scenario: An answer wraps its query

- **WHEN** an answer holds the known correct query in a fenced block, with any language tag, with prose around it or without a closing fence
- **THEN** the ruler scores the query and passes it.

#### Scenario: The ruler is tried on known queries

- **WHEN** the ruler's check runs on each task's known correct query and its known wrong one
- **THEN** it exits successfully only when every correct query passes and every wrong one fails, and no model is called.
