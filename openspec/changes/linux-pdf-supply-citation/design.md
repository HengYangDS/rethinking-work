## Context

`linux-pdf-supply` was archived in the same lane on 2027-01-02, so its archive directory is
`openspec/changes/archive/2027-01-02-linux-pdf-supply/`. Its CHANGELOG entry was written before the
archive and named 2027-01-01.

## Goals / Non-Goals

**Goals:** the citation names the directory the archive created.

**Non-Goals:** no other change; the change that was archived stays as committed.

## Decisions

- A one-line follow-up Change carries the fix, because an archived Change's paths are no longer covered
  by an active Change for write admission.

## Risks / Trade-offs

- [Two archive records name 2027-01-02] → the citation resolves to the directory `test_front_door.py`
  checks.
