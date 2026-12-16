## MODIFIED Requirements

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

### Requirement: Independent publication build

The publication peer SHALL build, in a macOS job of its own, the edition archive from the exact event commit and
complete declared publication inputs, and keep it as a job artifact for as long as its verification job keeps its own.
It SHALL preserve project locks and exclude credentials, business data and standalone restricted fonts from its
outputs. A hosted success SHALL NOT establish reader delivery or editorial approval.

#### Scenario: A clean macOS Runner builds the publication

- **WHEN** the exact event source, locked tools, declared fonts and complete official publisher packages are available
- **THEN** the native build regenerates the figures, produces the PDF and the edition archive, records input and artifact identities, and fails on missing or changed required inputs or project-lock drift.

#### Scenario: The practice archive is read outside the source checkout

- **WHEN** a reader safely extracts the archive in an environment with the declared exercise tools
- **THEN** the selected tracked teaching files keep their complete bytes, both reader notes state the version in `VERSION`, every file matches the archive's SHA-256 list, the exercises' own checks run and pass, and no installation, business-data access or service startup is performed.

#### Scenario: A package imports another package

- **WHEN** a declared Typst package imports a package of its own
- **THEN** the package supply lists that package too, and a compile whose cache holds only the declared packages fetches nothing and writes nothing to standard error.
