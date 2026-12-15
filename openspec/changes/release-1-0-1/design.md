## Context

See [proposal.md](proposal.md). The release follows the six steps of `docs/publication-acceptance.md` ("Release"); the
previous release Change is `openspec/changes/archive/2026-12-14-release-1-0-0/`.

## Goals / Non-Goals

**Goals:**

- Publish the 1.0.1 edition from the proved head, with the edition archive as 1.0.0's release carried it.

**Non-Goals:**

- Any text change beyond the errors the sample finds and the passages they belong to: the book is the tree the
  readings of 2026-12-15 cover, with those repairs applied.
- Re-opening the criteria route or measuring the book again (O302, O303).

## Decisions

- **Version 1.0.1.** The correction Changes placed their work here (O310, O311); the number states the owner's word,
  as 1.0.0's did.
- **The Changelog section is written, not moved.** `Unreleased` is empty on this head: each correction Change entered
  its own record with the Change instead. The `[1.0.1]` section therefore states what reached readers since 1.0.0 in
  `Fixed` and `Changed` groups.
- **The release PDF is read before the tag**, built at this head with the release inputs the tag will give it (edition
  `release`, the tag's date); after the tag, the tag event's build is compared with it by hash.
- **Who judges.** The owner reads the result and is the gate (O305, O306); the commands review is mechanical, and
  the record states what it read — this head's is text-only, `pdf = "none"`.

## The sample of this head

`tools/sample.py draw` on the release PDF of `f5d8f8e` (200 pages, A4): **51 pages, 45 to 95, 100,878 layout
characters**, the first page drawn from the commit hash; the 1.0.0 sample read pages 107-157, so this run does not
reuse them and reads pages this body has not carried before. Five readers read ten pages each from the PDF's images and
the sources of the same commit; the session judged every item, and recorded the counted ones in `errors.tsv`. Result:
**four errors, 4.2 points, 0.42 per 10,000 (pass, the bar allows 10.09)**; `build/evidence/release-1-0-1/sample/`.
Every counted error is repaired with the passages its kind belongs to, and the rebuilt PDF is checked at those places.
The readers are one model family and the session judges them: the sample is a model's self-test, and the release notes
say so.

## Risks / Trade-offs

- A correction release can be read as a promise that nothing else changed. The Changelog names every reader-visible
  change since 1.0.0; the points the two readings declined did not change the text, and the record keeps their count,
  not the passages they were about.
- The tag is cut on `main` after `dev` is published; a failure between the two publications leaves one peer behind
  until the release step resumes, which the tag's job does not repair.
