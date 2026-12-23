## Context

See [proposal.md](proposal.md). The previous rebind is
`openspec/changes/archive/2026-12-22-rebind-ethos-beta-18/`. A locked install verifies each archive's GitHub attestation
as well as its checksum. `.git/ethos/runtime/CURRENT` names the 0.2.0-beta.18 runtime `dcb52b87…`.

## Goals / Non-Goals

**Goals:**

- Run every gate and lifecycle command of the repository on ETHOS 0.2.0, with 0.2.0-beta.18 kept as the rollback.
- State the page reports' refusal as the command prints it.

**Non-Goals:**

- Changing the book, its tests, gates or declared commands, or moving any other locked tool.
- A new release: the 1.0.4 tag, archive and page are not touched.

## Decisions

- Change the pin version only and run `mise lock`, as the previous rebind did.
- Lock ETHOS alone (`mise lock "github:HengYangDS/ethos"`), which leaves every other tool's entry as it was.
- Take the workflow from `ethos lane project --apply`, never by hand: it is a generated file.
- Correct the 1.0.4 entry in place: its section describes a published version, and a second entry elsewhere would leave
  the wrong sentence standing. The tag keeps the text it was cut with.
- Bind the runtime selection with `hook install --runtime`; without it the command follows the accepted branch's pin.

## Risks / Trade-offs

- [A gate that passed under 0.2.0-beta.18 fails under 0.2.0] → The light gates run after the bind and the full proof
  before landing; a failure is repaired at its owner, or the change does not land.
- [ETHOS 0.2.0 was cut without the adopter observation its distribution specification requires, and lists a receipted
  rollback from a declared pin as not qualified] → The 0.2.0-beta.18 runtime stays installed and selected as
  `ROLLBACK`; going back is a new Change that restores that pin and binds that runtime.

## Review

An independent ocr review of `31c1ed35..57c677c2` (provider ucloud-gpt, model gpt-6.3-astra, read from the review's own
manifest) covered `.config/mise/config.toml`, `.config/mise/mise.lock`, `.github/workflows/verify.yml`, `CHANGELOG.md` and
this Change's `.openspec.yaml`, and reported no finding.

By default the tool leaves out tests and Markdown. Two reviews of 2026-12-23, those of `reader-environment-python-vars` and
`changelog-small-fixes`, therefore read only the Change's `.openspec.yaml`. Both ranges, and that of `page-range-refusal`,
were reviewed again with those files included: the two code ranges had no finding, and the changelog's one finding is the
sentence this Change corrects.
