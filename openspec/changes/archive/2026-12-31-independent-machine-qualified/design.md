## Context

The guides kept the limit "an independent-machine PDF bootstrap is unqualified" since before the
1.0.x editions. On 2026-12-31 the v1.0.13 tag was cloned fresh in the Parallels guest `CI macOS
ARM64` (account `ci-rethinking-work-protected`), built after `mise install --locked` and
`ci-supply`, and produced `543d69cf…`, the release reading's PDF hash.

## Goals / Non-Goals

**Goals:**

- The two guide sentences state the measured result and its remaining limit.

**Non-Goals:**

- No build, supply or task change; no claim about machines other than that guest.

## Decisions

- Name the machine, the tag, the two steps and the hash, and keep "another machine or another font
  supply is not proved" as the limit.

## Risks / Trade-offs

- [A dated observation] → the sentence carries the date and the tag; a later supply change re-measures.

## Review

An independent review by a fresh agent found no finding: the two sentences match the measured
evidence and keep the limit, the entry sits in Keep a Changelog order before Fixed, the documents
follow `openspec/config.yaml`, and `format-check` passes.
