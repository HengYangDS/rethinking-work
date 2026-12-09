## Why

ETHOS 0.2.0-beta.14, landed in this repository on 2026-12-09 (`07a866f`), reports one gap in its paradigm audit:
`agents-entry` on `AGENTS.md`. `agents-entry` is listed under `reporting` in `contracts/paradigm/paradigm.toml`, so
it is named apart from the required gaps and blocks nothing; the beta.14 report carries it in `reported_gaps`. The
paradigm declares one paragraph every governed agent entry opens with: the reading path ETHOS supplies, who owns
accepted intent, and the write-admission rule. `AGENTS.md` opens with the same subjects in its own words, so the gap
is that the declared wording is absent, not that the repository disagrees with it.
`openspec/changes/rebind-ethos-beta-14/proposal.md` named this correction as a Change of its own, drafted after that
lane landed and reviewed on 2026-12-10, before its archive.

## What Changes

- Replace the paragraph that opens `AGENTS.md` with the paradigm's declared paragraph, word for word, as ETHOS's audit
  reads it.
- Keep the heading and the three paragraphs below it as the repository's own; nothing else in the file changes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. No reader-facing behaviour, test, gate or command changes, so `.openspec.yaml` sets `skip_specs: true`.

## Impact

`AGENTS.md` and `CHANGELOG.md`, both paradigm entry documents (`entry_documents` in `paradigm.toml`); the Changelog
gains one entry under Changed. No other entry document, book file, test, gate or declared command is touched.
