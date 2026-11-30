## Why

Three texts written on 2026-11-30 were checked against their sources only after they were drafted, or not at all: the
release notes of 0.2.10 misstated the record in six places; a proposed Dependabot configuration would have had
Dependabot edit a pipeline that `ethos lane project` generates, whose action pins come from ETHOS; and a restated
release condition was one the acceptance guide does not allow. The guidance says to preserve facts while revising,
and the `book-argument` specification grounds the book's statements about tools in runs and primary sources; it does
not say to list each fact of a new text beside the place that records it before drafting, or to find the owner of
what a proposal would change. The owner approved the follow-up plan
that adds this step (「可以，按规划做」, 2026-11-30).

## What Changes

- The contributing guide's editing steps add "Derive before drafting": list each fact beside the place that records
  it before writing a text that states facts, leaving the book's reasoned positions as the `book-argument`
  specification allows; and find the source that owns what a proposal to add or change a file, a setting or a tool
  would change.
- The `book-delivery` Skill points to that step before a Change or changelog entry is committed and when release notes
  are drafted, and cites a release's steps and conditions from the acceptance guide instead of restating them. It
  names ETHOS 0.2.0-beta.12, which the repository runs and in which every refusal code it lists was found.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. `.openspec.yaml` sets `skip_specs: true`.

## Impact

`CONTRIBUTING.md`, `.agents/skills/book-delivery/` (its package records the new digest), `CHANGELOG.md`. No book,
exercise or layout change; the edition is unchanged.
