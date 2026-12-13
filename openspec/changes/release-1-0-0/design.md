## Context

See [proposal.md](proposal.md). The release follows the six steps of `docs/publication-acceptance.md` ("Release"); the
previous release Change is `openspec/changes/archive/2026-12-12-release-0-2-13/`.

## Goals / Non-Goals

**Goals:**

- Publish the 1.0.0 edition from the proved head, with the edition archive as 0.2.13's release carried it.

**Non-Goals:**

- Any rewriting of the book beyond the errors the sample finds and the kinds they belong to: the route of
  model-scored criteria is closed (O302, O303), and this release measures nothing again.
- A web edition, or a change of the body faces.

## Decisions

- **Version 1.0.0.** The owner chose it on 2026-12-14 as the final edition's number; later corrections take 1.0.1 or
  a later line. The Changelog's `[1.0.0]` section holds what `Unreleased` carried, moved verbatim.
- **The 0.2.12 error-rate sample cannot be reused.** It read pages 47-97 of a text that 90 commits have since
  changed; the guide draws a later sample from pages the earlier ones did not read, so this release draws a new one
  from this head, keeps its pages and figures in this design, and corrects what it finds before the tag.
- **The errata form's example version is left as it stands.** `.github/ISSUE_TEMPLATE/errata.yml` belongs to
  `edition-delivery`; an example value is not a requirement, and changing it would claim a capability delta that is
  none. The form's required fields are what the requirement and its test hold.
- **Who judges.** The owner reads the release PDF and accepts it (O305, O306); no colleague reading is arranged, and
  readers report problems through the errata form. The commands review is mechanical and recorded by a reader; a
  model's sample is a self-test and the release notes say so.
- **The release PDF is read before the tag**, built at this head with the release inputs the tag will give it (edition
  `release`, the tag's date); after the tag, the tag event's build is compared with it by hash.

## The sample of this head

`tools/sample.py draw` on the build of `070a1a60` (200 pages; the body runs pages 6-179, 43 characters by 46 lines =
1,978 layout characters a page): **51 pages, 107 to 157, 100,878 layout characters**, the first page drawn from the
commit hash; besides the sample, page 1 (the cover) and the contents pages 3 and 4. The 0.2.12 sample read pages 47-97
of a text the 90 commits since have rewritten, so it is not reused and no page-level exclusion carries over; this
edition's body has not been sampled before.

## Risks / Trade-offs

- A 1.0 version promises a settled edition. The route closed with 构4, 准1 and 准3 last read as not met (O303); the owner
  accepted the book as it stands, so the number states the owner's judgement, not a measurement's.
- The sample costs one reading of about 100,000 layout characters; skipping it would leave the edition unqualified
  against `editorial-acceptance`'s requirement.
