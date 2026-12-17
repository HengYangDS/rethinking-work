## MODIFIED Requirements

### Requirement: Reproducible source verification

The publication peer the topology declares SHALL run the installed verification model of the owner's repository family, generated from the repository's declarations. Each verification job SHALL verify the exact event commit by the full proof with locked tools, formatting and all synthetic companion contracts, without business data, services or credentials. Pipeline files SHALL match their declarations. A hosted pass, PDF qualification and editorial acceptance SHALL remain distinct claims.

#### Scenario: A source change reaches the public peer

- **WHEN** a push or pull request triggers source CI
- **THEN** the verification job runs the full proof against that event's exact commit, and any failing gate, formatting defect or failing exercise makes that job fail, while the publication job's own build stands or falls separately.

#### Scenario: A pipeline declaration changes without its generated files

- **WHEN** a verification parameter, runner prerequisite or repository job changes and the native pipeline files are not regenerated
- **THEN** the projection check refuses the drift and names each file that differs.

#### Scenario: A peer lacks a suitable Runner

- **WHEN** the declared peer serves the job with no Runner for the locked platform
- **THEN** the job remains visibly pending and is not represented as passed, and the release waits for it instead of reading the absence as a pass.

## ADDED Requirements

### Requirement: Publication build apart from the proof

A publication job SHALL build the PDF and the edition archive from the exact event commit, independently of the proof, and its passing SHALL NOT stand for a proof pass.

#### Scenario: A push carries a defect the proof fails on

- **WHEN** a push triggers source CI with a formatting defect, a failing gate or a failing exercise
- **THEN** the publication job builds its artifacts from that event commit on its own result, and a passing publication build is not read as a proof pass.
