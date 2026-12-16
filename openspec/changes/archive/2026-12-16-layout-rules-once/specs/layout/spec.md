## ADDED Requirements

### Requirement: The page report and the layout test share their rules

The layout rules that the page report applies to a built PDF SHALL be written once, in the page diagnostics module,
with the document facts and the declarations they read, and the layout test SHALL hold the edition to them by calling
the same functions on its own build.

#### Scenario: A shared rule changes

- **WHEN** a rule the report and the test share, or a fact or declaration it reads, changes in the module
- **THEN** the report and the layout test both apply the change, with no second copy to edit.

#### Scenario: The report runs on a built candidate

- **WHEN** the page report checks a PDF already built
- **THEN** it prints each shared rule's result in its own line, and a rule it reports clean is one the layout test
  finds clean on the same build.
