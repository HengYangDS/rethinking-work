# Design: the edition's date is a recorded fact of the edition

## Context

See [proposal.md](proposal.md). `edition_inputs` in `publication/justfile` reads the edition's identity for every
compile, test and archive. Until this Change a release edition's date was the tag's signature date: `v1.0.12` was
read as a 2026-12-29 edition and signed at 00:18 on 2026-12-30, so its tag checkout built a 2026-12-30 PDF that its
own `[[release]]` entry (`6864a58f…`) does not name, and `release-assets` refused before building any attachment.
ETHOS admits no moved or deleted release tag, so the release could not be repaired by moving the tag. The release
procedure is [docs/publication-acceptance.md](../../../../docs/publication-acceptance.md) ("Release"); the reading's
digest check is `_read-pdf` in `publication/justfile`.

## Goals / Non-Goals

**Goals:**

- A tag signed on any day builds the PDF its own tree's release record names.
- The release reading can only be of the edition the tag's checkout will build.
- The guides and specs say where the date comes from, in one place each.

**Non-Goals:**

- Moving, deleting or re-signing `v1.0.12`, or changing how ETHOS signs tags.
- Changing the book's text, the release reading itself, or the attachments' format.
- Changing the digest check in `_read-pdf`, which stays the gate that the shipped PDF is the read one.

## Decisions

- **The date is the version's one dated `CHANGELOG.md` section.** It is the record the release reading was built for,
  the same section `citation` writes into `CITATION.cff`; the tag only names the commit. A release that slips to
  another day keeps its edition's date, and an edition that should carry another date redates the section and is
  read again.
- **`edition_inputs` keeps its condition and changes only the date's source.** The signed tag at `HEAD` and no
  tracked file changed still make the build the release edition; the date now comes from the record, so a tag's
  signature time never enters a build input.
- **The pre-tag release build checks its date against the record.** `pdf "" <date>` is the one declared build that
  names a date itself; it refuses a date the version's section does not record, so the reading cannot be of an
  edition the tag's checkout will not build. The reading has one shape in two places: inline in
  `edition_inputs`, whose variable backtick has no path to call a recipe, and the `_recorded-date` task that
  `pdf` and `citation` call; the fixture holds both to the same date.
- **Keep the tag's date for release ordering.** `tests/test_acceptance.py` orders releases by tag date, the moment a
  release was made; that stays the tag's date.

## Risks / Trade-offs

- A head whose `CHANGELOG.md` has no single dated section for `VERSION` can no longer be built as a release; the
  task refuses and names the version. This is the intended effect, and the release procedure's first step already
  writes that section with `VERSION`.
- A build of an existing tag now depends on the tag tree's `CHANGELOG.md`. Every release tag since 1.0.2 carries a
  dated section for its version, and a tag without one fails loudly rather than building another date silently.
- `book/README.md` and the comments in `book/metadata.typ` still say a release is dated by its tag. They are left
  as they are because any change under `book/` moves the book tree the recorded reviews are keyed by; the next
  Change that changes `book/` corrects them, together with `book/metadata.typ`'s note on a tag's date.
- A tag whose tree predates this Change is built by the repository's current task against the tag's own tree:
  `just --justfile <current>/publication/justfile --working-directory <tag worktree>/publication release-assets`
  (the task's `working-directory` of `..` resolves under the directory given), documented in the release procedure's
  step 5. So `v1.0.12`'s attachments come from its own tree, the PDF is the recorded `6864a58f…` and the archive
  names the tag's commit.
