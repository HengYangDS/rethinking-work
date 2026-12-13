## Why

The owner asked on 2026-11-26 for a `CITATION.cff`, and on 2026-11-26 chose the recommended form: a book cited through
`preferred-citation`, with the version and date the release sets. The file could not be added while ETHOS's root
catalog refused any root entry it does not list. ETHOS 0.2.0-beta.15, released on 2026-12-13, lists `CITATION.cff` as
an optional entry document, so this repository moves to that release and adds the file.

## What Changes

- Bind ETHOS 0.2.0-beta.15 from the release's own declaration, `ethos-0.2.0-beta.15.mise.toml`, and lock it for
  linux-arm64, linux-x64 and macos-arm64, the other tools' entries unchanged; bind the repository family's runtime to
  it, keeping 0.2.0-beta.14 as the rollback.
- Add `CITATION.cff` (CFF 1.2.0): the book's title and subtitle, its author, the released version with its date and
  release page, the repository's address and the licence, at the top and as a `type: book` preferred citation.
- Hold the file to the declarations it repeats in `tests/test_front_door.py`, and make release step 1 set its version
  and date with the Changelog's.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `edition-delivery`: the citation file repeats what the edition declares, and a check holds it.

## Impact

`.config/mise/config.toml` and `.config/mise/mise.lock` (ETHOS only), `CITATION.cff`, `tests/test_front_door.py`,
`docs/publication-acceptance.md` (release step 1) and `CHANGELOG.md`. GitHub shows "Cite this repository" from the
default branch, `main`, so the citation appears there with the next publication of `main`, which needs the owner's
word.
