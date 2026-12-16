## ADDED Requirements

### Requirement: The changelog states product changes and cites what a clone holds

Each entry of `CHANGELOG.md` SHALL state what changed in the book, the exercises, the delivery or the repository; how
an edition was qualified and who chose a change SHALL stay in the review record, the Changes and the release notes.
Every Change the changelog cites SHALL be found in a clone of the repository, and the changelog SHALL cite no record
under `build/evidence/`.

#### Scenario: A cited Change is archived

- **WHEN** an entry cites a Change at the path it had before the Change was archived
- **THEN** the front-door test fails and names the path, and the entry is corrected to the archive path.

#### Scenario: An entry cites a Change before it is archived

- **WHEN** an entry cites the archive folder a Change still active in the tree will take
- **THEN** the front-door test accepts it.

#### Scenario: An entry cites an active Change at its current path

- **WHEN** an entry cites `openspec/changes/<name>/` for a Change still active in the tree
- **THEN** the front-door test fails and names the path, since the path moves when the Change is archived.

#### Scenario: An entry cites local evidence

- **WHEN** an entry cites a record under `build/evidence/`, in a code span or as a link target
- **THEN** the front-door test fails and names the record, since a clone of the repository holds none.

#### Scenario: An edition is qualified by samples and reviews

- **WHEN** an edition's corrections came from an error-rate sample or a review
- **THEN** its changelog entries name the corrections, and the sample's counts, the readers and the judges stay in the release notes and the Change that made them.
