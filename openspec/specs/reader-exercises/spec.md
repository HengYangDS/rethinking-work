# reader-exercises Specification

## Purpose

Hold the repository's tests and the companion exercises to Python's standard library, and make each command a reader pastes from the book, and each exercise a reader runs, give the result the text states on the reader's own machine and Python, outside the repository's locked environment; a printed command that registers a job is followed by the one that removes it.

## Requirements

### Requirement: Tests and exercises need only the standard library

Every Python file under `tests/`, `exercises/cases/` and `publication/`, and the model ruler the tests run, SHALL import only Python's standard library, modules in its own directory and, for `tests/` and `publication/`, the repository's own `publication` package. The proof SHALL run the reader's exercise command from the edition archive under the host's Python, outside the locked test environment.

#### Scenario: A test file imports a package outside the standard library

- **WHEN** a Python file under `tests/`, `exercises/cases/` or `publication/` imports a package that is neither part of Python's standard library, nor a module in the file's own directory, nor, for `tests/` and `publication/`, the `publication` package
- **THEN** a test fails and lists the file and the package, although the locked test environment can import that package.

#### Scenario: An exercise needs a package only at run time

- **WHEN** an exercise contract loads a package outside the standard library by a name computed at run time
- **THEN** the reader's exercise command fails in the archive test when the host's Python does not hold that package, as it would for a reader without it, and the proof fails; the test removes inherited paths and the user's site, not the host's own site-packages, which a reader's Python also reads.

### Requirement: Printed commands work as pasted

A printed command SHALL give the stated result when a reader copies it from the PDF and pastes it whole into an interactive shell with default options. A printed command that registers a job which later runs by itself SHALL be followed, before the next such registration, by the command that removes it.

#### Scenario: A reader pastes a block into the default macOS terminal

- **WHEN** a printed shell block is pasted whole into an interactive zsh without `interactivecomments`
- **THEN** no word beginning with `#` reaches a command, and the block gives the result the text states.

#### Scenario: A block starts a listener and requests it

- **WHEN** a printed block starts a process in the background and then sends it a request
- **THEN** a wait stands between the two lines, so that the request does not arrive before the process listens.

#### Scenario: A chapter registers a scheduled job

- **WHEN** a printed command registers a job that a scheduler will run by itself
- **THEN** the text says that the job is live and what a run costs, and the command that removes it follows before the next registration.

#### Scenario: A printed block gains a trailing comment

- **WHEN** a change adds a `#` comment to a printed command, removes the wait after a background start, or removes a job's removal command
- **THEN** a check fails and names the page.

#### Scenario: A reader copies a command from the PDF

- **WHEN** a reader copies a line of a code block with a declared language, or an inline command no wider than the declared inline-command width, from the PDF
- **THEN** the copy holds the line as printed, with no line break inside it.

#### Scenario: A printed line grows wider than its block

- **WHEN** a change makes a line of a code block with a declared language too wide to print on one line
- **THEN** a check fails and names the page.

### Requirement: A returned query runs in a directory of its own

The pack's ruler for queries that a model returns SHALL load the case's inputs as tables, switch off DuckDB's access to files, commands, extensions and settings, and run the query in a working directory of its own, so that the case directory holds the same files as before.

#### Scenario: A returned query reaches past the tables

- **WHEN** a query given to the ruler reads the case's expected file, writes a file into the case directory, exports the tables or starts a shell command
- **THEN** the ruler fails it, and the case directory holds the same files as before.

### Requirement: A returned query is scored as it was returned

The ruler SHALL score a query against one task of the case, each task with its own expected file written before the run; take the query from the first fenced block of an answer that has one; pass a query only when its output equals that task's expected file line by line and it printed nothing on standard error; and offer a check that calls no model and succeeds only when each task's known correct query passes and its known wrong one fails. No repository check SHALL call a model.

#### Scenario: An answer wraps its query

- **WHEN** an answer holds the known correct query in a fenced block, with any language tag, with prose around it or without a closing fence
- **THEN** the ruler scores the query and passes it.

#### Scenario: The ruler is tried on known queries

- **WHEN** the ruler's check runs on each task's known correct query and its known wrong one
- **THEN** it exits successfully only when every correct query passes and every wrong one fails, and no model is called.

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

### Requirement: Reproducible hands-on instructions

A hands-on instruction SHALL state the prerequisite it assumes, give the command or step that produces the result it prints, and print verbatim any wording it asks the reader to write. A result printed beside an instruction SHALL hold for the wording printed with it. A block SHALL leave the state its printed output depends on, or say what to clear first.

#### Scenario: A printed result depends on wording

- **WHEN** an instruction asks the reader to write a sentence and prints the result of scanning, running or reading it
- **THEN** that sentence is printed in full, the result is the one that sentence produces, and the instruction states how a different wording changes the result.

#### Scenario: A step asks the reader to inspect something without saying how

- **WHEN** an instruction tells the reader to look at what changed or what a record holds
- **THEN** it gives the command that shows it, and that command works in the directory the instruction created.

#### Scenario: A block runs again on the state its first run left

- **WHEN** a command block is run a second time in the same directory
- **THEN** it clears the state its first run created or says what to clear, and its output is the one printed.

#### Scenario: A stated condition is narrower than the one that decides the result

- **WHEN** the result of a step depends on a condition the text names by one of its instances
- **THEN** the text names the condition itself, so a reader who meets it another way knows the step applies to them.

#### Scenario: A confirmation standard names a state the practice never reaches

- **WHEN** a table or a checklist states what confirms a mechanism by naming several states
- **THEN** the chapter's exercise reaches each of them, or the standard names only the states it reaches.

### Requirement: A ruler run's folder holds that run's queries only

Before an `--ask` run writes its queries, the ruler SHALL remove every `.sql` file in its `runs` folder, and its README
SHALL say so, so that the queries in the folder are the ones its `results.tsv` reports. A run refused before its first
call SHALL leave the folder as it was. When `runs` is a symbolic link, the ruler SHALL refuse the run before it removes
or writes anything, and its README SHALL say so.

#### Scenario: A second run asks fewer times

- **WHEN** an `--ask` run follows an earlier one that asked more times or gave a brief that has since been removed
- **THEN** the folder's queries are the ones the second run's `results.tsv` reports.

#### Scenario: A run is refused

- **WHEN** an `--ask` run is refused because the host or DuckDB is missing
- **THEN** the ruler makes no call and creates no `runs` folder.

#### Scenario: The runs folder is a symbolic link

- **WHEN** an `--ask` run starts in a directory whose `runs` is a symbolic link to another directory
- **THEN** it exits with status 2, makes no call, removes no `.sql` file in the target, and writes no `results.tsv` there.

### Requirement: Exercise queries state their answer on missing, duplicate and out-of-scope rows

Each exercise query SHALL give the same answer on rows holding a NULL on one side, a duplicate key, an empty value or another event date as on the case's own data, and SHALL list the columns it reads instead of selecting every column of an inferred schema.

#### Scenario: A one-sided row has a NULL value

- **WHEN** an entity or security appears on only one side of a full join
- **THEN** its difference is computed against zero and its row is reported, not dropped or left NULL.

#### Scenario: The session query runs on another batch

- **WHEN** the recorded session query is run on a security whose latest available version is absent at the cutoff
- **THEN** its comparison column reads the absence of the point-in-time side, not a NULL return, and its event dates come only from securities in scope.

#### Scenario: The lighter model's query returns a security with no version

- **WHEN** the recorded lighter-model query finds no available version for a security at the cutoff
- **THEN** that row keeps the event date of the security's observations, and only its version columns are empty.
