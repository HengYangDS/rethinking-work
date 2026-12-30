## MODIFIED Requirements

### Requirement: Edition identity from the release tag

A build SHALL be that version's edition only when its source is the commit the signed tag `v<VERSION>` names and no tracked file differs; its date SHALL then be the version's recorded release date, the one date `CHANGELOG.md` records for it. Any other declared build SHALL be a draft naming the version it leads to or follows, its commit and whether tracked files differ. Before the tag, the build task MAY build the head as a release for the recorded date; no other date is written by hand.

#### Scenario: A build that is not the tagged commit

- **WHEN** the PDF is built from a commit that the tag `v<VERSION>` does not name, or with tracked changes, without the version's recorded date given to the declared build task
- **THEN** its cover and its reader notes call it a draft, naming the version it leads to or the version it follows and its commit, and its cover shows no edition date.

#### Scenario: A tag on another line

- **WHEN** a draft is built from a commit whose history does not hold the commit that the tag `v<VERSION>` names
- **THEN** it names the version it leads to, not the version it follows.

#### Scenario: A compile given no edition inputs

- **WHEN** `book/main.typ` is compiled directly, with none of the inputs the declared task passes
- **THEN** its cover calls it a draft of the version in `VERSION`, naming no commit, and its PDF metadata carries no date.

#### Scenario: A build of the tagged commit

- **WHEN** the PDF is built from a clean checkout of the commit that the signed tag `v<VERSION>` names
- **THEN** its cover and its reader notes call it that version's edition with the recorded date, and its PDF metadata carries that date.

#### Scenario: A tag signed on a later day

- **WHEN** the signed tag `v<VERSION>` is created on a day later than the version's recorded date
- **THEN** its build carries the recorded date and the same bytes as the release reading's build, because the record dates the edition and the tag names its commit.

#### Scenario: A release build asked for another date

- **WHEN** the build task is asked to build the release edition for a date the version's `CHANGELOG.md` section does not record
- **THEN** it refuses and names the recorded date, because the reading must be of the edition the tag's checkout will build.

#### Scenario: A release is read before its tag exists

- **WHEN** the release reading reads the edition of a head that the tag `v<VERSION>` does not yet name, built through the declared task for the version's recorded date
- **THEN** that build carries the recorded date and the same bytes as the build of the signed tag, and the release record names the digest of that edition against which the tagged checkout's build is checked before any attachment is built.
