# State the pinned ETHOS version in the book-delivery Skill

## Why

The `book-delivery` Skill says its facts are about "ETHOS 0.2.0-beta.15" and that "the refusal codes are that
version's". The repository pins ETHOS 0.2.0 since Change `rebind-ethos-0-2-0`, recorded under 1.0.5 in `CHANGELOG.md`.
All five refusal codes the Skill cites and the `ethos lane archive-change` command it names still exist at the
`v0.2.0` tag, so only the version statement is stale. A reader of the Skill is told a version the repository no longer
runs.

## What Changes

- `.agents/skills/book-delivery/SKILL.md` names ETHOS 0.2.0 instead of 0.2.0-beta.15.
- `.agents/skills/book-delivery/package.toml` carries the digest the skills gate reports for the changed file.
- `CHANGELOG.md` records the correction under Unreleased.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. No requirement names the Skill's version statement; `.openspec.yaml` sets `skip_specs: true`.

## Impact

The Skill's own package files and one Unreleased changelog entry. The Skill's steps and refusals are unchanged.
