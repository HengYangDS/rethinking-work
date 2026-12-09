# Tasks

Scope: ETHOS 0.2.0-beta.14 in this repository, from its own published declaration. New scope enters as a task here
before it is worked. Evidence paths are under the local `build/evidence/rebind-ethos-beta-14/`. The light gates are
light work; the full proof runs as the child of one host ticket.

## 1. Runtime

- [x] 1.1 Replace the `[tools."http:ethos"]` table in `.config/mise/config.toml` with the rows of
      `ethos-0.2.0-beta.14.mise.toml` and lock it again with native `mise lock`; done when each row equals the
      published row, each checksum equals the release's `SHA256SUMS` and that archive's published digest, the lock
      holds 0.2.0-beta.14 for linux-arm64, linux-x64 and macos-arm64 and no 0.2.0-beta.13 entry, and the other tools'
      entries are unchanged. Done 2026-12-09 20:50 (`release-beta.14/`, `lock-readback.txt`).
- [x] 1.2 Bind the repository family to the 0.2.0-beta.14 runtime with the locked console's `hook install`, keeping
      0.2.0-beta.13 as the rollback; done when `ethos status` reports the runtime 0.2.0-beta.14 and the `ROLLBACK`
      selection names 0.2.0-beta.13. Done 2026-12-09 20:52 (`admission/hook-install.json`,
      `admission/status-after-bind.json`).
- [x] 1.3 Check both pipelines with `ethos lane project --check` after the bind, applying the previewed projection
      only for the drift it reports; done when it reports them conforming. Done 2026-12-09 20:52: conforming, nothing
      applied.
- [x] 1.4 Read what the `agents-entry` and `changelog-preamble` obligations report on the lane head under the
      0.2.0-beta.14 runtime; done when each gap, or its absence, is recorded here. Read 2026-12-09 20:53
      (`paradigm-report.json`): `agents-entry` reports `AGENTS.md`, whose opening lacks the declared paragraph;
      `changelog-preamble` reports no gap.
- [x] 1.5 Record the move under Changed in the Changelog's Unreleased section; done when the format check passes.
      Done 2026-12-09 21:02: the formatting gate passes on `efb9a0b` (`light-gates/check-efb9a0b.txt`).

## 2. Qualification

- [x] 2.1 The light gates pass on the lane head under 0.2.0-beta.14; done when each gate's own reading is recorded.
      Done 2026-12-09 21:02: all 12 readiness gates pass on `efb9a0b`, each with its wall and CPU reading; the whole
      check 54.6 s at 1.12 cores (`light-gates/check-efb9a0b.txt`).
- [x] 2.2 One reviewer that has not seen the change reviews its whole diff; done when each finding is answered in the
      change or declined here with its reason. Done 2026-12-09 21:5x: six findings, two should-fix and four nits,
      each answered in the change (`review-efb9a0b.md`); none declined.
