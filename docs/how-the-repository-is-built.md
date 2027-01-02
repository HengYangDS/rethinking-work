---
subject: rethinking-work:repository-build
role: how-to
state: canonical
relations: {}
---

# How this repository is built

**When to use:** You need the path from a source change to a delivered edition, or the reason a step is held
where it is.

**Applies to:** readers who want the pattern rather than the book; this page's rules read as procedure under
[Contributing's rule-reading section](../CONTRIBUTING.md#how-to-read-a-rule).

The route: [README.md](../README.md) owns where each kind of source lives, [CONTRIBUTING.md](../CONTRIBUTING.md)
the editing journey and the shared terms, and [edition acceptance](publication-acceptance.md) what a candidate
must pass and how a release is made; this page joins them and adds nothing they require.

This page states the path from source to a delivered edition, and why each step is held where it is.

## One publication, one path

The repository holds one Chinese publication and its teaching inputs, not a workstation setup and not a publishing
engine. Its dependency path is one line:

```text
book/metadata.typ + publication/layout/ + book/manuscript.typ + diagrams/*.typ
    -> book/main.typ -> candidate PDF -> qualification -> reader delivery
```

Each term has one owner: title, author and the edition's declared facts in `book/metadata.typ`; every length, face and
spacing rule in `publication/layout/style.typ`; the parts, chapters and reading order in `book/manuscript.typ`; the
figures' editable sources in `diagrams/`. A contribution changes the source that owns the reader's difficulty and then
its consumers, which is why [CONTRIBUTING.md](../CONTRIBUTING.md) asks for the owner first and a global search later.

The native task interface is `publication/justfile`; it is the one place the build's commands are written.

## The toolchain is declared once

`.config/mise/config.toml` declares the tools and `.config/mise/mise.lock` binds their releases, including the Typst
that compiles the book and the Python line the tests and the practice pack run on. Homebrew owns what the tasks must
inspect rather than declare: Poppler, through `publication/brewfile`, whose exact version is deliberately not
locked. Where Homebrew is absent, as on the CI Linux guest, the system's `poppler-utils` package provides Poppler,
and the tasks require `pdfinfo` and `pdftotext` on PATH.

To change one, edit the declaration, run `mise lock`, and commit the declaration, the lock and any pipeline
declaration in one change, as [source-verification](../openspec/specs/source-verification/spec.md) requires;
ETHOS's own releases are admitted once published, and ETHOS is selected through its GitHub pin, so a locked install
checks each archive against that release's attestation beside its checksum. A Python-line change also updates
`requires-python` in `pyproject.toml` and `target-version` in `.config/checks/ruff/ruff.toml`, which
`tests/test_standard_library.py` holds to the Python line, and needs the command review
[edition acceptance](publication-acceptance.md) names. The generated
pipeline files are rewritten with `ethos lane project`; [Contributing](../CONTRIBUTING.md#verify-the-change) says
when. An upgrade of a Typst package or a face changes its declaration and its checksum in `publication/supply/` in
one change. `.config/mise/locks/` holds the npm tool's own per-version lock; it is supply, not a declaration.

The Typst packages the layout imports (`publication/supply/typst-packages.sha256`) and the faces the body and
headings are set in (`publication/supply/*-faces.sha256`) are pinned by checksum; the code faces are the embedded
fonts of the locked Typst. `ci-supply` verifies the packages and the faces it places in its cache against those
manifests, while a face installed through Homebrew is not checked against them. The reason is narrow: another release
of the same face, or a face fetched from another source, changes wrapping and the page count from identical source.
A test holds the built PDF's embedded faces to the declared families by name, not by file hash, and another fails when
the compile reads a package file that the manifest does not list.

## The edition's identity comes from Git

`VERSION` owns the version number and nothing else does. `edition_inputs` in `publication/justfile` derives the
edition's identity once, for every compile, test and archive: a checkout at the commit of a tag `v<VERSION>` that
carries a signature block, with no tracked file changed, is that version's release edition, dated by the one dated
`CHANGELOG.md` section the version records — the date the release reading read, so a tag signed on a later day still
builds the edition it was read as; any other build is a draft, named and dated by its commit. The build reads that
the signature block is present, not the signature itself; `tests/test_acceptance.py` holds a release tag to its
signature and date. The PDF's file name comes
from the book's title and `VERSION`, and the archive's from the project name and `VERSION`, so a draft of a tagged
version carries the release's names; the cover and both reader notes of the edition archive state whether the build
is the release or a draft. The one build outside this rule is the release reading's
`just --justfile publication/justfile pdf "" <recorded date>` (edition acceptance, step 2), which sets the release
edition and the version's recorded date directly before the tag exists, refusing any other date; `release-assets`
refuses a PDF whose SHA-256 differs from the one the reading recorded. The identity makes a build the release
edition; it does not make it an accepted one.

## A build is not an acceptance

Four states are kept apart on purpose, and the repository says so in as many words: source, a passing proof, an
accepted edition, and a published release.

- **Source.** `just --justfile publication/justfile build` compiles a candidate into ignored `build/artifacts/`. A
  successful compile proves that the source compiles.
- **The proof.** `.ethos/profile.toml` declares the gates the full proof runs, the tests among them. The publication
  peer runs the same proof and also builds the edition's artifacts on every push to `dev`, `main`, a `proposal/` branch
  or a release tag, on pull requests that target `dev` or `main`, and on manual dispatch: GitHub on its hosted macOS
  runner. A push to a lane branch runs nothing. A
  passing job is the proof, or the artifacts, at that commit on that platform, and it does not certify typography or
  approve an edition.
- **Acceptance.** [Edition acceptance](publication-acceptance.md) states what a candidate must pass before delivery:
  the meaning checked against the run records, every changed page looked at, reader notes read, and — for the release
  edition — the error-rate sample that the regulation and CY/T 266 set. These are judgements, made by people from the
  artifact's own bytes.
- **Delivery.** A release is published, archived and sent, in that order, and each step is checked against the remote
  by the receipt or the checksum it produced.

The separation is what keeps a green pipeline from standing in for a read page. The words candidate and
delivered edition are defined once in [Contributing's terms](../CONTRIBUTING.md#terms); this section states what
establishes each state.

## What the tests hold, and how they read

The document checks read one build of the book per test process: `tests/edition.py` compiles the PDF once and
evaluates every document fact the checks read in one `typst eval` beside it, and each check reads the PDF at most
once. A check that lays the book out again fails on its own CPU budget, so a cheap test stays cheap.

[tests/README.md](../tests/README.md) lists what each module holds: identity and navigation, layout and line breaking,
the reader's first page against `book/metadata.typ`, chapter references, the practice pack, the printed shell blocks,
and the acceptance records. `test_front_door.py` is the reason the README's first section cannot drift from the
edition's declared title, author, release address and archive names.

## The review record is a gate

`publication/acceptance/reviews.toml` records, for each head, the reviews of the printed commands and prose against
the run records, the readings of changed passages, and the release reading of the PDF at its SHA-256.
`tests/test_acceptance.py` fails a head whose `book/`, `exercises/` or reader-note tree no recorded review covers. The
reviewers change nothing; their findings stay in their own evidence folder and the record keeps the declared fields
only. That is how a review becomes a fact the proof can read instead of a message somebody remembers.

## Release

The steps are in [edition acceptance](publication-acceptance.md#release); this is the shape they take. A release
begins in a lane with a version's own declarations — `VERSION`, its dated Changelog section, `CITATION.cff` and
the reviews — and the release PDF is read at that head. The head is then proved, landed and published to the peer,
and the signed tag is written after that. The edition archive is built from the tag and attached to the release, and
the previous edition's page is marked as superseded.

## Reading pages while revising

A revision that moves text from one page to another is judged on the built PDF, and the pages it moves are counted
before anything is re-read. `just --justfile publication/justfile diagnostics` prints, for the candidate, one row per
chapter — its first and last page, its page count and the body lines on its last page — and the layout rules that
`test_layout.py` checks, from one evaluation of the book.

The ledger's `row N` is the ledger's row, not the printed chapter number: the practice chapters, the closing and the
appendices count as rows. Saved ledgers let a later build print only the chapters whose page count or last-page line
count changed.

The report is a reading aid. It does not replace `test`, it does not judge a page's look, and a clean report is not an
accepted page.

## The limits this repository states

- The independent-machine PDF bootstrap is qualified on the CI macOS ARM64 guest and on the CI Linux ARM64 guest:
  a fresh clone of the `v1.0.13` tag there, after `mise install --locked`, `ci-supply` and the release build, built
  the release PDF byte for byte (SHA-256 `543d69cf…`, 2026-12-31 on macOS, 2027-01-01 on Linux). The release build
  was `pdf 2` on macOS and `pdf 2 2026-12-30` on Linux, because that clone carried this Change's later
  `publication/justfile` and a plain `pdf 2` there built a draft. On the Linux guest the guest downloaded the fonts
  and Typst packages itself and `ci-supply` ran to completion with the system `poppler-utils` package. The `pdf`
  and `render` tasks pass Typst's `--ignore-system-fonts`, so a host's font cannot shadow one the supply or the
  locked Typst provides; without it the Linux guest's system `DejaVu Sans Mono` 2.37 replaced Typst's embedded font
  and the PDF differed. On 2027-01-02 `pdf 2 2026-12-30` with this `justfile` and no font setting in the
  environment built the same bytes on both CI guests. A tag's publication job on the GitHub hosted runner runs
  `_read-pdf` after building the PDF and fails when its SHA-256 is not the release reading's; the hosted runner joins
  the qualified list once its first tag job passes. Another machine or another font supply is not proved.
- A passing build or job is not reader approval or publication.
- A report from the page diagnostics is not a substitute for the layout test or a page's visual review.
- The publication preserves exact signed Git objects and verifies the remote separately; equal source does not mean
  identical CI, reviews or release records on the peer.
