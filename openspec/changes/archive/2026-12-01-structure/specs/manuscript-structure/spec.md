## ADDED Requirements

### Requirement: Practice questions pair with their answers

The manuscript SHALL number each practice question within its chapter, SHALL take an answer's number from the question it names, and SHALL link each to the other. The build SHALL fail when a question has no answer, when an answer names no question or something that is not a question, and when two answers name one question.

#### Scenario: A question is added or moved

- **WHEN** a practice question is inserted, removed or moved within its chapter
- **THEN** every later question and each answer read the new numbers without an edit at an answer.

#### Scenario: A partner is missing

- **WHEN** a question has no answer, or an answer names a label that no question carries
- **THEN** the build fails and names the label.

#### Scenario: Two answers name one question

- **WHEN** a second answer names a question that already has one
- **THEN** the build fails and names the label.
