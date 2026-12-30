## Context

C-48 moves every governed repository's pinned third-party supply to its latest stable release,
respecting the 24-hour release age (R-1). The pinned Python supply, Node, uv and the ETHOS pin are
current; only the Vale pin is stale.

## Goals / Non-Goals

Goals: move Vale to 3.33.2 and relock it with `mise lock`. Non-goals: changing the Vale styles,
other tool pins, source content or the publication supply.

## Decisions

- Relock with `mise lock` under the repository's own locked configuration, so the release-age
  setting and provenance checks apply as declared. If the prose checks then fail under the new
  Vale, the failing rule is held with a reason in a separate Change rather than pinning back.

## Risks / Trade-offs

Vale 3.33.1 → 3.33.2 is a patch release; the repository's check task decides whether the prose
still passes.
