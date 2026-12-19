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

#### Scenario: A release tag's branch

- **WHEN** the release procedure tags a version
- **THEN** the tagged head is the one already published to `main`, since `docs/publication-acceptance.md` publishes `main` (step 3) before `ethos land --release` signs the tag on that head (step 4); the build reads the tag's signature and `VERSION`, and the procedure, not a check, holds the branch.
