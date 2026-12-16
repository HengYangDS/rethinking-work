## Context

A Change's deltas reach the accepted specs through its archive; a spec's Purpose line is not part of a delta and
stays as written. The Change `one-publication-peer` rewrote the `source-verification` and `edition-delivery`
requirements for the peer the topology declares, and both Purpose lines still say two peers.

## Goals / Non-Goals

The goal is that each accepted spec opens on the peer its requirement names. Not in scope: any requirement,
scenario, declaration, document, test or archived Change; the archive keeps its own words.

## Decisions

The two lines change in one Change of their own, with no delta. `skip_specs` states that nothing behavioral
changes; the repository's rules allow it for a Change that adds no behavior.

## Risks / Trade-offs

The risk is a Purpose line claiming more than the requirement beside it, which the change removes. A wording that
later gains a peer again would need its own Change, as this one does.

## Migration

None: the two lines are prose in the accepted specs, and no consumer reads them as a declaration.

## Authority

The Change carries the owner's word of 2026-12-16 that one peer remains, as the archived Change
`one-publication-peer` records it. It grants no publication or operational authority.
