## Context

See [proposal.md](proposal.md). The guard exists to end a hung run; it judges nothing. Each tool the tests start has its
own limit of a minute or two (`tests/README.md`), and the hosted job as a whole has one of 45 minutes.

## Goals / Non-Goals

**Goals:**

- Stop the guard from ending hosted runs that are only slow.

**Non-Goals:**

- Running the tests in parallel. It needs `pytest-xdist` and a rule that keeps the edition's checks in one process.

## Decisions

- **300 seconds**, about five times the local time, as 180 was about six times it when it was set. In the hosted run
  after `test-speed` the gate took an estimated 146 to 152 seconds: the step's 178, less the 26 and 32 seconds that the two
  ended runs spent outside the gate.

## Risks / Trade-offs

- [A hung run is noticed two minutes later] → accepted; the tools' own limits end most hangs before either guard.
- [The tests go on growing until they reach 300] → the comment in the profile names the local figure to compare with.

## Review

An independent ocr review of `f874a487..97990525` (provider ucloud-gpt, model gpt-6.3-astra) covered
`.ethos/profile.toml` and `CHANGELOG.md`, as its manifest lists, and reported no finding.
