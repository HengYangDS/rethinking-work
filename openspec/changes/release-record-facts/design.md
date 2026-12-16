## Context

The cover of a release prints its tag's date (`publication/justfile`, `edition_inputs`), and `CITATION.cff` takes its
date from the version's section of `CHANGELOG.md`. Release step 1 dates that section before the head is proved and
tagged, so a tag made after midnight leaves the two a day apart. Of the seventeen release tags, `v1.0.1` is the one
this rule governs that differs. The chapter list was measured on the 1.0.0-to-1.0.1 book diff, commit by commit.

## Goals / Non-Goals

The goal is a 1.0.1 record that agrees with the tag, the cover and the book diff, and a release step that names the
day. Not in scope: re-cutting or re-attaching the release (its bytes stay), the archive's own copy of
`CITATION.cff`, the 0.1.0 section, and any check that compares the section's date with the tag's.

## Decisions

- The section takes the tag's date, not the other way round: the tag is signed and published, the cover and the
  release page print it, and the section is the only tracked statement that disagrees.
- The rule lands in release step 1 as wording for the person who dates the section. A test that compares each
  release's section with its tag would also catch it, and would need an exception for 0.1.0; one release in
  seventeen does not justify a new check, and a later slip would show in the same reading this one came from.

## Risks / Trade-offs

The archive attached to 1.0.1 keeps `CITATION.cff` dated 2026-12-15, so the release's own folder and the repository
disagree until the next release. Changing the archive would change its SHA-256 and the release page's list; a
citation's date inside a delivered archive is the smaller fault.

## Migration

None: the next release dates its section by the corrected step.

## Authority

The corrections follow the owner's instructions to fix what the record states wrongly; this Change grants no
publication, tag or release authority.
