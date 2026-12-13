## Why

The release procedure's step 6 (`docs/publication-acceptance.md`) asks for a note on the previous release's pages
that the new edition supersedes it, but gives no form. Each release has written its own, so on 2026-12-13 the
fourteen superseded releases on each forge carried three wordings: 0.1.0 to 0.2.2 send the reader to 0.2.3 as the
latest edition, which it no longer is; 0.2.3 to 0.2.10 name their successor, with a link on GitHub and none on
GitLab; 0.2.11 and 0.2.12 name it in Chinese and English. The 0.2.12 release also left the note out on 0.2.11 until
the owner asked about it. The owner asked for one form on every page.

## What Changes

- Step 6 gives the note's form once: a block that opens the notes, naming the edition that superseded this one with
  its date in Chinese and in English, and linking each forge's own address of its latest release.
- The notes of every superseded release on both forges are rewritten to that form, with the notes below the block
  unchanged; this is done on the forges under the owner's word of 2026-12-13, not by this Change's source.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. `edition-delivery` already places the release steps in `docs/publication-acceptance.md`; no test, gate,
command or reader-facing file of the edition changes, so `.openspec.yaml` sets `skip_specs: true`.

## Impact

`docs/publication-acceptance.md` (step 6 of "Release") and `CHANGELOG.md` (one entry under Changed). The release
pages are forge records, outside the repository.
