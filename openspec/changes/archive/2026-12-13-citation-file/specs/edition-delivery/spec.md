## ADDED Requirements

### Requirement: The citation file is filled from what the edition declares

The repository's root SHALL hold a `CITATION.cff` that cites the book as a book, written by a declared task from one
template and the edition's declarations. The file SHALL NOT be edited by hand, and a check SHALL fail while the
committed file differs from what the task writes.

#### Scenario: The task fills the file

- **WHEN** the task runs
- **THEN** the file names the declared title and subtitle, the declared author, the version in `VERSION` with the date
  of that version's Changelog section and its release page on the declared address, the declared address as the
  repository, and the licence the project names.

#### Scenario: The version has no dated section

- **WHEN** `VERSION` names a version with no dated Changelog section, or with more than one
- **THEN** the task fails naming the Changelog and writes nothing.

#### Scenario: A release moves the version

- **WHEN** a release changes `VERSION` and gives it a dated Changelog section but does not run the task again
- **THEN** the check fails and names the task that fills the file.

#### Scenario: A declared name changes

- **WHEN** the edition's declared title, subtitle, author or address changes and the task is not run again
- **THEN** the check fails and names the task that fills the file.

#### Scenario: The file is edited by hand

- **WHEN** a field is added to `CITATION.cff`, or one is changed, without the template
- **THEN** the check fails and names the task that fills the file.
