## Why

The owner asked on 2026-11-26 for a `CITATION.cff`, and the same day chose the recommended form: a book cited through
`preferred-citation`, with the version and date the release sets. The file could not be added while ETHOS's root
catalog refused any root entry it does not list. ETHOS 0.2.0-beta.15, released on 2026-12-13, lists `CITATION.cff` as
an optional entry document, so this repository moves to that release and adds the file.

## What Changes

- Bind ETHOS 0.2.0-beta.15 from the release's own declaration, `ethos-0.2.0-beta.15.mise.toml`, and lock it for
  linux-arm64, linux-x64 and macos-arm64, the other tools' entries unchanged; bind the repository family's runtime to
  it, keeping 0.2.0-beta.14 as the rollback.
- Add `CITATION.cff` (CFF 1.2.0), written by a new `citation` task from its form, `publication/citation.cff`: the
  book's title and subtitle, its author, the released version with its date and release page as a `type: book`
  preferred citation, and at the top the title, author, version and date with the repository's address and the
  licence.
- Check in `tests/test_front_door.py` that the committed file is what the task writes, and make release step 1 run the
  task after dating the Changelog section.
- Exempt ETHOS's own releases from the declared release age in `source-verification`, as the owner's standing
  constraint for the repositories ETHOS governs asks.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `edition-delivery`: the citation file is filled from what the edition declares, and a check holds it to the task.
- `source-verification`: a release of ETHOS is admitted once it is published; other supply keeps the release age.

## Impact

`.config/mise/config.toml` and `.config/mise/mise.lock` (ETHOS only), and the repository-wide runtime selection those
declare; `CITATION.cff`, `publication/citation.cff`, `publication/justfile`, `tests/test_front_door.py`,
`docs/publication-acceptance.md` (release step 1), the summaries in `publication/README.md`, `tests/README.md` and
`docs/how-the-repository-is-built.md`, and `CHANGELOG.md`. GitHub shows "Cite this repository" from the
default branch, `main`, so the citation appears there with the next publication of `main`, which needs the owner's
word.
