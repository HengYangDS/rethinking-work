# edition-delivery Specification

## Purpose

Release each version from a signed tag on `main` as one versioned archive, with its checksums and the names it declares
once, which the declared peer builds from every event's exact commit; a build or a release does not by itself
establish acceptance.

## Requirements

### Requirement: Versioned release

A version SHALL be released as a signed `v` tag on `main` that matches `VERSION`, published to the publication peer the
topology declares through native ETHOS publication. That peer SHALL carry a release for the tag whose assets are the
edition archive built from the tag and a SHA-256 list of it. A release SHALL NOT by itself establish editorial
acceptance.

#### Scenario: A qualified edition is released

- **WHEN** the owner approves a qualified edition for release
- **THEN** the changelog's entries move under that version and date, the signed tag reaches the declared peer, that peer's tag pipeline builds the archive, and its release carries the archive whose downloaded bytes match the SHA-256 list.

#### Scenario: A maintainer makes a release

- **WHEN** a maintainer prepares a release
- **THEN** the steps, their order and which of them need the owner's word stand in `docs/publication-acceptance.md`, and the release Change cites them instead of restating them.

#### Scenario: A release tag's branch

- **WHEN** the release procedure tags a version
- **THEN** the tagged head is the one already published to `main`, since `docs/publication-acceptance.md` publishes `main` (step 3) before `ethos land --release` signs the tag on that head (step 4); the build reads the tag's signature and `VERSION`, and the procedure, not a check, holds the branch.

### Requirement: One versioned edition archive

An edition SHALL be delivered as one archive holding one folder with a reader note, the PDF named with its version, the
licence's text, the exercises with their own reader note, and a SHA-256 list of every other file in the folder. Both
reader notes SHALL state the version in `VERSION` and SHALL be generated from it, not written by hand.

#### Scenario: A reader unpacks a downloaded edition

- **WHEN** a reader unpacks the archive on macOS or Linux
- **THEN** the folder's names read correctly, the PDF's name and cover and both reader notes state the same version as
  the tag, and every other file matches the folder's SHA-256 list.

#### Scenario: A reader passes the PDF on

- **WHEN** a reader takes the PDF from the unpacked folder to pass it on
- **THEN** the licence's text lies beside it in the same folder, and the folder's note names it.

#### Scenario: An edition archive is read outside the source checkout

- **WHEN** a reader safely extracts the edition archive in an environment with the declared exercise tools
- **THEN** the selected tracked teaching files keep their complete bytes, both reader notes state the version in `VERSION`, every other file matches the folder's SHA-256 list, the exercises' own checks run and pass, and no installation, business-data access or service startup is performed.

### Requirement: Edition facts declared once

The edition SHALL declare once the names its archive gives the folder, the PDF, the practice pack, the reader notes and the checksum list, where the book says the pack lies, the companion appendix's title, the tools the pack's checks need and the command that runs them. The book, both reader notes, the archive and its checks SHALL take them from there.

#### Scenario: A declared name changes

- **WHEN** the declaration renames the pack's folder or changes the check command
- **THEN** the printed commands, the book's prose, both reader notes, the archive's layout and the archive's check carry the new value without another edit; the front page's first section is written by hand, so when a name it repeats changes, the front-door check fails until it is edited.

#### Scenario: A printed block keeps a token

- **WHEN** a printed code block still carries a token meant to be filled from the declaration
- **THEN** a check fails and names the page.

### Requirement: The repository's front page reaches a released edition

The repository's front page SHALL give a reader, in its first section and before any contributor section, the way to
the latest released edition and to report an error, what a citation carries, and the licence of the source and the
delivered edition.

#### Scenario: A reader opens the repository

- **WHEN** the front page is read from its first section
- **THEN** the release page, the issue page, what a citation carries and the licence each appear before any
  contributor section.

### Requirement: The front page repeats what the edition declares

