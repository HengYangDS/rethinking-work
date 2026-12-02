## ADDED Requirements

### Requirement: A returned query runs in a directory of its own

The pack's ruler for queries that a model returns SHALL load the case's inputs as tables, switch off DuckDB's access to files, commands, extensions and settings, and run the query in a working directory of its own, so that the case directory holds the same files as before.

#### Scenario: A returned query reaches past the tables

- **WHEN** a query given to the ruler reads the case's expected file, writes a file into the case directory, exports the tables or starts a shell command
- **THEN** the ruler fails it, and the case directory holds the same files as before.

### Requirement: A returned query is scored as it was returned

The ruler SHALL take the query from the first fenced block of an answer that has one, pass a query only when its output equals the case's expected file line by line and the query printed nothing on standard error, and offer a check that calls no model and succeeds only when a known correct query passes and a known wrong one fails. No repository check SHALL call a model.

#### Scenario: An answer wraps its query

- **WHEN** an answer holds the known correct query in a fenced block, with any language tag, with prose around it or without a closing fence
- **THEN** the ruler scores the query and passes it.

#### Scenario: The ruler is tried on known queries

- **WHEN** the ruler's check runs on the pack's known correct query and its known wrong one
- **THEN** it exits successfully only when the first passes and the second fails, and no model is called.

### Requirement: Generated inputs have one source

A case whose input files are written by a `make_inputs.py` in the case SHALL keep each of those files equal, byte for byte, to what that script writes.

#### Scenario: A generated input is edited by hand

- **WHEN** an input file that a case's `make_inputs.py` writes differs from the tracked file of the same name
- **THEN** a check fails and names the case and the file.

### Requirement: Questions without a single answer carry reference views

A set of questions in the pack whose reference views stand in a file of their own, to be read after answering, SHALL have in that file the third-level headings of its questions and no others, so that a reader finds a view for every question.

#### Scenario: A question is added without a view

- **WHEN** a `*-cases.zh.md` under `exercises/assessment/` gains a third-level heading that its `*-views.zh.md` lacks, or a views file has no questions file
- **THEN** a check fails and names the views file.
