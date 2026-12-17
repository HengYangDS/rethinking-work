## MODIFIED Requirements

### Requirement: Behaviour claims grounded in runs

A statement about what a tool, a host or an Agent does SHALL rest on a run recorded on the stated version, on a primary source such as the vendor's documentation, or on reasoning presented as reasoning, and SHALL say which, with the version it was observed on. A claim about a tendency SHALL state the conditions and number of runs where it is used, once, or its premises and that it was not observed. Disagreeing runs SHALL be described as possible results.

#### Scenario: A tendency is stated

- **WHEN** a chapter states that an Agent tends to do something
- **THEN** a recorded experiment with stated model, host, conditions and number of runs supports it, or the chapter derives it from how the model works, states its premises and says that it was not observed, or the statement is removed.

#### Scenario: A tool changes after the edition

- **WHEN** a later version of a named tool changes a command or an output printed in the manuscript
- **THEN** the back matter's version for that tool identifies which version the printed command and output belong to, and the next edition reruns the experiment before reprinting them.

#### Scenario: A risk the runs did not show

- **WHEN** a chapter states a risk that its own runs did not exercise
- **THEN** it says what those runs showed and that the risk was not tested.

#### Scenario: A statement rests on the vendor's documentation

- **WHEN** the book states a host's default or rule that was read in the vendor's documentation and not run
- **THEN** the text says so where the statement stands, with the version the documentation names.

#### Scenario: Runs disagree

- **WHEN** repeated runs of one exercise gave different results
- **THEN** the text describes the possible results and the reader's check, not one of them as the outcome.
