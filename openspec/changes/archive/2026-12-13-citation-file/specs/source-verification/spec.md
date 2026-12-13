## MODIFIED Requirements

### Requirement: Declared supply release age

The repository SHALL declare, in each resolver's own configuration, the minimum age a tool or package release must have before it enters the locked supply, and SHALL admit a newer version only when it is at least that old. A release of ETHOS, which governs the repository, SHALL be admitted once it is published. The age SHALL NOT be restated as a number in a test or script.

#### Scenario: A locked tool is moved

- **WHEN** a locked tool other than ETHOS, or a Python package, is moved to a newer version
- **THEN** the resolver refuses a release younger than the declared age, the lock and the pipeline declarations with their generated files state the new version in the same commit, and contributor documents name those declarations instead of stating the version.

#### Scenario: ETHOS is moved to a new release

- **WHEN** the repository moves ETHOS to a newer published release
- **THEN** the lane may land as soon as the release is published, and the declaration and the lock state the new version in the same commit.
