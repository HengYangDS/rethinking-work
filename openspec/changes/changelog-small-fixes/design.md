## Context

Changes `page-range-refusal` (`openspec/changes/archive/2026-12-23-page-range-refusal/`) and
`reader-environment-python-vars`
(`openspec/changes/archive/2026-12-23-reader-environment-python-vars/`) landed on `dev` on
2026-12-23 without entries in `CHANGELOG.md`. `CONTRIBUTING.md` asks a `CHANGELOG.md` entry to state
what changed and cite a Change at its archive path; `edition-delivery` requires the cited Change to
be found in a clone.

## Goals / Non-Goals

**Goals:**

- One Unreleased `Fixed` entry per archived Change, each citing the archived path.

**Non-Goals:**

- Changing `VERSION`, dating a release, or editing the release notes: 1.0.4 is not planned.

## Decisions

- Add a `### Fixed` subsection after the existing `### Changed` in Unreleased, following Keep a
  Changelog's group order and the repository's existing 1.0.3 section.

## Risks / Trade-offs

- [A citation does not resolve in a clone] → both paths are the committed archive directories; the
  front-door changelog test checks citations.

## Review

An independent ocr review of the range `364cd1a5..db03dc48` reviewed 1 file and reported 0 comments
(`build/evidence/changelog-small-fixes/ocr-review.json`).
