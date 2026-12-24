## Context

See [proposal.md](proposal.md). The guard exists to end a hung run; it judges nothing. Each tool the tests start has its
own limit of a minute or two (`tests/README.md`), and the hosted job as a whole has one of 45 minutes. ETHOS runs a gate
without `timeout_seconds` within `timeout.gate_seconds`, whose default is 600 seconds.

## Goals / Non-Goals

**Goals:**

- Stop the guard from ending hosted runs that are only slow, without a repository value to raise each time.

**Non-Goals:**

- A progress-based hang guard in ETHOS; the gate deadline is one wall-clock total there.
- Running the tests in parallel. It needs `pytest-xdist` and a rule that keeps the edition's checks in one process.

## Decisions

- **No `timeout_seconds` on `source-behavior`; ETHOS's default of 600 seconds applies.** The hosted step that includes
  the gate took 165 and 188 seconds on 2026-12-24 and 2026-12-23, so the default is about four times that, and a hung
  run ends within 10 minutes of the 45-minute job.

## Risks / Trade-offs

- [A hung run is noticed five minutes later than under 300 seconds] → accepted; the tools' own limits end most hangs
  before either guard.
- [ETHOS changes its default] → the repository follows ETHOS's declared default; the comment names the value it saw.

## Review

An independent ocr review of `4f45bba1..22ebf71c` (provider ucloud-gpt, model gpt-6.3-astra) covered
`openspec/changes/test-gate-default/.openspec.yaml`, `.ethos/profile.toml` and `CHANGELOG.md`, as its manifest
lists, and reported no finding.
