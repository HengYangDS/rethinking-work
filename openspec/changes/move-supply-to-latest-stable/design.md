## Context

See [proposal.md](proposal.md). mise holds `locked = true` and `minimum_release_age = "24h"`, so a tool moves only
when its pin moves and the release is at least a day old; uv's lock carries the test environment, and ETHOS writes
the GitHub and GitLab CI files from `.config/ci/verification.toml`.

## Goals / Non-Goals

**Goals:**

- Every third-party pin and every locked package at its latest stable release at least 24 hours old when the
  resolvers run, except the holds the proposal names.

**Non-Goals:**

- Moving the Python line, the ETHOS release, the book's sources or a release of the book.

## Decisions

1. **Each resolver writes its own output.** `mise upgrade --bump` moves mise's pins and lock, the locked uv writes
   the Python lock, and `ethos lane project` writes the CI files from the verification declaration. Compared:
   editing versions or checksums by hand, which no check could trust.
2. **The prose check also runs on the manuscript as it stands.** The book lane holds chapters that are not yet on
   `dev`, so before landing the full checks run on its head with this Change applied. Compared: checking `dev` alone,
   which would leave a finding of the new Vale in unlanded chapters for the book lane to meet later.

## Risks / Trade-offs

- [Vale 3.30.0 reads a rule differently and flags prose that 3.29.0 passed] → the prose check runs on `dev` and on
  the manuscript head; a finding is answered in this Change or stops it.
- [oasdiff 1.42.0 reports a difference that 1.41.0 did not] → its gate runs in the full checks.

## Migration Plan

The Change lands on `dev` in its own lane, refreshed onto `dev` if it moves first. Rollback is the revert of its
commits; no stored state changes.
