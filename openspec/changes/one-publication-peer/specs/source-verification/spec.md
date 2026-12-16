## MODIFIED Requirements

### Requirement: Reproducible source verification

The publication peer the topology declares SHALL run the installed verification model of the owner's repository
family, generated from the repository's declarations. Each job SHALL verify the exact event commit by the full proof
with locked tools, formatting and all synthetic companion contracts, without business data, services or credentials.
Generated pipeline files SHALL match their declarations. A hosted pass, PDF qualification and editorial acceptance
SHALL remain distinct claims.

#### Scenario: A source change reaches the public peer

- **WHEN** a push or pull request triggers source CI
- **THEN** the job runs the full proof against that event's exact commit, and any failing gate, formatting defect or failing exercise makes the job fail.

#### Scenario: A pipeline declaration changes without its generated files

- **WHEN** a verification parameter, runner prerequisite or repository job changes and the native pipeline files are not regenerated
- **THEN** the projection check refuses the drift and names each file that differs.

#### Scenario: A peer lacks a suitable Runner

- **WHEN** the declared peer serves the job with no Runner for the locked platform
- **THEN** the job remains visibly pending and is not represented as passed, and the release waits for it instead of reading the absence as a pass.
