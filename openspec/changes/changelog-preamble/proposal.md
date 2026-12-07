## Why

On 2 December 2026 the owner decided that every governed changelog's preamble names Keep a
Changelog and Semantic Versioning by name with unversioned links, in one sentence ETHOS declares
once, and that no entry records a switch of format version. ETHOS 0.2.0-beta.14 holds that sentence
in its repository paradigm and reports a `changelog-preamble` gap; this repository's preamble still
names 2.0.0 in both links, so the paradigm report names the gap on every head. A lane opened on
2026-12-06 to restructure the book carried the same edit but has not landed, so `dev` still carries
the versioned sentence.

## What Changes

- The Changelog's preamble keeps its own sentences ("All notable repository changes are recorded
  here.", the `VERSION` sentence and the PDF-identity sentence) and replaces the versioned sentence
  with the one ETHOS declares: `The format follows [Keep a Changelog](https://keepachangelog.com/),
and versions follow [Semantic Versioning](https://semver.org/).` The format version a repository
  follows is a fact the paradigm owns, and a preamble no longer repeats it.
- No released entry is rewritten. The `[0.2.11]` entry that records the 1.1.0-to-2.0.0 switch stays
  as written: the rule judges the preamble alone, and released entries are history.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The changelog's structure, its entries and the book behave as before; only the preamble's
wording changes, so `.openspec.yaml` sets `skip_specs: true`.

## Impact

`CHANGELOG.md` alone. No book source, edition, test, gate, CI file or `VERSION` changes. The Change
lands on `dev`. `tasks.md` is the sole progress ledger.

Out of scope: the format version the repository follows (the paradigm owns it), the released
entries, and every other governed repository's preamble.
