## Context

See [proposal.md](proposal.md). The release follows the six steps of `docs/publication-acceptance.md` ("Release"); the
previous release Change is `openspec/changes/archive/2026-12-16-release-1-0-1/`; the release before 1.0.1's is
`openspec/changes/archive/2026-12-14-release-1-0-0/`.

## Goals / Non-Goals

**Goals:**

- Publish the 1.0.2 edition from the proved head, with the edition archive on the one peer, GitHub, as 1.0.1's
  release carried it.

**Non-Goals:**

- Any text change beyond the errors the sample finds and the passages they belong to.
- Re-opening the criteria route or measuring the book again (O302, O303, O305, O306).

## Decisions

- **Version 1.0.2.** The owner said 「开始发布 1.0.2」 on 2026-12-19; the number is the next patch release of the
  repository's version line.
- **The Changelog section moves `Unreleased`.** On this head `Unreleased` carries the 16 entries the Changes since
  1.0.1 wrote, under `Changed`. The `[1.0.2]` section states them unchanged, dated the day the tag is made.
- **The release PDF is read before the tag**, built at this head with the release inputs the tag will give it (edition
  `release`, the tag's date); after the tag, the tag event's build is compared with it by hash.
- **Who judges.** The owner reads the result and is the gate (O305, O306); the commands review and the reading of the
  changed passages are the records the head already holds, and the release reading is the owner's.
- **One peer.** GitHub alone (O312): the release page carries one archive, `rethinking-work-1.0.2.tgz`, and its
  `SHA256SUMS`; the previous release's note gains the supersede line.

## The sample of this head

To be recorded from `sample.py draw` on the release PDF of this head.

## Risks / Trade-offs

- A correction release can be read as a promise that nothing else changed. The Changelog names every repository-visible
  change since 1.0.1 and cites each Change at its archive path.
- The tag is cut on `main` after `dev` is published; a failure between the two publications leaves one peer behind
  until the release step resumes, which the tag's job does not repair.
