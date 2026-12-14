## ADDED Requirements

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
