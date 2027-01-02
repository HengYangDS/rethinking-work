# Publication design and execution

**When to use:** You are changing how a page is set, how the edition is built or checked, what a runner supplies,
the reader notes, the review records or the rights notices.

The route: the list below names the owner of each part of this directory; [Tasks](#tasks) names the main recipes,
and `just --justfile publication/justfile` lists all; [Source CI](#source-ci) names what the peer runs; the sections on [reader spacing](#reader-spacing-rhythm) and
[page diagnostics](#page-diagnostics) carry their own rules.

This directory owns the book's presentation, its build and check tasks, their supply, the reader notes of the
edition archive, the review records and the rights notices. It does not own manuscript claims or the edition's
identity (`book/metadata.typ`).

- [layout/style.typ](layout/style.typ): the `publication-design` show rule, the faces, the type sizes by role, the
  language, the measure and spacing, tables, notes and reader figures, over the unchanged publisher package, and the
  rules the checks read.
- [layout/front.typ](layout/front.typ): the cover and the contents, set from those faces and sizes; the front matter
  gives the cover's words and the contents' heading, and the entries come from the chapters and parts, each part
  numbered except the closing one.
- [layout/figures.typ](layout/figures.typ) and [layout/palette.typ](layout/palette.typ): the look of every figure drawn
  with fletcher, and the colours the figures share with the text.
- [layout/packages.typ](layout/packages.typ): the Typst packages the edition imports, each at one version.
- [diagnostics/](diagnostics/page_diagnostics.py): the page ledger and the layout rules of a built candidate.
- [presentation.py](presentation.py): the one screen surface of the scripts in this directory
  (`acceptance/record.py`, `supply/manifests.py`, `diagnostics/page_diagnostics.py`): each command's result
  prints as a human frame, or as its JSON document with `--json`; a refusal is one problem of title, evidence,
  impact and fix; diagnostics go to standard error through `logging`, a human record on a terminal and one JSON
  object per line otherwise, with `LOG_FORMAT=human|json` overriding. ETHOS's Screen Surface obligation holds
  the scripts to it through `[screen].modules` in `.ethos/profile.toml`.
- [justfile](justfile): the native tasks; `just --justfile publication/justfile` lists them.
- [brewfile](brewfile): the Homebrew-owned PDF inspection supply.
- [supply/](supply/): the checksums of the Typst packages, and for each font archive its address, its checksum and
  the checksums of the faces taken from it. `supply/manifests.py` reads these manifests, verifies every download
  and unpacked file against them, and fills the font folder and the package cache only with files that match.
- [acceptance/reviews.toml](acceptance/reviews.toml): the reviews a head that changes the book's text or exercises
  needs, read by the tests.
- [citation.cff](citation.cff): the form of `CITATION.cff`, which the `citation` task fills from the edition's
  declarations.
- [notes/](notes/): the reader notes of the edition archive, filled from the edition's declared facts
  (`book/metadata.typ`) when it is built; a commands review reads them with the book and the exercises.
- [rights/](rights/): the publisher's notice and the third-party notices.

The document entrypoint, `book/main.typ`, selects the publisher and passes it the edition metadata with the paper,
margins and faces that the layout declares; `publication-design` owns every repeated page-design rule, and chapters
use it without a style of their own. Change a global rule here and look at every affected page. This follows Typst's
[separate-template pattern](https://typst.app/docs/tutorial/making-a-template/); the pinned package is not modified.

## Tasks

Run from the repository root as `just --justfile publication/justfile <task>`. `build` compiles the PDF, figures
included, and grants no editorial approval; `test` runs the publication and exercise checks; `exercises` runs only the
companion checks, without the PDF (see the [exercises](../exercises/README.md#check-every-example)); `edition-archive`
packages the PDF and the tracked exercises as one versioned `.tgz`; `citation` writes `CITATION.cff` from its form
and the edition's declarations; `check` runs formatting, the prose rules, the Python lint and the tests; `test-env` installs the locked
test environment on the declared Python line; `ci-supply` gives a CI account its fonts, Typst packages, test
environment and PDF tools; `ci-artifacts` builds the PDF and the archive and prints their hashes. `render` writes
every page as an image for review, after removing the previous render's images: the edition `pdf` builds at the same
checkout with no release date, so a release reading reads the PDF of `pdf "" <recorded date>` instead. It does not inspect
its own output. `pdf 2` lays the book out on two threads.
`record-review` and `record-release` write the review record
([edition acceptance](../docs/publication-acceptance.md)); `release-assets` builds a release's attachments on a checkout of its tag.
`format` and `format-check` run Prettier over the repository's formatted inputs, `prose-check` runs the book's
decided wording and punctuation rules alone, and `test-proof` runs the same tests as `test` with the proof's
coverage reports.

## Source CI

The peer runs the verification model of the owner's other repositories. The installed ETHOS release owns the model;
this repository supplies its parameters in [verification.toml](../.config/ci/verification.toml), the runner
prerequisites in [runners.toml](../.config/ci/runners.toml) and its own publication jobs in
[pipeline.cue](../.config/ci/pipeline.cue). `ethos lane project` writes `.github/workflows/verify.yml` from them, and `ethos lane project --check` refuses drift;
the generated file is not edited by hand.

Every job takes its supply the same way: `mise install --locked` installs the tools of
[config.toml](../.config/mise/config.toml) at their locked versions, and `mise run ci-supply` puts the faces of every
font archive the supply names (its address `<name>.url`, its checksum `ci-<name>.sha256` and its faces'
`<name>-faces.sha256`) into a folder of the account's cache, which every task names to Typst as a font path, and the
Typst packages into the package cache that Typst reports, each checked against those lists and
[typst-packages.sha256](supply/typst-packages.sha256), synchronizes the locked test environment and installs the PDF
tools: it checks them, installing them from [brewfile](brewfile) where Homebrew exists. Supply that matches is kept. The faces and the packages live outside the checkout, whose
ignored files a runner may remove when a job starts, and the account's font folder is not written. A verification job
then runs the full proof, `mise exec --locked -- ethos prove --host --execute --full`, and keeps its report as an
artifact; a publication job runs `ci-artifacts` and keeps the PDF and the edition archive, and on a tag it also runs
`_read-pdf`, which stops the job unless the PDF's SHA-256 is the `[[release]]` entry's. Each publication job takes
its supply steps, rules, time limit, variables and artifact lifetime from the verification job of the same forge and
trust.

GitHub runs the jobs on the hosted macOS runner that `verification.toml` names, for pushes to its accepted and release
branches and to `proposal/` branches, `v*` tags, pull requests and manual dispatch; a full checkout carries the tags, so
a tag event builds that tag's edition.

Configuration and fixtures are trusted source inputs, not credentials or business data. A passing job is the full
proof, or the built artifacts, at that commit on that platform; it does not certify typography or approve an edition.
[Edition acceptance](../docs/publication-acceptance.md) is separate. The job records stay with each Forge.

## Supply

Homebrew owns the host installation; the tasks themselves install nothing and run the executors their environment
selects. `ci-supply` and `test-env` are the exceptions: `ci-supply` downloads the font archives and the Typst
packages into their caches, syncs the test environment and checks the PDF tools, and `test-env` syncs the locked test
environment. Mise binds the tools to the versions of [config.toml](../.config/mise/config.toml) through its lock.
Poppler supplies `pdfinfo` and `pdftotext` for the PDF checks. Where Homebrew is installed, [brewfile](brewfile)
declares it: `pdf-tool` checks its presence with Homebrew Bundle and runs the requested command in that bundle's
environment, and `ci-supply` runs `brew bundle install` when it is missing. Where Homebrew is absent, as on the CI
Linux guest, the system's Poppler package (`poppler-utils` on Debian) provides both executables on PATH: `pdf-tool`
requires them there and runs the command directly, and `ci-supply` only checks them, stopping with the package named
when one is missing. `pdf-tools-check` checks both executables before `test` and `bootstrap`. Homebrew auto-update is
disabled for these tasks. Neither Homebrew nor the system package locks Poppler's exact version.

Typst imports the packages that [packages.typ](layout/packages.typ) declares: Neat Book (the publisher package) and
fletcher (for the figures), with the packages they import. A first build may fetch these official packages;
[typst-packages.sha256](supply/typst-packages.sha256) pins every file of them, a test fails when the compile reads a
file it does not pin, and `ci-supply` fetches each package root it lists and checks every file.

The faces are declared once in [style.typ](layout/style.typ) (`declared-faces`), and a test holds the PDF to them:

| Family            | Use                                      | Supply                                                 |
| ----------------- | ---------------------------------------- | ------------------------------------------------------ |
| Noto Serif CJK SC | Chinese body text                        | Homebrew cask `font-noto-serif-cjk-sc`, or `ci-supply` |
| Charis            | Latin body text                          | Homebrew cask `font-charis`, or `ci-supply`            |
| Noto Sans CJK SC  | Headings, tables, figures, Chinese code  | Homebrew cask `font-noto-sans-cjk-sc`, or `ci-supply`  |
| DejaVu Sans Mono  | Code                                     | Embedded font of the locked Typst                      |
| Libertinus Serif  | Symbols in code that the code faces lack | Embedded font of the locked Typst                      |

The [font notices](rights/third-party-notices.md#authored-publication-fonts) distinguish standalone font files from
PDF embedding. The two supplies differ: `ci-supply` checks each face it places in its cache against the
`<name>-faces.sha256` manifest, while a face installed through a Homebrew cask is not checked against it, and the
test compares the PDF's embedded faces with `declared-faces` by family name, not by file hash. The code faces are
the embedded fonts of the locked Typst; the `pdf` and `render` tasks ignore system fonts (Typst's
`--ignore-system-fonts`), so a face installed on the host cannot take their place. A direct `typst compile`
without that flag can still pick up another file of a face, such as another release installed on the host, and
change wrapping and page count with identical source. The edition's date comes from its record once (`edition_inputs`: the version's dated
`CHANGELOG.md` section for a release, a draft's commit date) and sets the document date and the PDF timestamps.

## Reader spacing rhythm

The body uses aligned paragraph starts with the type size `body-size` and the baseline `body-line` of
[style.typ](layout/style.typ). A paragraph transition is one empty body line (`par-space`). The module's `space` relates
heading, note and table spacing; tables keep a compact row baseline, and notes keep body leading with a smaller
paragraph interval. No chapter overrides body leading.

Numbered chapters begin on a new page; sections stay inside their chapter. A short block moves to the next page whole,
and a taller one leaves at least the least part the layout declares on each page. Matrix cells, note margins and note
insets are multiples of `space`. A full-page look follows any change of the rhythm.

The contents group the chapters by the parts that `book/manuscript.typ` declares; no title or page number is copied by
hand.

## Page diagnostics

[diagnostics/page_diagnostics.py](diagnostics/page_diagnostics.py) reports a built candidate's pages: one ledger row
per chapter, the free body lines a page has left, the paragraph tails that would give up a line, and the layout
rules, from one evaluation of the book. The reports themselves are in [page_reports.py](diagnostics/page_reports.py);
the rules are written once, in [layout_rules.py](diagnostics/layout_rules.py)
beside them, where each rule names the facts, declarations and views it reads and the input package is
validated before the rule runs; `test_layout.py` runs the same table on its own build, so the report and the test
apply one reading of each. `just --justfile publication/justfile diagnostics`
prints the ledger and the rules together; `ledger` prints the ledger alone, or, given a ledger saved from an earlier
build, only what changed. Both refuse a PDF whose compile warned, since a layout that did not converge warns and
its page numbers are those of an earlier pass. Each report prints a human frame, or its JSON document with
`--json`; the ledger's output is a saved baseline in either form, and an earlier build's bare ledger still reads as
one. The ledger's `row N` is the ledger's row — the practice chapters, the closing and the appendices count — not
the printed chapter number. The report is a reading aid; it is not a substitute for `test`. How the repository builds and delivers the edition, and where each step is held, is
[one page](../docs/how-the-repository-is-built.md).

**Terms**

- **Supply** means what a build or check reads from outside the checkout: the tools Mise binds at the versions of
  `config.toml`, the Typst packages, the faces and the PDF tools; the packages and the fonts that `ci-supply`
  places in its cache are pinned by checksum, while the PDF tools and a face installed through Homebrew are not,
  and [Source CI](#source-ci) says how a runner gets it.
