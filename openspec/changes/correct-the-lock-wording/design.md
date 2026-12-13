## Context

See [proposal.md](proposal.md). The lock holds eleven tool entries; ten carry `linux-x64`,
`macos-arm64` and — since `82c8795` — `linux-arm64` rows, and `npm:prettier` carries a single
`aube` path. The entry's 「each declared tool」 is the one word that is wrong.

## Goals / Non-Goals

**Goals:**

- State what the lock gained, over the tools it names.

**Non-Goals:**

- Changing the lock, the declaration or the archived Changes: their own text records their act.

## Decisions

### D1 — Name the tool set by what the lock holds

The entry says `mise lock` now carries the `linux-arm64` row for each of the nine tools it locks per
platform, and says the tenth per-platform tool, ETHOS, already carried it. That is the reading
`git diff b6b5fc2 82c8795 -- .config/mise/mise.lock` supports: nine `tools.….platforms.linux-arm64`
blocks added, and no entry for `npm:prettier`, whose lock form is a path and digest.

## Risks / Trade-offs

- None beyond a wording change; the replacement is narrower than the original.

## Migration Plan

One Changelog sentence; format, prove, land.

## Open Questions

None.
