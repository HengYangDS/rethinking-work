## ADDED Requirements

### Requirement: The citation file repeats what the edition declares

The repository's root SHALL hold a `CITATION.cff` that cites the book as a book: the declared title and subtitle, the
declared author, the version in `VERSION` with the date of that version's Changelog section and its release page on
the declared address, the declared address as the repository, and the licence the project names. A check SHALL hold
these, and a release SHALL set the file's version and date with the Changelog's.

#### Scenario: A release moves the version

- **WHEN** a release changes `VERSION` and gives it a dated Changelog section but leaves `CITATION.cff` naming the
  previous version or date
- **THEN** the check fails and names the field that no longer repeats the declaration.

#### Scenario: A declared name changes

- **WHEN** the edition's declared title, subtitle, author or address changes and `CITATION.cff` is not changed with it
- **THEN** the check fails and names the field that no longer repeats the declaration.
