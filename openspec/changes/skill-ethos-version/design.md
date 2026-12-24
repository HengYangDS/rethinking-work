## Context

See [proposal.md](proposal.md). The Skill says facts about this repository and about ETHOS 0.2.0-beta.15, and that
the refusal codes listed are that version's. The repository moved to ETHOS 0.2.0 in Change `rebind-ethos-0-2-0`
without revisiting the Skill. The Skill is a package whose `package.toml` binds `SKILL.md` by digest, and the skills
gate refuses a mismatch.

## Goals / Non-Goals

**Goals:**

- Make the version the Skill names match the repository's pin, and keep the package digest bound to the file.

**Non-Goals:**

- Rewriting the Skill's steps or refusals; at `v0.2.0` the five refusal codes it cites and `ethos lane
archive-change` are present.
- Naming the version in a way that needs an edit at every ETHOS pin; the Skill already says "current result" first
  and cites the version only for the refusal codes it lists.

## Decisions

- **Name ETHOS 0.2.0 in the same sentence; change nothing else.** The sentence's other facts hold at 0.2.0, so the
  smallest edit removes the stale beta label. The expected digest is computed by the ETHOS package rule (relative
  path, NUL, bytes, NUL) and confirmed by the skills gate.

## Risks / Trade-offs

- [A later ETHOS pin makes the sentence stale again] → the Skill says "that version's" for its refusal codes; the
  pin Change updates it, as this one does.

## Review

Pending.
