## Context

`CHANGELOG.md` is the repository's product history, read by anyone who clones it or opens a release. The rule that it
states product changes only was met on 2026-11-26 and then left to memory; the editors who wrote 0.2.9 to 1.0.1 wrote
the qualification of each edition into it, as the review record and the release notes already hold. Changes cited
while active moved when they were archived, and records under the ignored `build/` were cited as if a reader could
open them.

## Goals / Non-Goals

The goal is a changelog whose every entry says what changed, and whose every cited record a reader of a clone can
open, with the second held by a test. Not in scope: the book, the archived Changes (immutable records that wait for
ETHOS's rewriting command), the release pages, and a test of the prose itself.

## Decisions

- Keep each entry's corrections and drop its account of how they were found. Where an entry is only an account, it
  becomes the list of what it corrected. No fact is added; a correction is described in the entry's own words wherever
  those words describe the change.
- Hold only what can be held without pinning prose: a cited Change resolves, and nothing under `build/evidence/` is
  cited. Paths of files that existed when an entry was written and have since gone are history and are not checked;
  `build/artifacts/release/`, where a task writes its output, is a product location and stays citable.
- Put the rule beside the step that already governs a changelog entry's facts in `CONTRIBUTING.md`, rather than in a
  new document.
- A cited Change resolves only at an archive folder: a tracked one, or the one a Change still active in the same tree
  will take, so that the entry can be written before the archive commit. A Change's current path is refused, since it
  moves at the archive. A Change is active when its `proposal.md` is tracked; a folder test would take
  `openspec/changes/archive/` itself for a Change named `archive`.
- A citation is a path in an inline code span or an inline link target, the two forms an entry uses; a path in bare
  prose is not read.

## Risks / Trade-offs

The released tags and the archives attached to their releases keep the changelog as it was; the repository's copy
and those copies differ in wording, not in what changed. Dropping the counts loses nothing a reader of the changelog
acts on; they remain in the release notes and the archived Changes.

## Migration

None.

## Authority

The rule is the owner's approved design of 2026-11-26, carried out for the sections written since; this Change grants
no publication, release or tag authority.
