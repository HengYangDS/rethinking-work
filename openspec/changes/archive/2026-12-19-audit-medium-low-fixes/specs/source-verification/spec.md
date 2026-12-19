## MODIFIED Requirements

### Requirement: Reproducible source verification

The publication peer the topology declares SHALL run the verification model of the owner's repository family, from its declarations. The verification job SHALL verify the exact event commit by the full proof with locked tools, formatting and synthetic exercises, without business data, services or credentials; the publication job builds its artifacts separately. Pipeline files SHALL match their declarations. A hosted pass, PDF qualification and editorial acceptance SHALL remain distinct claims.

#### Scenario: A source change reaches the public peer

- **WHEN** a push or pull request triggers source CI
- **THEN** the verification job runs the full proof against that event's exact commit, and any failing gate, formatting defect or failing exercise makes that job fail, while the publication job's own build stands or falls separately.

#### Scenario: A pipeline declaration changes without its generated files

- **WHEN** a verification parameter, runner prerequisite or repository job changes and the native pipeline files are not regenerated
- **THEN** the projection check refuses the drift and names each file that differs.

#### Scenario: A peer lacks a suitable Runner

- **WHEN** the declared peer serves the job with no Runner for the locked platform
- **THEN** the job remains visibly pending and is not represented as passed, and the release waits for it instead of reading the absence as a pass.

### Requirement: Declared supply release age

The repository SHALL declare, in each resolver's own configuration, the minimum age a release must have before the resolver selects it, and a resolver SHALL select a release younger than that only when the repository names its version exactly. A release of ETHOS, which governs the repository, SHALL be admitted once it is published. The age SHALL NOT be restated as a number in a test or script.

#### Scenario: A locked tool is moved

- **WHEN** a tool or package whose version the configuration leaves to the resolver, or a Python package, is moved to a newer version
- **THEN** the resolver refuses a release younger than the declared age, the lock and the pipeline declarations with their generated files state the new version in the same commit, and contributor documents name those declarations instead of stating the version.

#### Scenario: ETHOS is moved to a new release

- **WHEN** the repository moves ETHOS to a newer published release
- **THEN** the lane may land as soon as the release is published, and the declaration and the lock state the new version in the same commit.

### Requirement: One test run per proof

The proof SHALL run the publication tests once per run, taking every test file that the local `test` task takes. That run's test and coverage reports SHALL be the proof's evidence for behavior, coverage and publication inputs alike. The Mise configuration SHALL provide the toolchain verbs that the installed ETHOS release asks the repository for, each calling the Just recipe that does the work.

#### Scenario: A full proof runs

- **WHEN** the repository's full proof runs
- **THEN** the publication tests run once, and the proof passes only if that run passes and leaves its coverage report.

#### Scenario: A contributor runs the tests locally

- **WHEN** a contributor runs the local test task
- **THEN** the tests run with the runner and configuration that the proof uses, without its reports.

#### Scenario: The governance asks for toolchain verbs

- **WHEN** the installed ETHOS release asks the repository for its toolchain verbs
- **THEN** the Mise configuration provides them, each calling the Just recipe that does the work.