The front page's first section SHALL link the release and issue pages of the declared address and print or link no
release or issue page of another address; name the declared title, subtitle, author, companion appendix, note and
pack, and the archive's file name, either as the build produces it or with the version written as `<版本号>`; and
link, inline only, the licence file and tracked paths. A check SHALL hold these.

#### Scenario: The release link is removed

- **WHEN** a change removes the link to the releases page from the front page's first section
- **THEN** the check fails and names the page that is missing.

#### Scenario: A declared name changes

- **WHEN** the edition's declared address, title, subtitle, author, companion appendix, note, pack or archive name
  changes and the front page is not changed with it
- **THEN** the check fails and names the declaration that the front page no longer repeats.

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

### Requirement: An error report carries the edition's version, page and text

The repository SHALL offer a structured route for reporting an error in a released edition that requires the
edition's version, the page's number, the text as printed and the correction. The route SHALL be the issue page's
only route: an issue SHALL NOT be opened without the form. A check SHALL fail, naming the field and the form, when
the route stops requiring any of the four, and naming the configuration or the template folder when an issue can be opened without the form.

#### Scenario: The route stops requiring a field

- **WHEN** the errata form's required fields no longer include the edition's version, the page, the text as printed or the correction
- **THEN** the check fails and names that field and the form.

#### Scenario: An issue can be opened without the form

- **WHEN** the repository's issue-template configuration allows a blank issue or is missing, or a template stands
  beside the errata form
- **THEN** the check fails and names the configuration or the template folder.

#### Scenario: A reader reports an error

- **WHEN** a reader opens the issue page from the front page's errata route
- **THEN** the errata form asks for the edition's version, the page, the text as printed and the correction before the
  report can be sent.

### Requirement: The changelog states product changes and cites what a clone holds

Each entry of `CHANGELOG.md` SHALL state what changed in the book, the exercises, the delivery or the repository; how
an edition was qualified and who chose a change SHALL stay in the review record, the Changes and the release notes.
Every Change the changelog cites SHALL be found in a clone of the repository, and the changelog SHALL cite no record
under `build/evidence/`.

#### Scenario: A cited Change is archived

- **WHEN** an entry cites a Change, in an inline code span or an inline link target, at the path it had before the Change was archived
- **THEN** the front-door test fails and names the path, and the entry is corrected to the archive path.

#### Scenario: An entry cites a Change before it is archived

- **WHEN** an entry cites the archive folder a Change still active in the tree will take
- **THEN** the front-door test accepts it.

#### Scenario: An entry cites an active Change at its current path

- **WHEN** an entry cites `openspec/changes/<name>/` for a Change still active in the tree
- **THEN** the front-door test fails and names the path, since the path moves when the Change is archived.

#### Scenario: An entry cites local evidence

- **WHEN** an entry cites a record under `build/evidence/` anywhere in an inline code span or an inline link target, with or without a leading `./` or a forge address
- **THEN** the front-door test fails and names the record, since a clone of the repository holds none.

#### Scenario: An edition is qualified by samples and reviews

- **WHEN** an edition's corrections came from an error-rate sample or a review
- **THEN** its changelog entries name the corrections, and the sample's counts, the readers and the judges stay in the release notes and the Change that made them.

### Requirement: Independent publication build from declared inputs

The publication peer SHALL build, in a macOS job of its own, the edition archive from the exact event commit and
complete declared publication inputs, and keep it as a job artifact for as long as its verification job keeps its own.
It SHALL preserve project locks and exclude credentials, business data and standalone restricted fonts from its
outputs. A hosted success SHALL NOT establish reader delivery or editorial approval.

#### Scenario: A clean macOS Runner builds the publication

- **WHEN** the exact event source, locked tools, declared fonts and complete official publisher packages are available
- **THEN** the native build regenerates the figures, produces the PDF and the edition archive, records input and artifact identities, and fails on missing or changed required inputs or project-lock drift.

#### Scenario: A package imports another package

- **WHEN** a declared Typst package imports a package of its own
- **THEN** the package supply lists that package too, and a compile whose cache holds only the declared packages fetches nothing and writes nothing to standard error.
