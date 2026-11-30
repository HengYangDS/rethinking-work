---
subject: rethinking-work:editing
role: how-to
state: active
relations:
  canonical_for: publication editing procedure
---

# Contributing

This repository maintains one Chinese publication. A contribution improves its argument, teaching cases, figures,
exercises, presentation or verification; it does not configure a reader's workstation or grant operational authority.
Keep the manuscript Chinese and contributor guidance English. Public examples stay synthetic or explicitly licensed.
Preserve facts, source roles, qualifications and old editions; a smoother sentence cannot erase an unknown. An author's
name in a PDF is attribution, not a certificate-based signature.

Change the source that owns the reader's difficulty, then verify its consumers. Start with the
[source map](README.md#read-and-edit), not a global search-and-replace or another publishing framework.
[Edition acceptance](docs/publication-acceptance.md) says what must be checked before a candidate becomes a delivered
edition, and how a release is made.

## Select one responsibility

An unclear argument belongs in its chapter. A repeated presentation defect belongs in `publication/layout/style.typ`;
the cover and the contents are set in `publication/layout/front.typ`, and a Typst package's version is declared in
`publication/layout/packages.typ`.
A wrong relationship belongs in the figure's source in `diagrams/` and its nearby explanation; the look shared by all
figures belongs in `publication/layout/figures.typ`. A teaching failure belongs in the case, fixture or instructions
that produced it. Title and author belong only in `book/metadata.typ`; the edition and its date come from git
(`edition_inputs` in `publication/justfile`), never from a written date. The parts, their chapters and the reading
order are declared once in `book/manuscript.typ`.

When revising, keep the transferable mechanism in the argument and state a case's limit once. Rewrite any internal
detail before it enters the manuscript. Never convert package metadata into a claim of actual use, or a failed trial
into a success story.

| Change                              | Find the owner                                                      | Check the consumer                                        |
| ----------------------------------- | ------------------------------------------------------------------- | --------------------------------------------------------- |
| Improve a claim or case             | `book/parts/README.md`, then the chapter                            | Full changed meaning and affected PDF pages               |
| Correct a figure                    | The chapter's caption, `diagrams/README.md`, then the `.typ` source | The figure on its rebuilt page                            |
| Repair recurring page spacing       | `publication/layout/style.typ`                                      | Every page the rule affects                               |
| Change reading order or attribution | `book/manuscript.typ` or `book/metadata.typ`                        | Contents, bookmarks, visible attribution and PDF metadata |
| Improve a practice task             | The case in `exercises/cases/`, its fixture and expected outcome    | The stated command and both failing and valid controls    |

## Edit through the current owners

1. Run the installed `ethos status --root . --json` and read its version-matched guidance. Reuse the owned lane;
   preserve foreign or unknown edits.
2. Read the selected official Change, including its capability requirements and tasks. Obtain an exact passing
   `lane prewrite` admission before source edits.
3. Derive before drafting. Whenever you write a text that states facts (the book, a Change's proposal or design, a
   `CHANGELOG.md` entry, release notes), first list each fact beside the place that records it: a run record, a
   primary source, the reviews in `publication/acceptance/reviews.toml`, the changelog,
   [edition acceptance](docs/publication-acceptance.md), a commit. Write from that list, a working note kept out of
   tracked source; a fact with no such place is left out or stated as unknown. The book's positions may rest on
   reasoning presented as reasoning, as the `book-argument` specification allows. Before proposing to add or change a
   file, a setting or a tool, find the source that owns what it would change: a generated file, such as those
   `ethos lane project` writes, changes only at the source that [Source CI](publication/README.md#source-ci) names.
4. Make the smallest coherent change. Update links, captions and source qualifications in the same change when their
   meaning is affected.
5. For publication inputs, run `just --justfile publication/justfile check`; it includes `prose-check`, the book's
   decided wording and punctuation. `build` compiles a candidate PDF, figures included. For guide-only edits, run
   `format-check` and the OpenSpec validation; do not rebuild unchanged inputs.
6. For a new edition, run `render` and look at every affected page, then qualify the complete candidate before
   delivery, as [edition acceptance](docs/publication-acceptance.md) describes.
7. Commit and follow the native proof and landing result. A Change that changes code has one independent review of
   its whole change before its archive, by a reviewer that has not seen it, and the change goes only to a model
   service the owner has agreed to for this repository (the owner's rule since 2026-11-23). Source integration,
   artifact promotion and remote publication are separate, and a passing test grants no landing permission.

## Verify source behavior

The full proof, run locally through the host's admission as the ETHOS guidance describes, is the same one that the
hosted jobs and integration run ([source CI](publication/README.md#source-ci)). For a quick check without the PDF
supply, `exercises` runs the synthetic exercise contracts and `format-check` the formatting. After editing
`.config/ci/`, write the pipelines with `ethos lane project` while the Change is active (preview, then its printed
apply) and check them with `ethos lane project --check`. `edition-archive` packages the PDF and the tracked exercises as one versioned `.tgz`;
`tests/test_practice_pack.py` checks the extracted archive. How the proof and the local tasks run the tests, and what
the tests hold themselves to, is in [the test notes](tests/README.md).

`.config/mise/config.toml` declares the Python line and the Mise lock pins its release; `VERSION` owns the edition's
version. Install the locked test environment on that line with `just --justfile publication/justfile test-env`.

## Format only authored inputs

The installed Prettier owns Markdown, JSON and YAML formatting with preserved prose wrapping; its inputs and exclusions
live in the Just task and `.config/checks/prettier/`. Typst and Python keep their native syntax.

## Keep source and retention separate

Commit the manuscript, figure sources, fixtures, configuration and necessary guidance. Keep reproducible PDFs and
previews in ignored `build/artifacts/`, and local diagnostic output in `build/evidence/` or `build/ethos/` under its
native producer, with an exact source binding and consumer. A unique original or recovery preimage is not disposable
because a successor compiled; keep it with its evidence owner until its consumer releases it.
