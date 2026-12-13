# Design

## Context

The acceptance guide already warns against instruments that reverse themselves, yet a model-scoring route ran ten
rounds under it. The rules described how to run an instrument; they did not say who decides.

## Goals / Non-Goals

### Goals

- The guide states who judges the book, so that no later route makes model verdicts its acceptance.

### Non-Goals

- No requirement is changed. The release's error-rate sample and the review records that the specifications require
  stay as they are; changing them is a decision of its own.

## Decisions

- D1 The decision sits at the head of "Before a judgement", the section every judgement passes through, before the
  rules on instruments, which still hold for any instrument used.
- D2 Reader feedback is routed to the errata form that the forge already offers, not to a new channel.

## Risks / Trade-offs

- Without measurement rounds, a defect the owner does not see stays until a reader reports it; the repository's
  mechanical checks are the guard for what can be checked.
