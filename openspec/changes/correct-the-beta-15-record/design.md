## Context

See [proposal.md](proposal.md). A reader of `CHANGELOG.md` learns who moved a pin from its entry; the entry the
bind Change wrote names the wrong Change.

## Goals / Non-Goals

**Goals:**

- Correct the entry so it states what the bind Change landed and names the citation-file Change as the pin's
  author.

**Non-Goals:**

- Changing the tree, the pin, the lock or the archived Change's own artifacts: the archive records what its lane
  did, and its lane did move the declaration before the rebase; the durable statement readers act on is the
  Changelog.

## Decisions

### D1 — Correct the Changelog, not the archive

The archived Change's `proposal.md`, `design.md` and `tasks.md` describe the lane's own history, in which the
declaration did move from 0.2.0-beta.14; rewriting an archive would also rewrite what the proof attested. The
Changelog is the page a reader of the release notes reads, and its entry is what must be true of the landed
tree.

### D2 — Say what the bind Change landed

The landed diff carries the lock's `linux-arm64` rows for the declared tools, `pyproject.toml`'s
`license = "CC-BY-4.0"`, and the Changelog entry. The corrected entry names those, and names
`openspec/changes/citation-file/` as the one that bound 0.2.0-beta.15.

## Risks / Trade-offs

- **A reader of the archived Change still reads its claim.** The archive's own text keeps the lane's act; the
  Changelog states the landed fact and points at the Change that made the pin, which is what a later reader
  checks against `git log`.

## Migration Plan

One Changelog bullet; format, gate, prove, land.

## Open Questions

None.
