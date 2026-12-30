---
subject: rethinking-work:editing
role: how-to
state: canonical
relations: {}
---

# Contributing

**When to use:** You are about to change the book, its figures, its exercises, its presentation, its verification
or its contributor guidance, and you need to know which source owns the change, which check it needs, and what
binds you while you make it.

**Applies to:** every contributor, human or Agent.

The route: find the owner in the [source map](README.md#read-and-edit), edit through this page's steps, verify the
change as [Verify the change](#verify-the-change) says, and when the change reaches the book qualify it with
[edition acceptance](docs/publication-acceptance.md). [The guide layers](#the-guide-layers) say which page owns
which rule, and [How to read a rule](#how-to-read-a-rule) says what binds.

This repository maintains one Chinese publication. A contribution improves its argument, teaching cases, figures,
exercises, presentation or verification; it does not configure a reader's workstation or grant operational
authority.

## The guide layers

The repository's guidance has four layers. A page links upward and adds only what its owner does not state; two
pages never define the same term and never list the same steps.

| Layer        | Owner                                                                                                                                                           | What it states                                                                                                                                                                                    |
| ------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Requirements | `openspec/specs/`, one specification per capability                                                                                                             | what must hold, as SHALL or MUST requirements with a scenario that can falsify them; the proof runs their checks                                                                                  |
| Guides       | This page, [docs/](docs/README.md), [how the repository is built](docs/how-the-repository-is-built.md) and [edition acceptance](docs/publication-acceptance.md) | how the work is done; each guide owns one procedure and cites a requirement rather than restating it                                                                                              |
| Entries      | [README.md](README.md) and [AGENTS.md](AGENTS.md)                                                                                                               | where each kind of source lives, the source boundaries the README owns, and where to go; they repeat no editing rule, and the agent entry's first paragraph is ETHOS's operating contract, quoted |
| Subjects     | [book/](book/README.md), [publication/](publication/README.md), [exercises/](exercises/README.md) and [diagrams/](diagrams/README.md)                           | each directory's own facts, and the terms local to it                                                                                                                                             |

This page is the shared guide: the editing rules every other guide rests on, and the terms it uses, are stated
here once.

## How to read a rule

The requirements in [`openspec/specs/`](openspec/specs/) are this repository's promises: each states what must
hold as SHALL or MUST with a scenario that can falsify it, and the proof runs the checks beside it. A guide
states the procedure that keeps a promise and cites the promise; the guide's **must** is where the procedure
binds, and the specification stays the promise's owner.

A guide's steps are procedure. In a guide's body, **must** and **must not** allow no departure; **should** and
**should not** set the default, from which a stated reason allows departure; **may** leaves a choice to the
responsible person. A rule stated as fact in a guide's body binds as procedure unless it continues a should or a
may.

A page's **Applies to** names whom its duties bind: this guide and the other guides bind every contributor, a
subject README binds those working in its directory, and a rule that binds only a role names that role, such as
"the lane's editor records each review". The **Applies to** line states the scope; it states no duty of its own.

What is not a rule: a page's opening (When to use, Applies to, the route, the purpose), a [Terms](#terms) block,
an example labelled as such with all of its paragraphs, a list of links, and a section that only points
elsewhere.

This page applies the content pattern that the Data Department Work Guidelines state as ["how to read a
rule"](https://github.com/HengYangDS/data-department-work-guidelines/blob/dev/docs/charter.md#how-to-read-a-rule)
and divide into layers in ["from principle to
action"](https://github.com/HengYangDS/data-department-work-guidelines/blob/dev/docs/charter.md#from-principle-to-action).
The rules above are written here in this repository's words. When ETHOS states the pattern, this repository
inherits it from ETHOS instead and replaces the citation.

## Terms

- **Candidate** means the PDF and artifacts one build produces from one commit; a candidate is not, by itself, a
  version's release edition.
- **Release edition** means the build from a clean checkout at the signed tag `v<VERSION>`; it names the version.
  Any other build, and a release-edition build not yet qualified, is a candidate.
- **Delivered edition** means one version's edition that passed qualification and was released on the peer.
- **Qualification** means the judgement that a candidate meets [edition acceptance](docs/publication-acceptance.md)'s
  conditions, made from the artifact's own bytes and not from a passing build.
- **Edition archive** means the versioned `.tgz` holding the PDF and the practice pack with their checksums,
  attached to a release.
- **Release** means one version's publication: its signed tag `v<VERSION>`, its edition archive on the peer, and
  the release pages that name them.
- **Owner** means the repository's owner (the author); the release steps say when its word is needed.

Each guide links a term instead of defining it again; a guide adds a local terms block only for a term it
introduces.

## Write within the repository's register

- Keep the manuscript Chinese and contributor guidance English.
- Public examples stay synthetic or explicitly licensed.
- Preserve facts, source roles, qualifications and old editions; a smoother sentence cannot erase an unknown.
- An author's name in a PDF is attribution, not a certificate-based signature.
- Keep the transferable mechanism in the argument, and state a case's limit once.
- Rewrite any internal detail before it enters the manuscript; never convert package metadata into a claim of
  actual use, or a failed trial into a success story.
- Carry unresolved limitations through any prose revision.
- Examples are scenarios in the stated business context; prose does not claim that they happened.
- Do not add a generic `scripts/`, a raw conversation dump or a mirrored source tree when the native task
  interface and the topic owners already suffice.

## Select one responsibility

An unclear argument belongs in its chapter. A repeated presentation defect belongs in `publication/layout/style.typ`;
the cover and the contents are set in `publication/layout/front.typ`, and a Typst package's version is declared in
`publication/layout/packages.typ`.
A wrong relationship belongs in the figure's source in `diagrams/` and its nearby explanation; the look shared by all
figures belongs in `publication/layout/figures.typ`. A teaching failure belongs in the case, fixture or instructions
that produced it. Title and author belong only in `book/metadata.typ`; the edition's date comes from the version's
dated `CHANGELOG.md` section through `edition_inputs` in `publication/justfile`, never from a date written for a
build other than the release reading's, which the task checks against that section. The parts, their chapters and the reading
order are declared once in `book/manuscript.typ`, whose part list names each chapter's file; a chapter's first
heading names it. When the chapter is unknown, search `book/parts/` for a distinctive phrase of the sentence; when
it is known, search that chapter's file for its words, not the whole repository.

| Change                              | Find the owner                                                            | Check the consumer                                        |
| ----------------------------------- | ------------------------------------------------------------------------- | --------------------------------------------------------- |
| Improve a claim, case or sentence   | `book/parts/README.md`, then the chapter file `book/manuscript.typ` names | Full changed meaning and affected PDF pages               |
| Correct a figure                    | The chapter's caption, `diagrams/README.md`, then the `.typ` source       | The figure on its rebuilt page                            |
| Repair recurring page spacing       | `publication/layout/style.typ`                                            | Every page the rule affects                               |
| Change reading order or attribution | `book/manuscript.typ` or `book/metadata.typ`                              | Contents, bookmarks, visible attribution and PDF metadata |
| Improve a practice task             | The case in `exercises/cases/`, its fixture and expected outcome          | The stated command and both failing and valid controls    |

## Edit through the current owners

1. Run the installed `ethos status --json` in the worktree and read its version-matched guidance. Reuse the owned
   lane; preserve foreign or unknown edits.
2. Every tracked edit runs under a selected official Change; open one when none covers it. Read it, including its
   capability requirements and tasks. Obtain an exact passing `lane prewrite` admission before source edits.
3. Derive before drafting. Whenever you write a text that states facts (the book, a Change's proposal or design, a
   `CHANGELOG.md` entry, release notes), first list each fact beside the place that records it: a run record, a
   primary source, the reviews in `publication/acceptance/reviews.toml`, the changelog,
   [edition acceptance](docs/publication-acceptance.md), a commit. Write from that list, a working note kept out of
   tracked source; a fact with no such place is left out or stated as unknown. The book's positions may rest on
   reasoning presented as reasoning, as the `book-argument` specification allows. A `CHANGELOG.md` entry states what
   changed in the book, the exercises, the delivery or the repository, and cites a Change at its archive path, the one
   it will take if it is not yet archived; how an edition was qualified and who chose a change stay in the release notes, the review record and the
   Change, and local evidence under `build/evidence/` is never cited
   ([edition-delivery](openspec/specs/edition-delivery/spec.md)). Before proposing to add or change a
   file, a setting or a tool, find the source that owns what it would change: a generated file, such as those
   `ethos lane project` writes, changes only at the source that [Source CI](publication/README.md#source-ci) names.
4. Make the smallest coherent change. Update links, captions and source qualifications in the same change when their
   meaning is affected.
5. Run the check the edit needs, as [Verify the change](#verify-the-change) says.
6. For a new edition, run `render` and look at every affected page, then qualify the complete candidate before
   delivery, as [edition acceptance](docs/publication-acceptance.md) describes.
7. Commit and follow the native proof and landing result. A Change that changes code has one independent review of
   its whole change before its archive, by a reviewer that has not seen it, and the change goes only to a model
   service the owner has agreed to for this repository (the owner's rule since 2026-11-23). Source integration,
   artifact promotion and remote publication are separate, and a passing test grants no landing permission.

## Verify the change

Choose the check from the edit's effect. Each recipe is declared once in `publication/justfile`;
[Build a candidate](README.md#build-a-candidate) shows the four you need first.

- Guide text: `format-check` and the OpenSpec validation; an edit to the reader's section of README.md or the
  errata form also runs `tests/test_front_door.py`, which holds them to `book/metadata.typ`; do not rebuild
  unchanged inputs.
- Book or publication inputs: the `check` recipe, which includes `prose-check`, the book's decided wording and
  punctuation; `build` compiles a candidate, figures included. This covers `book/` as well as `publication/`,
  whose paths the README's [source map](README.md#read-and-edit) separates.
- Exercise input: the `exercises` recipe runs the synthetic exercise contracts; `edition-archive` packages the PDF
  and the tracked exercises as one versioned `.tgz`, and `tests/test_practice_pack.py` checks the extracted archive.
- Pipeline declarations: after editing `.config/ci/`, write the pipelines with `ethos lane project` while the
  Change is active (preview, then its printed apply) and check them with `ethos lane project --check`.
- Source behavior: the full proof, run locally through the host's admission as the ETHOS guidance describes; it is
  the same proof the hosted jobs and integration run ([source CI](publication/README.md#source-ci)).
- Book, exercise or reader-note changes: before the head is proved and landed, the review record
  [edition acceptance](docs/publication-acceptance.md) describes must cover the changed trees;
  `tests/test_acceptance.py` fails a head without it.

[tests/README.md](tests/README.md) states what the proof's tests hold themselves to. `.config/mise/config.toml`
declares the Python line and the Mise lock pins its release; `VERSION` owns the edition's version. Install the
locked test environment on that line with `test-env`.

## Format only authored inputs

The installed Prettier owns Markdown, JSON and YAML formatting with preserved prose wrapping; its inputs and exclusions
live in the Just task and `.config/checks/prettier/`. Typst and Python keep their native syntax.
