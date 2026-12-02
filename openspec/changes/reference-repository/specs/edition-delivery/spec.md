## ADDED Requirements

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
such page elsewhere; name the declared title, subtitle, author, companion appendix, note and pack, and the archive's
file name as the build produces it; and link, inline only, the licence file and tracked paths. A check SHALL hold
these.

#### Scenario: The release link is removed

- **WHEN** a change removes the link to the releases page from the front page's first section
- **THEN** the check fails and names the page that is missing.

#### Scenario: A declared name changes

- **WHEN** the edition's declared address, title, subtitle, author or companion appendix title changes and the front
  page is not changed with it
- **THEN** the check fails and names the declaration that the front page no longer repeats.

## MODIFIED Requirements

### Requirement: One versioned edition archive

An edition SHALL be delivered as one archive holding one folder with a reader note, the PDF named with its version, the
licence's text, the exercises with their own reader note, and a SHA-256 list of every other file in the folder. Both
reader notes SHALL state the version in `VERSION` and SHALL be generated from it, not written by hand.

#### Scenario: A reader unpacks a downloaded edition

- **WHEN** a reader unpacks the archive on macOS or Linux
- **THEN** the folder's names read correctly, the PDF's name and cover and both reader notes state the same version as
  the tag, and every file matches the folder's SHA-256 list.

#### Scenario: A reader passes the PDF on

- **WHEN** a reader takes the PDF from the unpacked folder to pass it on
- **THEN** the licence's text lies beside it in the same folder, and the folder's note names it.
