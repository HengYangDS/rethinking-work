## MODIFIED Requirements

### Requirement: Edition identity from the release tag

A build SHALL be that version's edition only when its source is the commit that the signed tag `v<VERSION>` names and no tracked file differs from it, and its date SHALL then be the tag's date. Every other build SHALL be a draft of the version that names its commit and says when tracked files differ from it. Before the tag exists, the declared build task MAY, for the release reading, build the head dated with the intended tag date. No date SHALL be written by hand.

#### Scenario: A build that is not the tagged commit

- **WHEN** the PDF is built from a commit that the tag `v<VERSION>` does not name, or with tracked changes, without the intended tag date given to the declared build task
- **THEN** its cover and its reader notes call it a draft of the version and name the commit, and its cover shows no edition date.

#### Scenario: A build of the tagged commit

- **WHEN** the PDF is built from a clean checkout of the commit that the signed tag `v<VERSION>` names
- **THEN** its cover and its reader notes call it that version's edition with the tag's date, and its PDF metadata carries that date.

#### Scenario: A release is read before its tag exists

- **WHEN** the release reading reads the edition of a head that the tag `v<VERSION>` does not yet name, built through the declared task with the intended tag date
- **THEN** that build carries the tag's date and the same bytes as the build of the signed tag, and the release record names the digest of that edition against which the tagged checkout's build is checked before any attachment is built.
