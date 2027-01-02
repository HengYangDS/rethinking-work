# Changelog

All notable repository changes are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/), and versions follow
[Semantic Versioning](https://semver.org/).
[VERSION](VERSION) is the sole source of the repository version. PDF editorial
identity remains in [book/metadata.typ](book/metadata.typ).

Entries under Unreleased describe work awaiting a source release; they do not
claim editorial acceptance or public publication. From 0.2.1, a released
version's edition archive (the PDF and the exercises in one folder, with their
checksums) is attached to its release on the publication peer; a release does
not by itself claim editorial acceptance.

## [Unreleased]

### Changed

- The repository pins ETHOS `github:HengYangDS/ethos` at 0.3.0-beta.4 (`rebind-ethos-0-3-0-beta-4`): the pin and its
  linux-arm64, linux-x64 and macos-arm64 archive locks move from 0.3.0-beta.3.
- `book/README.md`, the comments in `book/metadata.typ` and one comment of `_recorded-date` in `publication/justfile`
  now say that a release edition is dated by the date the version's `CHANGELOG.md` section records, as `edition_inputs`
  reads it since the edition-date Change; no printed sentence or PDF byte changes
  (`openspec/changes/archive/2026-12-30-book-date-wording/`).
- `README.md` and `docs/how-the-repository-is-built.md` state what was measured on 2026-12-31: a fresh clone of the
  `v1.0.13` tag in the CI macOS ARM64 guest, after `mise install --locked` and `ci-supply`, built the release PDF byte
  for byte (`openspec/changes/archive/2026-12-31-independent-machine-qualified/`).
- `README.md` and `docs/how-the-repository-is-built.md` state what was measured on 2027-01-01: a fresh clone of the
  `v1.0.13` tag in the CI Linux ARM64 guest, with `TYPST_IGNORE_SYSTEM_FONTS=true`, built the release PDF byte for
  byte (`openspec/changes/archive/2027-01-01-independent-machine-linux/`); without the setting the guest's
  `DejaVu Sans Mono` 2.37 replaced Typst's embedded font.
- `.config/ci/pipeline.cue` gives the GitHub `publication` job a tag-only step that runs `_read-pdf`, so a tag's
  PDF built on the hosted runner must have the SHA-256 the `[[release]]` entry of
  `publication/acceptance/reviews.toml` records, and `_read-pdf` prints the matched hash; `ethos lane project`
  regenerated `.github/workflows/verify.yml`, which also brings the `jdx/mise-action` pin to the model's current
  commit. `publication/README.md`, `docs/how-the-repository-is-built.md` and `docs/publication-acceptance.md`
  state the check (`openspec/changes/archive/2027-01-02-ci-release-pdf-check/`).
- `publication/justfile` passes Typst's `--ignore-system-fonts` in `pdf` and `render`, so the build no longer
  depends on the caller's `TYPST_IGNORE_SYSTEM_FONTS`; on 2027-01-02 the macOS host built the release edition byte
  for byte with and without the setting, and `pdf 2 2026-12-30` on both CI guests with the setting unset gave the
  same bytes. `README.md`, `docs/how-the-repository-is-built.md` and `publication/README.md` state the flag as the
  tasks' behaviour instead of a condition (`openspec/changes/archive/2027-01-02-pdf-ignore-system-fonts/`).
- `publication/justfile` makes the PDF tools check portable: where Homebrew is installed `pdf-tool` keeps using
  Homebrew Bundle, and elsewhere it requires `pdfinfo` and `pdftotext` on PATH and `ci-supply` checks the system
  package instead of running `brew bundle install`. On 2027-01-01 the CI Linux ARM64 guest, a fresh clone of the
  `v1.0.13` tag with this `justfile` and its font and Typst package caches removed, downloaded the fonts and packages
  itself, ran `ci-supply` to completion with its `poppler-utils` package, and `pdf 2 2026-12-30` built the release PDF
  byte for byte (SHA-256 `543d69cf…`); `publication/README.md`, `docs/how-the-repository-is-built.md`, `SECURITY.md`
  and `publication/rights/third-party-notices.md` state where Homebrew or the system provides the PDF tools
  (`openspec/changes/archive/2027-01-02-linux-pdf-supply/`).

### Fixed

- A release edition is dated by the version's one dated `CHANGELOG.md` section, the date its release reading read, so
  a tag signed on a later day builds the PDF its own record names; the pre-tag reading build refuses a date the
  section does not record. The `v1.0.12` tag, read as a 2026-12-29 edition and signed at 00:18 the next day, could
  otherwise build neither its recorded PDF nor a release page
  (`openspec/changes/archive/2026-12-30-edition-date-from-record/`).

## [1.0.13] - 2026-12-30

### Fixed

- The two-column contents sets its entries apart by level: sections stand 3 pt apart, a chapter stands 6 pt above its
  first section and 12 pt below the entry above it, a part's row stands 16 pt below the entry above it, and every
  title keeps 8 pt before its page number. A chapter title and its page print at the declared contents size, part
  rows are set bold, and the column gutter widens to 32 pt (`openspec/changes/archive/2026-12-29-contents-spacing/`).

## [1.0.11] - 2026-12-29

### Changed

- The 结语 no longer restates the six parts: its third paragraph is deleted. The contents lists each chapter's
  level-2 sections under its entry in two columns, each with its page and linked to its heading. The whole-book
  comparison of opening and closing kinds rewrites the opening paragraph of chapters 8, 21, 23, 27 and 30
  and the closing sentence of chapter 6; the whole-book cold read's block and reread findings are fixed. The
  edition is 217 pages (`openspec/changes/archive/2026-12-29-closing-and-contents/`).
- The repository pins ETHOS `github:HengYangDS/ethos` at 0.3.0-beta.3 (`rebind-ethos-0-3-0-beta-3`): the pin and its linux-arm64, linux-x64 and macos-arm64 archive locks move from 0.3.0-beta.2, which brings the change-scope gate fix, the rebuilt-tag publication fix and the rule-derived selection reasons.

## [1.0.10] - 2026-12-28

### Changed

- Chapters 1, 2, 4, 5, 6, 7 and 8 of the book are rewritten to the same rules in every paragraph: a
  paragraph opens on what the reader needs and a sentence carries one colon. Tables, figures, the sample
  commissions and the recorded message are byte-identical; numbers, quoted words, limits, owners and
  references are unchanged, and the edition stays at 212 pages
  (`openspec/changes/archive/2026-12-27-deai-chapters-4/`).
- The four practice chapters and the closing (结语 and 后记) of the book are rewritten to the same rules in
  every paragraph: a paragraph opens on what the reader needs and a sentence carries one colon. Code blocks,
  commands, tables, notes, plans and labels are byte-identical; numbers, quoted words, limits, owners and
  references are unchanged, and the edition is 213 pages, one more than 212 because 协作的练习 runs to a
  sixth page (`openspec/changes/archive/2026-12-27-deai-chapters-5/`).

## [1.0.9] - 2026-12-27

### Changed

- The repository pins ETHOS `github:HengYangDS/ethos` at 0.3.0-beta.2 (`rebind-ethos-0-3-0-beta-2`): the pin and its linux-arm64, linux-x64 and macos-arm64 archive locks move from 0.3.0-beta.1, which brings the pre-push hook fix and the transform repair.
- Chapters 22 to 26, 28, 29 and 31 of the book are rewritten to the same rules in every paragraph: a
  paragraph opens on what the reader needs and a sentence carries one colon. Code blocks, commands,
  prompts and printed output are byte-identical; numbers, quoted words, limits, owners and references are
  unchanged, and the edition stays at 212 pages
  (`openspec/changes/archive/2026-12-27-deai-chapters-3/`).

## [1.0.8] - 2026-12-27

### Changed

- The repository pins ETHOS `github:HengYangDS/ethos` at 0.3.0-beta.1 and locks its linux-arm64,
  linux-x64 and macos-arm64 archives. The tools move to node 26.15.1, just 1.60.0, prettier
  3.10.3, ast-grep 0.51.4, oasdiff 1.46.0, Vale 3.33.1, Ruff 0.17.8 and uv 0.14.0, and the lock
  names python 3.14.11. The design rules take the shared derived-measures rule of the
  0.3.0-beta.1 paradigm. No command, book content or model pin changes
  (`openspec/changes/archive/2026-12-26-rebind-ethos-0-3-0-beta-1/`).
- Chapters 9, 14 to 19 and 21 of the book are rewritten to the same rules in every paragraph: a section
  opening names what the reader gets rather than the direction to read, a sentence carries one colon,
  and the closing of chapter 21 starts with the actions. Code blocks, commands, prompts and printed
  output are byte-identical; numbers, quoted words, limits, owners and references are unchanged, and the
  edition stays at 212 pages (`openspec/changes/archive/2026-12-26-deai-chapters-2/`).

## [1.0.7] - 2026-12-26

### Added

- The book's wayfinding aids: each part page lists its chapters and their titles; after a chapter's opening page
  the running head adds the section that runs on the page; each chapter's 上手 section is indexed under 上手 with
  the chapter's title. No chapter prose changes; the edition is 212 pages
  (`openspec/changes/archive/2026-12-25-reading-experience/`).

### Changed

- The `book-chinese-prose` Skill's rules for the book's Chinese change to the committee's findings on AI flavour:
  chapter openings and closings vary, a paragraph does not stamp a judgment, a sentence carries one main assertion,
  a rewrite leaves the fact pillars as they were, and the opening section of `references/composition.md` holds the
  voice standard taken from the book's own pages (`openspec/changes/archive/2026-12-25-deai-prose/`).
- Chapters 3, 11 and 30 of the book are rewritten to the new rules in every paragraph: chapter 3 loses its road
  map, its repeated 「称为」 and its stamped sentences; chapter 11 keeps every command, prompt and printed output
  and its scenario opening; chapter 30 folds its forty-character last section into the fairness section. Numbers,
  commands, quotations, limits, owners and references are unchanged, and the edition stays at 211 pages
  (`openspec/changes/archive/2026-12-25-pilot-chapters/`).
- Chapters 10, 12, 13, 20 and 27 of the book are rewritten to the same rules in every paragraph: chapters 10
  and 20 no longer close by announcing a count, chapter 13's calibration passage keeps its short sentence,
  and the four shared-environment points open on their names. Code blocks, commands, prompts and printed
  output are byte-identical; numbers, quoted words, limits, owners and references are unchanged, and the
  edition stays at 211 pages (`openspec/changes/archive/2026-12-25-deai-chapters-1/`).

## [1.0.6] - 2026-12-25

### Changed

- The `book-delivery` Skill names ETHOS 0.2.0, the version the repository pins, in place of 0.2.0-beta.15
  (`openspec/changes/archive/2026-12-24-skill-ethos-version/`).

## [1.0.5] - 2026-12-24

### Changed

- The repository runs ETHOS 0.2.0, the stable release that follows 0.2.0-beta.18, through the same bare GitHub pin and
  provenance check (`openspec/changes/archive/2026-12-23-rebind-ethos-0-2-0/`).
- The repository's tests take about a fifth less time on the maintainer's machine, with every check kept: the book's
  build starts with the run instead of at the first check that needs it, and the layout specimens no longer scan the
  host's fonts. No gain is shown on GitHub's runners (`openspec/changes/archive/2026-12-23-test-speed/`).
- The proof's test gate uses ETHOS's default hang guard of 600 seconds and declares none of its own. The 300-second
  guard it replaces was raised from 180 on 2026-12-23, when slow runs on GitHub had reached the earlier guard
  (`openspec/changes/archive/2026-12-23-test-guard/`, `openspec/changes/archive/2026-12-24-test-gate-default/`).
- Four tests state their contracts as equalities over the accepted set, and `AGENTS.md` names ETHOS's status output
  and the guidance path it reports (`openspec/changes/archive/2026-12-24-positive-contracts/`).

## [1.0.4] - 2026-12-23

### Changed

- The four scripts (`publication/acceptance/record.py`, `publication/supply/manifests.py`,
  `publication/diagnostics/page_diagnostics.py`, `exercises/templates/eval/model_ruler.py`) render every result,
  refusals included, through their presentation module: a human frame by default, a JSON document with `--json`,
  and a refusal as one problem (title, evidence, impact, fix); diagnostics go to standard error through a structured
  logger, and `model_ruler.py` writes one info line per call (`openspec/changes/archive/2026-12-21-r65-screen-surface/`).
- The repository runs ETHOS 0.2.0-beta.18, through the same bare GitHub pin and provenance check. Its profile
  accepts `[screen] modules`, so `.ethos/profile.toml` declares the two presentation modules:
  `publication/presentation.py` and `exercises/templates/eval/presentation.py`
  (`openspec/changes/archive/2026-12-22-rebind-ethos-beta-18/`).

### Fixed

- The page reports refuse a page number outside the built PDF as a problem, in JSON with `--json` and as readable
  text without it, instead of raising `IndexError` when the PDF comes from a different manuscript
  (`openspec/changes/archive/2026-12-23-page-range-refusal/`).
- The practice-pack tests build the reader environment without any inherited `PYTHON*` variable, so a full
  proof started from a shell that exports `PYTHONDONTWRITEBYTECODE` passes
  (`openspec/changes/archive/2026-12-23-reader-environment-python-vars/`).

## [1.0.3] - 2026-12-21

### Fixed

- The exercise queries give each case's answer on its edge rows: a mapping without an owner, a one-sided entity,
  duplicate universe and snapshot rows, another event date, and a close empty in A; `tests/test_exercise_edges.py`
  holds each query on a copy of its case, and each test fails on the earlier queries. The two recorded session
  queries are corrected in place: the stronger session's query takes its event dates from the batch and judges the
  point-in-time side absent by the picked row; the lighter model's query keeps the event date of a security without
  an available version. The session README records the three corrections; on the case's data two of them show and
  the comparison labels of S04 and S05 change (`openspec/changes/archive/2026-12-20-review-remediation/`).
- The reconciliation of a key present on one side only takes its difference against zero (500, not NULL), as
  `tests/test_printed_answers.py` holds.
- `exercises/templates/eval/model_ruler.py` names its host-call limit `ASK_TIMEOUT` and refuses a `runs` path that is
  not a directory; `tests/test_model_ruler.py` covers the shared output bound, the timeout's reason and that refusal.
  `tests/edition.py` sends the compile's diagnostics to a scratch file so a verbose compile cannot block while the
  evaluation runs, and stops the compile at once when the evaluation raises, keeping its own error.
- `LICENSE` carries an attribution block above the official CC BY 4.0 legal text and letters the inner lists of
  Sections 2(a)(1), 2(a)(5) and 3(a)(1) A., B. and C. as the published licence renders them, so the text's own
  reference to Section 3(a)(1)(A) resolves.

### Changed

- `publication/acceptance/record.py` owns the record's fields, value shapes, coverage rule and release trimming, and
  writes the record: `record-review` and `record-release` keep a record only when `tests/test_acceptance.py` passes
  and restore it when the check fails or cannot start; `release_pdf` refuses a release entry that lacks a field.
  `publication/supply/manifests.py` reads the font and package manifests, verifies every downloaded and unpacked file
  against them and fills the caches only with files that match; `ci-supply` extracts an archive only after it
  verifies.
- The layout rules read one validated facts bundle: every rule names the facts, declarations and views it reads, and
  `validate` refuses a missing or malformed input by name; `body_top` refuses an empty breaks list, and the
  paragraph-start rule compares pages with the set of opening pages again
  (`openspec/changes/archive/2026-12-20-review-remediation/`).
- The edition archive fills its reader notes by literal string substitution and refuses any `@...@` placeholder it
  does not declare; a build is accepted as a checkout's edition only when its recorded inputs equal that checkout's.
- The prose gate test reads the governed globs and block patterns from `.config/checks/vale/vale.ini`; the `[*.typ]`
  section and the skip patterns admit nested brackets, three style rules cover the forms their comments describe, and
  a comparison with 轻 such as 更轻的模型 is flagged like 轻的模型.
- `.config/ci/verification.toml` gives the reason the GitHub hosted macOS runner reads each value, the publication
  job's artifacts carry their names, `.ethos/profile.toml` gives two proof gates their timeouts, `pytest.toml` notes
  that a bare run without `--rootdir .` collects no tests, `.gitignore` and `.gitattributes` match the coverage
  outputs and the licence text they declare, and the `[[commands]]` note in `publication/acceptance/reviews.toml`
  names the reader-notes tree it keys on. The guides and the tests' README name the layout rules without their
  former count and describe the supplies module and the exercise-edge tests.

## [1.0.2] - 2026-12-20

### Changed

- The repository publishes through one peer. The GitLab peer, its CI surface and the runner prerequisites it declared
  are retired, and GitHub runs the full proof and builds the edition's artifacts. A
  release keeps its form: one signed tag, one archive, its SHA-256 list and one release page per version.
- ETHOS is selected through the bare GitHub pin `"github:HengYangDS/ethos" = "0.2.0-beta.15"` with
  `locked_verify_provenance = true`, in place of the `http:ethos` table copied from the release's packet, which
  ETHOS reads as an adoption conflict. The version does not move; a locked install now checks each archive against
  the release's GitHub attestation as well as its checksum, and a machine without access to the GitHub API fails at
  bootstrap (`openspec/changes/archive/2026-12-16-ethos-github-pin/`).
- The changelog states product changes again, as it did after 2026-11-26: the entries from 0.2.9 to Unreleased keep
  their corrections and drop the account of how each edition was checked, which the release notes, the review record
  and the Changes hold. Nine Changes cited twelve times at the paths they had before they were archived take their
  archive paths, and the seven citations of local evidence under `build/evidence/` go: of the file's 24 citations of
  Changes and local evidence, 19 could not be followed in a clone. `CONTRIBUTING.md` states the rule beside the step
  that governs an entry's facts, and `tests/test_front_door.py` fails while the changelog cites a Change anywhere but
  at its archive folder, or any record under `build/evidence/`
  (`openspec/changes/archive/2026-12-16-changelog-product-record/`).
- The five layout rules that the page report applies to a built PDF are written once:
  `publication/diagnostics/page_diagnostics.py`, renamed from `page-diagnostics.py` so that it can be imported, holds
  them with the document facts and declarations they read, and `tests/test_layout.py` calls the same functions on its
  own build. The report no longer skips a page ended by a `<page-turn>` label, which no source sets, and a page's foot
  is found in one way; the report prints what it printed before
  (`openspec/changes/archive/2026-12-16-layout-rules-once/`).
- The page ledger ends a chapter before the next part's title page or the colophon, which it had counted as the
  chapter's last page, and refuses a baseline whose row names another chapter. `render` builds the candidate's own
  edition and removes the previous render's pages. `pdf` builds the release edition of a given tag date for the
  release reading, and `release-assets` stops unless the tag's PDF is the one that reading recorded. The model
  ruler's tests return, and the unread `inputs.json` and the README's nonexistent `mise run build` go
  (`openspec/changes/archive/2026-12-16-audit-fixes/`).
- A model ruler `--ask` run removes every `.sql` file in `./runs` before it writes its own queries, so the queries there
  are the ones its `results.tsv` reports (`openspec/changes/archive/2026-12-16-ruler-clears-runs/`).
- The prose check reads every sample box, figure description and table cell but a speaker's quoted words: its one skip
  pattern held a comma, at which Vale split it into a second pattern that skipped every `[…])`. Three word rules pass
  the ordinary words that hold a replaced word's characters (可能碰到, 开头一段, 承担着, 先练一下), and the reference
  rules reach any appendix letter and a ninth practice. A week range such as 第 2～3 周 keeps its unit on its line, with the
  reading-paths table's first column narrowed so the book keeps 200 pages, a lead-in that ends with a quotation mark and a colon stays with its block, and figure 7 fits the text block. Coverage
  reads the model ruler, which a test runs, and a test holds the release hash check
  (`openspec/changes/archive/2026-12-17-second-audit-fixes/`).
- The prose check reads the prose after a pack command block, which its closing fence had hidden up to the next code
  block (40 lines), and the figures' text in `diagrams/`. 担着, 头一 and the practice reference pass 分担着, 负担着,
  重担着, 回头一看, 念头一次次, 先练一练手 and 苦练一年, and 头一 is found as an ordinal. The loose-line check measures a
  word holding more than one ideograph again, and one sentence of chapter 18 is reworded so its line no longer opens;
  the split-code check finds a heredoc split with its last line alone and a split whose last line shares its first
  characters with another line. The unused hatchling build tables go
  (`openspec/changes/archive/2026-12-17-third-audit-fixes/`).
- The split-code check reads a page's body lines only — the lines after the running head, with a last all-digit
  line dropped — in the block and parted-command scans and follows a split block's lines onto the next page, so
  a last output line of `1` is not matched to the first page's footer and a continuation page's `echo EOF` is not
  taken for the closing line. The loose-line check measures a two-ideograph word; the prose check's pack-code
  skip ends at the first closing fence whatever whitespace stands around it; 头一 passes after 下, and the
  practice rule passes 多练一点 and reads words beginning 回 such as 回测 as references. The archived
  `third-audit-fixes` proposal, design and spec delta are corrected where their wording contradicted the code
  (`openspec/changes/archive/2026-12-17-paid-review-fixes/`).
- The split-code check matches a block line only where the printed line starts it, and looks for each block
  after the last line of the block before it on the same page, so a lead-in sentence that names the command or an
  earlier block opening with the same line no longer hides a thin split, and a command whose first-page line wraps
  and ends in a continuation, with the rest on the next page, still counts as parted. The prose check flags a
  half-width parenthesis pair around Latin letters before a Chinese character (智能体(Agent)的) unless a letter, digit, underscore or `#` precedes it, and 大半 at the end of a heading
  or a list item, and the archived `paid-review-fixes` proposal and `third-audit-fixes` design state the 头一
  rule as the spec does (`openspec/changes/archive/2026-12-17-fifth-audit-fixes/`).
- A whole-repository review of the book, exercises and specification prose at 0219016 is answered. Practice
  blocks clear the directory they name before copying into it or work in one they create, and remove only what
  they made. The scheduled-check practice's `reconcile.sh` treats a missing query, an empty result, a missing
  calendar, a non-trading day, Windows line endings and a failed model run as distinct outcomes, and its example
  job `check-output-practice.sh` is not written over an existing script; `check.sh` reports an absent project
  directory with exit 2. The exercise queries take keys by presence, the highest revision by revision and row
  number, a suspension's carried close and the split product exactly, and one event per day; the export skill
  compares staged and unstaged changes, names the version it tested, and reports conventions and what it did
  not check, printed in the book character for character. The text corrects a wrong pronoun, an ASCII quote, the
  sample-size estimate, a missing statement of what an assessment tier means, the standing chapter's cutoff and
  revision rules, the runs table's legend and counts, three figure edges, the template brief's sections, and
  claims stronger than their evidence; `model_ruler.py` bounds a child's output and reads a failed call as
  failed. Seven specification scenarios match the behaviour they describe. The declared page ceiling
  rises from 200 to 210 (`openspec/changes/archive/2026-12-17-manuscript-spec-fixes/`).
- The diagnostic checks, acceptance records, Vale rules, publication recipes and configuration that the
  whole-repository review and the delta review of `fifth-audit-fixes` found wrong are answered. The split-code
  check skips a whole multi-line block on its first page, matches a block line only where the printed lines
  read it whole, follows a block across three pages and leaves the cursor after its last printed line;
  `--input` values on either side of the command reach Typst, and a ledger row whose first field is not a
  digit or whose pages lie outside the PDF is refused by name. `page_diagnostics.py` splits by ownership into
  `pdf_pages.py` and `layout_rules.py` to stay under the code-size ceiling. The acceptance record writer reads
  indented blocks, refuses a malformed or wrong-shaped record, refuses a comment in a record and writes
  through a temporary file renamed over the record; its tests require 64 hex digits for a release PDF, count
  an equal `read` timestamp, include `tests/test_exercises.py` in the commands-review identity and count a
  release tag only on `main`. The prose check covers the exercises and publication notes, maps `有权的人`,
  `拍板的人`, `有权决定的人` and `评审的人` to the terms the style holds and stops flagging `主题::键`; the
  reading brief adds a sixth lens for machine-made wording, and the `Chinese prose` requirement states it.
  The justfile records each compile's inputs and dependencies, `edition_inputs` reads a tag's date only
  through its signature block, `release-assets` clears its output first and stages its archive in a per-run
  directory. The rights notices state what their sources grant and name the language icons the edition
  prints; the contributor docs and `.agents` Skills describe the repository as it is; tests close the gaps the
  audit named, a failed test build removes its temporary folder, and the pytest configuration stays at its
  `.config/checks/pytest/pytest.toml` carrier, which the justfile passes explicitly, with its comments corrected
  (`openspec/changes/archive/2026-12-18-check-fixes-2/`).
- The layout helpers do what their comments state and keep what they mark: a lead-in that opens inside an element
  with an opening mark takes back its half cell and steps as any other lead-in; the paragraph directly before a
  chapter's closing sticks to it — and only that paragraph — so a closing that follows a paragraph stays on that
  paragraph's page; `tabref` refuses a column heading or footer cell as a row, `figref` requires one mark on an
  image figure, and `book-index` fails when a subentry's parent entry has no sort key; and the `chapref` comment
  names `chaprun` and its output. The Hermes kanban walkthrough checks `hermes cron status` and stops a running
  gateway before creating a card, pauses or removes model-calling cron jobs before the real dispatch, checks the
  gateway again after the exercise, and lists the events in the order they are recorded, `completed` before
  `worker_result`. The model ruler refuses a `runs` folder that is a symbolic link before removing or writing
  anything (`openspec/changes/archive/2026-12-18-layout-book-ruler-fixes/`).
- The residual findings of the whole-repository review of 2026-12-17 are answered outside the manuscript. The
  diagnostics fixture places a part page before its last chapter and ends with a colophon, so both page queries
  decide a chapter's last page, and seeds a paragraph whose second line, `中。`, stands alone on its page under a
  line that opens with `“`; tests rebuild
  copied fixtures to show `open-most`, `opening-marks` and `body-size` are read from the layout, and
  `tests/test_pdf_tools.py` runs `pdfinfo` through `pdf-tool` under the failing stub as well as `pdftotext`.
  The `edition-delivery` spec moves the practice-archive scenario to `One versioned edition archive`, states the
  front page's address scope and archive-name forms and what a declared change reaches, renames the errata
  requirement to require the edition's version, page, text as printed and correction as the issue page's only
  route, and states the citation forms its check reads. `.github/ISSUE_TEMPLATE/config.yml` disables blank
  issues, and `tests/test_front_door.py` holds the form's four required fields, that configuration, the template
  folder's contents and citations anywhere in an inline code span or link target, forge prefixes included, with a
  fragment, query or sentence punctuation dropped. The `ci-*.sha256` manifests name the
  supply task's work folder; Prettier parses `*.cff` as YAML; Ruff is declared and locked, run by a `lint` recipe
  in `check`, its import classification fixed, and `target-version` held to the Python line; the
  practice-reference rule passes counts, word forms and 教练, and its cases hold a bare count for every excluded
  measure word and digit; three diagrams give the chapter's three paragraphs, draw the context's middle source through one
  vertex, and name the helpers' wide boxes' width with the hand-off edge starting at its node
  (`openspec/changes/archive/2026-12-18-audit-residual-fixes/`).
- The remaining medium and low findings of the whole-repository review of 2026-12-17 are answered outside the
  manuscript. The page report names a tool it cannot run and keeps a split block's least part in whole lines; the
  acceptance record writer refuses a table that does not start on a `[[` line and a review read without a UTC offset.
  The edition archive refuses a PDF built with inputs other than the checkout's. The test helper resolves the PDF tools one name at a time, reads Git's file list as bytes, keeps a failed build
  for every caller and gives the compile only what is left of its minute. The tests hold what their descriptions
  say: Linux and Windows home directories as well as macOS ones, a background start on a block's last line, every
  registered job with its removal in the same chapter, repeated table heads under 表 N（续）, the index in its sort
  order, part pages that print their number and name, and the edition archive's dates; the printed-code checks move
  to `tests/test_printed_code.py`, and `tests/test_skills.py` holds the Skills' activation record to the files it
  names. A test that held an absence now states the whole result: the chapters a report lists, the reader's Python
  settings, a released note as its draft with the release named, the part pages as the numbered parts. The Vale
  rules name only the decided forms, Arabic chapter and part numbers among them, and the words the prose uses that
  hold one, 更强的模型, 大半年 and 评审的人, are declared exceptions; `tests/test_prose_gate.py` holds each exception
  to its rule and to the prose, and each fence line of the Typst sources to a shape the prose check skips. The ruler
  diagram is redrawn without a crossing, the reconcile diagram's two set-aside arrows say what each sets aside, and
  the work-loop diagram's comment states its layout (`openspec/changes/archive/2026-12-19-audit-medium-low-fixes/`).
- The review points of 2026-12-17 that lay in the manuscript, the layout and their specifications are answered. Three
  printed commands stop at their first failed step, and the sandbox probe tests its working directory alone. The
  text agrees with what it restates: a draft follows a version only when the version's tag is in its history, the
  part pages read their chapter spans from the parts' files, and a question in the prose takes its number from its
  label. The memory practice keeps the key out of the terminal that starts an agent and deletes only the bank it
  made; the sandbox, catch-up and session lookups state their conditions. In the layout, a part row stays with its
  first chapter, an arrow sets its own label, a figure box is refused emphasis with quiet, and a week count or a
  range keeps its unit. The page report names a split code block that the layout keeps whole. The model ruler
  requires both briefs and reports a missing DuckDB; `tests/test_printed_answers.py` runs the answers the book and
  the pack print for a changed input, and the tests read the notice's Neat Book version from the layout and the
  contents' part pages from the PDF. The specifications of the layout, the manuscript, the exercises and editorial
  acceptance state what their checks hold (`openspec/changes/archive/2026-12-19-reserved-point-fixes/`).

### Fixed

- The exercise chapter on collaboration says the assessment folder holds three sets of questions, as appendix A
  lists them; it said two.
- The part-page map of the agent part gives property six (要求含糊时，先做后问) chapters 11 and 17, as the
  property's own text does; the map named chapter 13 (boundaries).
- The agent chapter says to tell which layer an error lies in (先要分清错在哪一层); it read 分清出.
- The first-session chapter tells the reader to delete the files the agent added after `git reset --hard base`,
  which leaves untracked files in place.
- The Codex commands in that chapter are numbered by their printed lines (third to sixth); the second is
  `echo "$f"`, which prints the record's path.
- The context chapter's check of what the agent received at startup names the later `jq` that prints the
  `instructions` line beside chapter 10's tool-call `jq`, which cannot show it.

## [1.0.1] - 2026-12-16

### Changed

- The passages that quote a tool follow the releases the host ran on 2026-12-14: the tool map's version cells and
  header, the `aigw status` excerpt of AIGW 0.18.2 with the paragraph that reads its marks, the boundaries chapter's
  account of Codex's network row in `workspace-write`, and the `hermes cron runs` block, which quotes a run of that
  day. The map's header names the day the versions were read, and the runs' records name each case's versions
  (`openspec/changes/archive/2026-12-15-tool-release-anchors/`).
- `openspec/specs/reader-exercises/spec.md` states one requirement for a hands-on instruction: it gives the
  prerequisite it assumes, the command or step that produces the result it prints, the wording it asks the reader to
  write printed verbatim, and a block that leaves the state its printed output depends on
  (`openspec/changes/archive/2026-12-14-exercise-run-fixes/`).
- Twelve passages that could be misread are reworded, and a table or figure reference is no longer parted from its
  number across a line.

### Fixed

- Seven places where the printed text could not give the printed result: the condition that
  hides `AGENTS.md` from a session started inside the home directory, the command that opens the compaction summary,
  the credential sentence the scanner judges safe, the hook's disabled state, the command that shows what
  `work/export.py` became, the database block's second run, and the models a host can use
  (`openspec/changes/archive/2026-12-14-exercise-run-fixes/`).
- The saved provider token is named as the prerequisite of the host's `aigw status` row, the host's memory figures
  are qualified by quantization, and where the twenty-three steps that need a host session or a model call, run on the
  book's commands, differed from the book's printed result, the passage that showed it is repaired
  (`openspec/changes/archive/2026-12-14-release-1-0-1-corrections/`).
- Passages that ran against the book's evidence, or were long-winded where one sentence would do, are rewritten in
  chapters 9, 13 and 18 and in Appendix D.
- Four errors: in chapter 9 a promise that the end-of-chapter run shows a local model's memory use, which the book's
  own figure says the number need not equal; in chapter 13 a passive whose agent was a list; and two sentences in
  chapter 9 that carried two colons each.

## [1.0.0] - 2026-12-14

### Added

- `.github/ISSUE_TEMPLATE/errata.yml` gives a reader one form for an error in a released edition, requiring the
  edition's version, the page, the text as printed and the correction; `SECURITY.md` names GitHub's private
  vulnerability reporting as the route for a security problem, with what to report and the one-maintainer limits. The
  front page's errata row names the form and the four fields, and `tests/test_front_door.py` holds the form to the
  edition version and page its requirement names.
- `CITATION.cff` gives the citation GitHub offers as "Cite this repository": the book, its author, the released
  version with its date and release page; the file also names the repository and the licence. The `citation` task
  writes it from its form, `publication/citation.cff`, and the declarations of `book/metadata.typ`, `VERSION`, the
  version's Changelog section and `pyproject.toml`; a release runs the task, and `tests/test_front_door.py` fails
  while the committed file differs from what the task writes.
- A built edition's page report is one module, `publication/diagnostics/page-diagnostics.py`, with the task
  `diagnostics`: one ledger row per chapter, the free body lines a page has left, a page range's paragraph tails, and
  the five layout rules `test_layout.py` checks, from one evaluation of the book and one read of each of the PDF's
  page boxes and text. It replaces four host scripts that a clone of this repository could not run, and
  `tests/test_diagnostics.py` holds it to a three-chapter fixture built twice.
- `docs/how-the-repository-is-built.md` states the path from source to a delivered edition, each step with the owner
  that holds it and the reason it is held there; `docs/README.md` indexes the guides.
- `.config/checks/ruff/ruff.toml` declares the Python format and lint policy at the first path the format check
  reads, so the module and the tests are formatted to this repository's own policy instead of a default written for
  a library; the lint rules are what a person running ruff meets, since the proof's static-analysis gate selects its
  own.
- The review record has a writer, `publication/acceptance/record.py`, with the tasks `record-review` and
  `record-release`: a reviewer's fields are appended as written, and a release reading
  replaces the last one and drops the reviews read before this release's trees; the record is restored when
  `tests/test_acceptance.py` then fails. `ledger` prints the chapter ledger, or only what changed against one saved
  from an earlier build, and `release-assets` builds the edition on a checkout of its tag, puts its archive and
  `SHA256SUMS` in `build/artifacts/release/` and prints the release's title. They replace scripts outside Git that a clone could not run; `tests/test_record.py` holds the
  writer (`openspec/changes/archive/2026-12-13-delivery-tasks/`).

### Changed

- `pdf` takes the number of threads Typst lays the book out on, removes the previous PDF before it compiles and keeps
  the compiler's messages beside the PDF; `diagnostics` and `ledger` refuse a PDF whose compile warned
  (`openspec/changes/archive/2026-12-13-delivery-tasks/`).
- In the guides, the rule-reading section separates a specification's
  requirement from a guide's procedure and says what **Applies to** binds; a sentence is located by its words or
  its chapter, and the status command reads one way; the README names the install step, the `mise run` verbs and
  the face casks, and `how-built` names the Python line's `requires-python`, the pipeline rewrite, a package or
  face upgrade and the npm lock; the acceptance guide routes to all four condition sections and says who
  qualifies and who approves; the guide is called "Edition acceptance" everywhere, and **Release edition** joins
  the terms.
- The contributor guidance follows the content pattern that the Data Department Work Guidelines state: the four
  guide layers are declared once with one owner each, the three guides that carry rules open in one grammar,
  `CONTRIBUTING.md` states how to read a rule here and cites that text by link without copying a sentence, the
  cross-page terms are held once, and the release steps, build commands and retention rules are each stated once.
  The trial is the second repository the pattern's request waits for; the pattern's owner after it is ETHOS, and
  this repository then inherits it from there.
- The repository runs ETHOS 0.2.0-beta.15, whose root catalog admits `CITATION.cff`, bound from the release's own
  declaration: the `[tools."http:ethos"]` table holds its rows for linux-arm64, linux-x64 and macos-arm64 with their
  checksums (`openspec/changes/archive/2026-12-13-citation-file/`). ETHOS's own releases are admitted once published;
  every other tool and package keeps the 24-hour release age.
- The guides and `CONTRIBUTING.md` write their front matter in ETHOS 0.2.0-beta.15's vocabulary: `state: canonical`
  in place of `active`, and no `canonical_for` relation, which that release retires
  (`openspec/changes/archive/2026-12-13-citation-file-follow-ups/`).
- The release procedure gives the note that opens a superseded release's notes one form, in Chinese and English:
  the edition that superseded it, with its date, and the forge's own address of its latest release, which stays
  true as later editions follow. The pages of 0.1.0 to 0.2.12 on both forges were rewritten to it; they had
  carried three wordings, and the first sent readers to 0.2.3 as the latest edition.
- `mise lock` now carries the `linux-arm64` checksum and URL for each of the nine tools it locks per platform —
  ast-grep, duckdb, oasdiff, just, node, python, typst, uv and Vale — beside their linux-x64 and macos-arm64 rows;
  ETHOS already carried its own. `pyproject.toml` declares `license = "CC-BY-4.0"` in place of
  `"LicenseRef-CC-BY-4.0"`: 0.2.0-beta.15 reads one declared SPDX expression without restricting the licence's kind —
  the licence-agnostic check the 2026-12-04 licence Change waited for — so the standard identifier replaces the
  private reference. The 0.2.0-beta.15 declaration itself arrived with
  `openspec/changes/archive/2026-12-13-citation-file/`, whose entry above states it; this entry moves no pin. No book,
  publication, supply or test file changes.

### Fixed

- The four script tasks of `publication/justfile` run under `/bin/bash`, as their first lines meant: just ran a
  `[script]` recipe with `sh -eu`, its default `script-interpreter`, and read the shebang as a comment, so the tasks
  ran under `/bin/sh`, which is bash only on macOS. `just --list` shows each task's whole summary, where five showed
  half a sentence and `ci-supply` its second sentence (`openspec/changes/archive/2026-12-13-citation-file-follow-ups/`).
- The coverage policy measures `publication`, the folder the diagnostics module lives in: the behavior gate
  runs the module through its tests as a subprocess, and the proof had left it unclaimed, so the quality
  obligation for behavior could not be proven.

## [0.2.13] - 2026-12-12

### Changed

- The callout that gives the five lines of a cycle's goal is titled 「目标模板」, not 「目标卡」: the
  card-noun construction the earlier edition removed is gone from the callout too, while the other uses of
  「卡」 keep naming the tools' own objects, a kanban board's cards and a gate that stops a release
  (`openspec/changes/archive/2026-12-11-editorial-wording/`).

## [0.2.12] - 2026-12-11

### Changed

- The book's structure and argument are reworked (`openspec/changes/archive/2026-12-09-structure-and-argument/`). Each
  numbered part opens on a title page with its number, its name, the question it asks, its chapter span and a reading
  hint; the last part is named 人本身, and part three's page maps the model's six properties to the chapters that answer
  them. Four reading paths follow the contents, and Appendix A closes with one exercise that joins delegation,
  checking and handoff. The sixteen 做法清单 cards are numbered in reading order from one counter and listed by name in
  the index, which also gains 带宽, 核对清单 and other terms readers looked for; a colophon page takes the licence, edition
  and font rights from the contents page's footer. The book states where its argument stops short of organisation
  design, checks attribution before it appraises, keeps appraisal apart from reward, and adds a five-line goal card, a
  table of three criteria and a table of team measures. Each practice group declares its time and completion mark, and
  the evaluation ruler scores three tasks, each against a standard written before the run. The closing numbers its
  four predecessors; the growth of part six is left to the next edition. `tests/test_publication.py` checks the part
  pages, the checklist numbers and the practice plans. The edition stays at 200 pages.
- The development and CI toolchain moves to its latest stable releases at least a day old: oasdiff 1.42.0,
  Vale 3.30.0 and uv 0.13.13 in mise, Mise 2026.12.5 and `jdx/mise-action` v5.3.0 in the hosted jobs, and
  coverage 7.18.0 in the test environment. Python stays on its 3.14 line.
- Three passages are corrected: the placement paragraph's closing sentence
  gains the condition under which a terminal Claude Code session inside the home directory does not read the
  repository's `AGENTS.md` when `~/.claude/CLAUDE.md` is present (and notes that the desktop app reads both);
  the context chapter's practice session step gains a parenthetical for readers who have that user file; the
  orchestration chapter's helper-miss sentence names the second cause alongside the agent-type cause.
- The prose follows the 0.2.11 re-run where its output differed from the book. The instruction-file rule now says the
  terminal reads one of the two kinds, that the user-level `~/.claude/CLAUDE.md` is on the same chain when the session
  starts under the home directory, and that the desktop app loads both; the context and walkthrough practices move to
  `/tmp` so the printed commands reproduce with that file present; the `instructions` explanation and the tool map's
  `AGENTS.md` row follow; the memory chapter reports the observation's delay as the two observed outcomes. The
  appendix records the re-run as a sixth kind.
- The repository is licensed under CC BY 4.0 from this change on. `LICENSE` holds the official legal text, `pyproject.toml` declares `LicenseRef-CC-BY-4.0`, and the README and the rights notices name it, with the holder. Editions 0.2.x already released keep their MIT grant, and the README says so. The printed edition note and the archive note still named MIT at that point; the rebuild below names CC BY 4.0.
- The pinned tools move to their current stable releases: Node 26.14.0, prettier 3.10.2, uv 0.13.12 and ETHOS 0.2.0-beta.13; Typst 0.15.1 was already current. The Python line stayed 3.12 until the rebuild below.
- The Python line moves to 3.14: `requires-python >=3.14,<3.15`, a re-resolved `uv.lock` and the Mise lock's
  3.14 release. The printed edition note in `book/front-matter.typ`, the pack description in
  `book/back-matter.typ` and the archive note in `publication/notes/archive-start.zh.txt` name CC BY 4.0.
- The repository runs ETHOS 0.2.0-beta.14, from the release's own declaration: the `[tools."http:ethos"]` table
  holds its linux-arm64, linux-x64 and macos-arm64 rows, each with its checksum, and the Mise lock pins all three
  (`openspec/changes/archive/2026-12-09-rebind-ethos-beta-14/`).
- `AGENTS.md` opens with the paradigm's declared paragraph, word for word, so the ETHOS 0.2.0-beta.14 audit
  reports no `agents-entry` gap; the repository's own heading and three paragraphs stay its own, and the paragraph
  this replaces said the same in other words (`openspec/changes/archive/2026-12-09-agents-entry-paragraph/`).
- The book now names a capability reached through MCP 工具 in every chapter, uses 删减 for what RTK does so that 压缩 keeps
  its one sense, spells out the three counts instead of using them as a name, and calls the model that drives an agent
  大模型 in every chapter. Seven chapter closings no longer open with a frame that announces what will change or how many
  points follow. The edition stays at 200 pages and keeps its layout rules
  (`openspec/changes/archive/2026-12-06-cold-read-revisions/`).
- The moment a dataset is restored to is 时点, the field's own name, in place of the coined 截止时点. The glossary, the
  index and the reconcile figure follow, and `decided-terms.yml` now refuses 截止时点 beside 冻结时刻 and 截止时刻.
- Further wording on the 120 revised pages is corrected; among the changes, the semble passage names the service
  that keeps the index instead of claiming memory, and the checklist lets 核对 govern three items rather than
  repeating it, which costs no line and keeps appendix B at two pages. A slip the revision introduced is corrected:
  two standard deviations of the 16 points stated in the same sentence are 32, not 30. The edition stays at 200
  pages.
- A value's own availability is 可用时间, and 时点 keeps the moment a dataset is restored to. Collapsing 截止时点
  into 时点 had left chapter 6 defining 时点 against the glossary's use of it, so that p.36 could be read as
  「不晚于它自己可用的时刻」; eight sentences follow the split. The conclusion box on p.104, which is the deliverable
  to the researcher, accounted for five of the six securities and not S04; it now says S04 had no value and that the
  brief did not settle that case. The ruler passage says 值 on both sides of its comparison, and the semble passage
  names what the service keeps — 「服务保留的索引也越大」 — where it had repeated the sentence above and stopped at
  quantity.

### Fixed

- The archive's reader note sent readers to the foot of the last contents page for the third-party licences. This
  edition moved them to the colophon, the book's last page, and the note now points there.
- Nineteen errors are corrected, and with them every place of one kind: the seven figures that stood before the
  paragraph naming them now follow it (`openspec/changes/archive/2026-12-10-sample-corrections/`).
- Eleven more errors are corrected: two cache fractions in the form of the multipliers beside them, two 顿号 between
  conditional clauses, the compaction check, the tool-call lead-in, the memory-clue date, the two read-only settings
  named apart, the probe sentence's scope, the figure-8 reference, a question's punctuation, and 「只有委托不同」.
- Four more errors are corrected: the `default` mode's asking now carries the allowlist condition wherever the book
  states it, 「每组只改一处」 states the two further differences, the printed `cd` line drops the quotes that stop the tilde
  expanding, and 「（告诉谁见下文）」 takes its comma.
- Ten more errors are corrected: two boxes of the ruler figure set their titles and last lines inside their frames,
  the part's reading hint names chapter 26, 「分担」 becomes 「承担」, the six-question sentence no longer lists four of them,
  one review sentence stops making a count the floor of a result, a second colon becomes a full stop, the fifth of
  five questions matches the table it points at, 「九成」 gains its base wherever the book states it, and the three
  abilities are said to decide cognitive density.
- Nine more errors are corrected on pages 6–47, 121–123 and 175–179:
  chapter 1's reader compared 数据, not 行情; the invented number and the computed one, not the two answers, are what
  cannot be told apart; chapter 31 points back to its own earlier section for 担得起; and six commas replace missing
  pauses or 顿号 between clauses.
- Page 61 prints this edition's graph counts, 27 files, 122 nodes and 383 edges, where it printed the 0.2.11 pack's.
- Three more errors are corrected: the question mark missing inside the quotes (p.120), the 顿号 before an appositive
  (p.129) and the 顿号 between two clauses (p.164) (`openspec/changes/archive/2026-12-06-sample-corrections/`). The
  code-review-graph count in `context.typ` prints what the pack yields now, where it printed a count the pack no
  longer gives.

## [0.2.11] - 2026-12-04

### Added

- Five figures join parts 4 and 5, which carried one between them: how a check covers the errors it knows while
  a new error needs a person to recognise it and make it a check (chapter 16), a long task done in batches with a
  checkpoint against the goal written at the start (chapter 18), what goes out to helpers and what comes back
  (chapter 20), the three parts of the ruler (chapter 21), and the four layers an experience can rest in with the
  three levels of remedy (chapter 26). Each is drawn once from a source in `diagrams/`, with a caption and an
  alternative text; the book now has twelve figures and the edition stays at 200 pages.
- README.md places a reader's section in Chinese before the contributor sections: the book's title and author, where
  the latest edition is downloaded, how to report an error, how to cite the book, where the exercises, the conditions
  of the book's runs and the grounds of its main conclusions are, where a contributor starts, and the licence.
  `tests/test_front_door.py` holds the section to its sources: the release and issue links, and the names it repeats,
  to `book/metadata.typ`; the archive's name to `publication/justfile`; and each linked path to the files Git tracks.
- The edition archive carries `LICENSE` beside the PDF; the folder's note lists it with what it covers and the
  third-party limit, and appendix A lists it among the folder's contents; until now the licence's text stood only
  inside the practice pack.
- The practice pack gains a modelling exercise (`cases/two-source-differences/`: classify the differences between two
  sources by cause, then predict the differences in a following batch from its events alone), two sets of questions with
  reference views (chapter 3's three questions applied to seven situations; three questions for a reader who leads), and
  a ruler that reaches a model (`templates/eval/model_ruler.py`). Chapter 21 presents the ruler with the two rounds
  measured on 2026-12-01. `tests/test_exercises.py` holds the case's difference classes and its prediction of the next
  batch to their expected files, holds the inputs of any case with a `make_inputs.py` to what it writes, pairs each
  views file with its questions by their headings, and holds the ruler to its two known queries and to a returned query
  reaching only the loaded tables.
- An index closes the book (「索引」, one page in three columns, without a label in the contents): the terms and named
  lists the book explains (those of the quick reference's glossary, the four conditions and the three criteria with
  their names, the five roles, the four kinds of things to understand beforehand, the five questions, the five cases to
  stop, the layers of the system, the six properties as 「六个性质（模型的）」, 「先约化，再推演」), the tools of the
  tool map and the sixteen practice cards, each with the pages of the passages that explain it. The pages are taken in
  the compile from marks in the text (`idx`; a practice card is marked from its title), and the order from sort keys
  declared once in `book/index.typ` (Hanyu Pinyin with tone numbers; a Latin name as it is); a mark without a key, or a
  key without a mark, fails the compile. Appendix B drops its paragraph listing the practice cards, which the index now
  lists, and the last part is named 「结语、后记、附录与索引」. `tests/test_publication.py` reads each entry and its
  pages in the index.

### Changed

- Three layout faults in the revised prose are repaired without undoing any revised wording: on p. 70 one sentence
  gains 「其中」 after its colon (the page's justified line had opened past the declared bound), on p. 110 four
  characters go (a scheduled-run block kept only two of its lines before the page break), and two paragraphs are
  joined with no change to their words (chapter 26's sample box and appendix A's list of directories). The edition
  keeps 200 pages and its layout rules.
- The prose is revised wherever it read as machine-made rather than as a Chinese technical author's writing: a
  chapter's closing frame that announced 「下面三点不变」 now states the three points themselves; the eleven chapter
  introductions that ended in a question now end in a statement of the tension or the cost; a set named by its size
  (「三个数」) is named by its members (通过、失败、跳过) or as counts; and 弄明白 falls from six uses to four in the
  passage that leaned on it. 「认知带宽」 stays. The practice cards are called 做法清单 in the four remaining places that
  still said 要点, completing the rename.
- Thirty-nine further revisions are made to the passages the first pass changed: where it had run a list together
  into one sentence, the items are marked again (the last chapter's account of the three ways
  of writing it did not take); where it had removed a clause's connective, the sentence is put right (「即使有一条……也
  只能促使它发问」); a deleted qualifier is back (判得对不等于量得准); and a practice's numbered references read
  「第 4 题参考答案」 again, the questions being numbered within each chapter rather than by exercise.
- Eleven more revisions are made: a back-reference to 「负责的三点」 now says
  which three; the question of who decides and who acts carries its answer in the same sentence (决定须有作决定的人，
  行动须有一个负责完成的人); the account of what a coordinator keeps says 智能体 where two 「它」 could both be read as the
  tools; the tool table's names are 「只是当前采用的说法」, with the standard term in brackets behind each; the
  injection example quotes the trial file as it stands; a check that passes everything reads 「这项检查都会判为通过」;
  and a comparison whose 「分量」 had lost its subject reads 「一个人的分量里」. Three tightenings hold the book at its
  200-page ceiling without dropping a point: the reconnect's purpose is stated once, two sentences about latency are
  shortened, and the bound that cannot be read on its own says so in fewer words.
- Three names the book had coined give way to standard words: the practice cards are 做法清单 (an intermediate draft
  of this release had named them 要点), where 「卡」 named a physical card; the moment a snapshot is restored to is 截止时点, the
  word the book already used in chapter 17's quoted runs, where 冻结 in Chinese means frozen funds or accounts; and the
  criterion 转述有损 is 转述走样, since 有损 takes an object in Chinese and the book says 走样 elsewhere. Two places
  that said 截止时刻 of the same moment now say 截止时点 as well. The change
  runs through the text, the glossary, the index and its sort keys, figures 2 and 3, and the practice pack's transfer
  cases; 「冻结的输入」 in chapter 16 keeps its sense. The book style's decided terms
  (`.config/checks/vale/styles/book/decided-terms.yml`) now name the three old words with their replacements, so the
  prose check refuses them.
- Every table is numbered through the book in reading order and carries a title, centred over its top line; a table
  that continues on the next page repeats its header there under 「表 N（续）」 (CY/T 170—2019 4.2, 7.2.1, 7.4.2.2).
  `matrix` refuses a table without a title, and the fifteen places that cited a table by its chapter cite it by its
  number (`tabref`), naming its place when it stands in another chapter, practice or appendix (「附录 D 表 46」,
  「第十九章表 30」); a pointer to a row (「附录 D 表 46 中“钩子”一行」) fails the compile when no cell of the table
  reads so. Table 7, taken from table 3, says so after its title, 「（取自表 3）」, the number read from table 3's
  label. Tables 27, 29, 32, 34 and 44 take column shares that wrap fewer lines, and table cells are broken by the
  optimizing line breaker, so that no cell's last line holds a character alone; the practice 「思考的练习」 opens with
  「五个练习：」, and a paragraph of 「多个智能体」 is split before 「合并回来，再清理：」, so that the pages the titles
  moved close cleanly. `tests/test_publication.py` reads each table's number and title on the line where it starts and
  each continuation's number.
- The running head names the chapter, practice, appendix or closing section a page belongs to by the label the
  contents give it (「17　从头到尾做一遍」); until now it named the title alone. The book sets it itself in place of Neat
  Book's head, and `tests/test_publication.py` reads every page's head against the chapter openings.
- The rights notice (`publication/rights/third-party-notices.md`) and the README state the licence as `LICENSE` grants
  it, for the code as well as the manuscript, diagrams and teaching materials; they and the edition note say that it
  covers the PDF and practice pack built from the source, where until now the rights notice and the README named the
  authored material alone. Each says that the third-party packages and fonts (including those embedded in the PDF)
  keep their own licences.
- The edition note asks that an error report give the edition and page and quote the words at fault, points to
  `LICENSE` for the licence's text, and marks `CHANGELOG.md`, `LICENSE` and `publication/rights/` as English.
- The practice pack's note calls the pack a folder and says that appendix A gives each exercise's chapters and how to
  run them; appendix A also calls it a folder.
- Chapter 3 names the third and fourth conditions of work 分寸 and 着落, and a figure shows how each of the four
  conditions follows from one part of the definition and one fact, and which criterion answers to which. The
  chapters, the quick reference and appendix D cite the conditions by these names.
- The four exercise chapters number their questions and close with a section of answers; each question links to
  its answer and the answer back. The layout no longer provides a declared page turn, which only the exercises
  used.
- Three chapters whose last page held five or six lines are written more concisely and end a page earlier:
  第一次会话, 把事交出去 and 谁来做，谁负责. The draft then had 192 pages, down from 196.
- The contributing guide adds a step before drafting: each fact of a text that states facts (the book, a Change,
  the changelog, release notes) is listed beside the place that records it, and a proposal to add or change a file,
  a setting or a tool starts from the source that owns what it would change; a generated file changes only at the
  source it is generated from. The `book-delivery` Skill points to that step before a Change or changelog entry is
  committed and when release notes are drafted, cites a release's steps and conditions from the acceptance guide
  instead of restating them, and names ETHOS 0.2.0-beta.12, whose refusal codes it lists.
- The profile names the behaviour and static-analysis providers by ETHOS's catalog IDs (`provider.python-behavior`,
  `provider.code-static`) instead of their module paths, which ETHOS 0.2.0-beta.12 still resolves but reports as
  legacy names in every proof.
- Parts 3 and 4 present what the host itself provides before what the team adds (chapters 12, 18, 20 and 21), and
  say what they did not: the host's own memory (chapter 14), deny rules (chapter 13), the structure of prices and
  the cache's lifetime (chapters 9 and 11), and who settles whether a dataset may go to a model on someone else's
  servers (chapter 13). Appendix C lists five more things the hosts offer. Third-party trials are told once, with
  their details in appendix D; chapter 17 states what its runs show before their conditions; chapter 19's hands-on
  is a data scenario that runs with DuckDB and no model; eight chapters end with what holds when the tools change.
  The draft then had 191 pages, down from 192.
- Chapter 5 says that the research universe has a point in time; chapter 27 says that the counts kept under each
  member's name describe the environment and do not appraise people; chapter 31 says who gives the time that
  learning costs, shows in one scenario the three things that stay with a person, and names the senior member's
  path. Appendix D cites three more public sources, and chapters 2, 3 and 13 point to them; appendix C lists each
  tool's publisher and home page with how the two were read; the contents' last page carries an edition note: the
  edition, where editions are published and errors reported, the licence, and where the third-party licences are
  listed. Chapter 13's paragraph on the three conditions drops a figure of speech so that the chapter keeps its
  pages. The draft then had 192 pages.
- The Python lock resolves for macOS and Linux only: `pyproject.toml` declares the two platforms for uv, and
  `uv.lock` no longer carries colorama or the Windows wheels. No package version moved.
- Chapter 30 says for whom letting go is not yet right, who answers for work that goes unchecked, what a pay gap
  rewards and that its being substantial comes from experience, and which cases of poor work need a consequence of
  their own; chapter 29 calls the grade above 高一级. The preface gives a reading path for those who lead. Appendix B
  gains eight checklists, a glossary of fourteen of the book's terms and an index of the practice cards; appendix A
  names the smallest set of tools and calls chapter 19's hands-on the DuckDB exercise it is; appendix D names the two
  conclusions of chapter 30 that come from experience. The draft then had 193 pages.
- The changelog follows Keep a Changelog 2.0.0, where it followed 1.1.0. 2.0.0 changes the guidance, not the
  format, so the released entries stand as they are.
- After its answer and what a piece of work leaves, the closing states the four reasons the book's answer uses (the
  bottleneck, attention, programming as building a theory, the skills of those who monitor automation); the premise
  they were written under, that it no longer holds, and a 2025 survey of knowledge workers on how their critical
  thinking has shifted; the step the book takes beyond them; and what each reason needs today. These replace its
  paragraph pointing to chapter 3. Chapter 3 cites its sources for 带宽, compares 带宽 becoming the scarcest resource
  with attention becoming scarce as information abounds, and limits its claim about the past to the person who does
  the work by hand; chapter 31 says 很少需要人介入, as Bainbridge writes. Appendix D gains Simon, Mullainathan and
  Shafir, and Lee et al., and extends Naur and Bainbridge. The draft then had 194 pages.
- Chapter 21 shortens the Inspect example to its command and the number to expect; its output is no longer printed. Its
  notes on what else promptfoo needs for a real model (the data, the assertions) are shortened to one clause. Chapter
  11's account of the pack's `AGENTS.md` adds the file's new lines, updates its line count and no longer gives the
  number of paths. The exercise chapters on thinking and on collaborating point, respectively, to the new case and to
  the two sets of questions, and appendix A lists them with the tools that chapter 21's optional steps need; appendix
  A's account of the checks against faulty versions names a third, the query without the cutoff; appendix D records the
  ruler's runs. The draft then had 195 pages.
- Chapter 30 derives letting go, protecting those who speak up, and culture from chapter 3's three points of being
  responsible, as it derives rewards and consequences, and compares the derivation with two works: it agrees with
  Deming's on examining arrangements before the person who worked under them and on holding their maker answerable for
  the deviations they cause, departs from it on rating each person,
  stating goals first and differing rewards by what is achieved, and says why its position holds; with Edmondson's
  research on psychological safety it asks for safety and high standards together. Chapter 31 gains the section
  老手的路: a senior member checks a small part by hand as a new member does and uses that feel for the three things
  that stay with a person. Appendix D gains both works.
- The `book-chinese-prose` Skill carries three rules: the form of a pointer to a row of an
  appendix's table (now also held by the `book-prose` gate), a chapter's closing, and the note that declares a
  shortened output block. Eight such notes in six chapters follow the third rule.
- The body faces are open: Noto Serif CJK SC for Chinese and Charis for Latin replace Apple's Songti SC and
  Charter. `ci-supply` supplies every font archive that `publication/supply/` names, each by its address, its
  checksum and its faces' checksums, so a runner builds the edition from pinned faces only; the rights notice lists
  only openly licensed faces and no longer names an emoji face that the PDF does not embed.
- The page counts named in the entries above are those of the draft as this release was made; the released edition
  has 200 pages.

### Fixed

- Chapter 18's command that creates the unattended task opens its own code block, so the block before it no longer
  ends in a thin piece at the foot of p. 113.
- `tests/test_layout.py` reads a body line's top from its first word that opens with an ideograph and stands one body
  size tall: an ideograph inside an inline command is set smaller in the code face, so a line that opened with
  「echo … >> 文件」 measured its paragraph step 2.9 pt short while it stood exactly in place. A line with no word at
  the body size is left unmeasured rather than misread.
- A citation of the closing, the afterword or the index fails the compile (`chapter-name`) instead of printing
  「附录 终」, 「附录 记」 or 「附录 」. The continuation and running-head checks also refuse a table's repeated header
  placed on another table's pages, and a head check that reads no chapter opening.
- Chapter 18's unattended task no longer hands the query to the agent. Under the allowlist the book printed, a
  command with the allowed opening ran another program and read and wrote files outside the working directory; the
  script now runs the reviewed query itself, checks a trading calendar first and fails when the calendar is missing or
  has run out, gives the agent only the tool that reads files and removes the tools of connected MCP servers, caps its
  steps and its spending, and fails on any refused call. The chapters and the exercise answer
  that restated the old setting follow, and appendix D records the runs.
- Chapter 13 keeps the password vault's session key out of the agent's terminal: with the key, any item of the vault
  can be printed, so the step that needs a secret is a script a person runs in another terminal that holds the key.
- Chapter 11 and appendix C give the condition under which Claude Code reads `AGENTS.md`: only when neither the
  starting directory nor any directory above it holds a `CLAUDE.md`, a `.claude/CLAUDE.md` or a `CLAUDE.local.md`;
  the user-level file does not count, and the session record printed in that chapter says which of its files is which.
- The opening case states its conclusion as a conditional: the table fits observing present exposure and cannot give
  each day's classification of the time; the check it leaves asks the note to say which standard the history follows
  and whether each membership is the record of that time.
- Sentence-level corrections: twenty items of ambiguous or unidiomatic
  wording, two explanations marked as inference or given their source, the time zone of each sample's time
  with its UTC equivalent, the empty-valued row of the reversed query in the fourth exercise, the duty to tell users
  where a result may be used in the role table, and placeholders in four delegation samples that pointed to an
  attachment the reader does not have; then sixty-nine more of the same kind, among them the option that decides
  which tools an agent is given (`--tools`), named in chapter 13 and the quick reference; and thirty-seven more, among
  them that this option leaves the tools of connected MCP servers, which a further option removes, and which built-in
  tool an unattended agent needs to write a file.
- The layout sets a lead-in that links to the block it introduces as it sets one without a link. The rule that spaces
  a paragraph after a lead-in read its state in a context that held the whole paragraph, links included; under a
  heading such a paragraph could take the paragraph step in one pass and the heading's space in the next, and the
  compile ended with the warning that the layout did not converge and with page numbers of an earlier pass. The
  context now holds the paragraph's text pieces and not the paragraph, and the step above a lead-in is a space of
  its own, set before the paragraph. No line of the edition moves.

## [0.2.10] - 2026-11-30

### Changed

- The repository runs ETHOS 0.2.0-beta.12, from the release's own declaration.
- The pinned tools move to their latest stable releases, each the newest release at least 24 hours old on
  2026-11-29: DuckDB 2.0.1, oasdiff 1.41.0 (named so in the tool map), Vale 3.29.0 and uv 0.13.10, with coverage
  7.17.5 and packaging 26.4 in the Python lock. The unused CUE pin is removed; ETHOS compiles the CI source with its
  own. Python stays on 3.12 until ETHOS's repository paradigm allows 3.14.
- Chapter 29 is rebuilt on one question, whom a person's work makes reliable: delivery, system building and team
  building as that reliability at three reaches, growth as its widening, the five tiers said qualitatively, and
  next-grade responsibility following will and ability already shown. Conditions, counts and procedure are left to
  the department's guidelines; the chapter takes two pages.
- Chapter 29, now 「目标与认可」, presents the four stages and eight grades as goals, the five tiers by what each
  means and the next step it points to, and the principles of assessment, recognition and guidance; the detailed
  conditions, evidence counts and procedure are left to the department's guidelines.
- Across the book, colleagues take over each other's work rather than being swapped like agents, a leader decides
  which conclusions someone must understand and who, and the leading and growth chapters speak of what colleagues did
  and the support they need rather than sorting them into kinds. The leading chapter adds a section on team culture
  and says why the decision to hire also looks for qualities that cultivation can hardly supply.
- The root chapter 「什么没变」 derives both halves of the book's stance: the conditions a result must meet are held,
  while practices that only vouched for them when making was dear are replaced, with a method for changes the book
  does not name. It defines understanding, says what cheap making should buy first, and judges where people's work
  gathers, with the bases on which that judgement would be revisited.
- The agent chapter says what models are trained toward and that they may satisfy a test rather than its intent, and
  states its mitigations as one principle; the context, run, evaluate and orchestrate chapters give the mechanisms a
  decision turns on, each with its calculation and assumptions, and the back matter lists the public sources cited.
- The growth, leading and review chapters speak of what agents and records cannot take from a person, of protecting
  members' bandwidth and of protecting whoever stops when unsure; the preface and the closing state what is kept and
  what is redesigned.
- Fifteen errors, and their kind elsewhere in the book, are corrected: the memory chapter calls the bank's identifier
  by its name in the tool; the ast-grep exercise says what the pattern matches; the tools and verify chapters say what
  a wording shows and what it does not; 谁 no longer asks about a trigger, a caller or a process; the run chapter uses
  即时通信 and says which safeguard stops which late run; and the memory figure draws the correction as conditional. The
  same passages are worded more plainly, and appendix D's case table now writes its counts in Arabic numerals, as its
  count column does.
- Eleven more errors, and places of their kinds across the book, are corrected: a read-only exchange with one answer,
  not a read-only question; independence, not absence of correlation, under the probability statements; table headers
  that read with every cell under them (the roles, agent layers, run, orchestration, diagnosis, adoption-stage and
  quick-reference tables among them); verbs and modifiers that fit each of their objects; counts and definitions that
  agree with what follows them; and blended constructions split.
- Further errors are corrected: figure captions end without a
  full stop, the questions to ask carry question marks, the snapshot figure names the research range in its first
  step, asking a colleague is said to vouch for what explicitness must achieve (that the content reaches the other
  person) rather than for explicitness itself, and fifteen other places are corrected in wording, punctuation or type.
- More errors, and their kinds across the book, are corrected: 撤回 takes an action, not the deleted data, the cost or a
  loss; the three criteria correspond to the conditions rather than derive from them; the question chapter's case
  writes its coverage figures as percentages, and counts beside a formula take the formula's form; one subject carries
  both predicates of the report's attribution; the rule, not the case, holds for most records; the third check after
  compaction takes the form of the first two; and two lists of alternatives no longer read as choice questions.
- Further errors, and their kinds across the book, are corrected: other classification data shares the revision of its
  standard, not the data; what was done along the way is 事, not 功夫 completed; 担得起 takes the responsibility for a
  result; ingestion time tells what the system held when each value is kept with it and corrections do not overwrite
  it; the choice chapter counts the fee, compute and storage, the people's time its activities spend and the cost of a
  later exit without overlap, and its first way is a small trial; the reconciliation queries are described by what
  they return; and the pointers before the agent chapter's run table and to the boundaries chapter end with a full
  stop and say what that chapter gives.
- Further errors, and the same fact elsewhere, are corrected: RTK is named for what it does at its first mention; the
  structured tool's parameters and returned format are strictly set, and a hook is tried when it succeeds, fails and
  is disabled; the allowlist, hooks and sandbox guard the operations held back; the memory figure checks against the
  present state; the export fix kept the dropping of null rows; the first exercise searches by file name, the removed
  path is named apart from its `GET` operation, and the unattended allowlist lists commands and a write permission; a
  difference is acceptable when its reason is found and is one of three kinds, as the improve chapter now restates it;
  and the walkthrough's instruction files are plural.
- Further errors, and their kind across the book, are corrected: two colons' explanations in the walkthrough end with
  a full stop; the checklist is ticked with 打钩 and the failure row reads 认证失败或权限不足; the diagnose chapter's first error
  says what it shows and what it cannot support; and eleven clauses that followed a colon's explanation without
  answering its lead begin sentences of their own.

## [0.2.9] - 2026-11-28

### Added

- A repository skill, `.agents/skills/book-chinese-prose`, carries the book's
  standard of Chinese prose: decided terms, translated forms and their
  replacements, how to write about people, how to compose a chapter, and the
  lenses of a reading. A second skill, `book-delivery`, carries what an agent
  needs to deliver a change here beyond ETHOS's own results. Every proof checks
  both against their activation record and packages.

### Changed

- Every chapter is revised to that standard: idiomatic Chinese, people first,
  and composition within and across chapters. 「有权决定的人」 becomes 「决策负责人」
  throughout, and chapter 29 opens with what assessment is for and agrees the
  next step with the member. No command, recorded output, fact or number
  changes.
- Errors in the revised text, and the same kinds across the book, are
  corrected: small matters keep a light review instead of
  none, so that chapters 23 and 25 agree with the five functions every matter
  needs; a measure word; coordinate items joined by 、; two clauses separated
  by ，; names in table cells joined by 、; and no second colon inside a
  sentence.
- Thirteen more places are corrected, eleven where a word does not fit what it
  names and two where a 、 joins two clauses; one further place of these kinds
  elsewhere in the book is corrected.
- Ten more places are corrected, with their kinds across the book: two summaries of
  the practice pack's instructions that said more than the file, a severity
  level spoken of as a finding, 访问 with a matter as its object, the mark
  after a colon that introduces a question or what a check is to find, a mark
  after a quotation that ends in ？, clauses joined by 、, 要求 listed beside
  口径 and 边界 where it includes them, and spending, which cannot be undone,
  placed in the middle circle. Chapter 3 now names spending as the exception
  to its rule that what cannot be undone takes the heaviest procedure: the cap
  set beforehand is the one agreement, and each payment within it is not
  decided again. A summary of the practice pack's rule on copying now says
  what the file says: copy the case directory and work in the copy.
- Fifteen more places are corrected with their kinds: a list of judgments
  that left one out, a judgment called a statement of fact, the vendor's ingest
  time taken as the moment of use without the local collection, the vendor's
  database called by the local one's name 入库, a query's report called the
  source's problems, 只 where more follows, numbers listed with ，, 连同 without a
  verb, a subject that shifts within a clause, an answer promised where a
  checklist stands, a quoted question without its ？, a gloss that did not show
  what it named, and clauses joined by 、.
- Three more places are corrected with their kinds: a count stated as fact before the passage
  corrects its unit, 它 for a party that may be a person, and a colon whose
  reach crossed a semicolon into a parallel item.
- Other wording is made plain: pointers name
  their section, counts and terms match the files and chapters they describe,
  补录 names the vendor's backfill throughout, and the work-loop figure takes
  the exit for a step out of bounds from the choice of action, as the text does.
- Three printed blocks are corrected: the second step of the memory-library
  diagnosis unsets the key as the first unsets the address, a command printed
  over three lines carries its line continuations, and a comment in an
  evaluation configuration gives the gist of the prompt instead of quoting it.
- A later sample of an edition avoids the pages its earlier samples read only
  until every body page has been read, with every item judged as a sample's
  are, and the errors found are corrected; it is then drawn from the whole
  body.
- Chapter, practice, appendix and part numbers, and the counts of a part's
  chapters, are derived from the reading order; a reference written by hand
  fails the check. The archive's names, the pack's place, the tools its checks
  need and the command that runs them are declared once in
  `book/metadata.typ`, and the reader notes, now in `publication/notes/`, read
  them. The companion appendix says that the PDF and the pack share a version.
- The toolchain, the layout and the supply each declare their facts once: the
  Python line, the Typst packages, type sizes, margins, closing marks and the
  CI supply's sources. The publication jobs of both peers take their steps from
  the generated verification job, and the runners keep the fonts and packages
  in the account's cache.
- The review record holds exactly its declared fields; a commands review also
  records the reader notes and the Python line that the printed commands name.
- The specification is split into nine capabilities; no obligation changes.

## [0.2.8] - 2026-11-26

### Changed

- The transfer cases are three Chinese questions with their points
  (`exercises/assessment/transfer-cases.zh.md`, in place of the English points
  of `transfer-cases.json`), each changing one condition of an exercise or
  section: two rows of one revision that disagree, returns read from a CSV file
  as strings, and three entry points to one tool on different versions.
- `book/README.md` names the four appendices, and `book/parts/README.md` puts
  orchestration and evaluation in the fourth part.
- The acceptance test fails a head whose latest commands review names any
  release but the last one, the latest signed `vX.Y.Z` tag made no later than
  the review, so that a baseline copied from an older record cannot pass; a
  review time must carry its offset, and reviews are recorded in the order they
  were read. GitLab's verification jobs fetch every tag.
- Four places are corrected: what the outer circle of chapter 13 cannot undo,
  what appendix C says Hermes reports, and two sentences of chapter 29 brought
  to DDWG's wording.
- The hosted jobs install Mise 2026.11.14, the latest stable release.

## [0.2.7] - 2026-11-26

### Changed

- The six figures are drawn in Typst with fletcher, in the book's own compile:
  vector, in the book's sans face and the layout's colours, their text
  selectable, each with its alternative text. Mermaid CLI, Puppeteer and the
  Chrome headless shell are gone from the supply, the tasks, CI and the tests;
  fletcher and CeTZ join the locked Typst packages. The colophon names the new
  tool.
- Windows is no longer supported: the Mise supply pins ETHOS for macOS and Linux
  only, and the archive promises its reader macOS or Linux.
- The edition's identity comes from git, not from a written date: only a clean
  build of the commit that the signed tag `v<VERSION>` names is that version's
  edition, dated by its tag; every other build is a draft that names its commit
  (「0.2.6 之后的草稿 · 提交 …」 once that version is tagged), on the cover, in
  the PDF metadata and in both reader notes. The justfile reads it once for
  every compile, test and archive; the hosted publication job fetches a tag
  event's tag. Tests hold the draft and the release forms.
- Page 148's 「都合乎题材和读者」 is corrected to 「都切合题材、适合读者」, as the
  shared rules now define 雅. Further places are corrected: four quoted
  questions keep their question mark, 「换算」 becomes 「重新归类」 for
  re-classified industries, and three sentences in chapters 2, 27 and 29 are
  reworded.
- `docs/publication-acceptance.md` states how the error-rate sample counts and
  reads its notes.
- Each figure and its caption stand centred in the text column, held by a
  layout test.
- The text says each fact once, where it belongs: a run's conditions and
  versions stay in appendices C and D, results are no longer told before the
  上手 section that produces them, part introductions and repeated examples go,
  chapters 14 and 30 open on a scene, chapter 18 describes its paid scheduled
  task instead of registering and deleting it, chapter 28's four marks of 突出
  move to chapter 29, and the ending is one paragraph.
- The practice pack has one reader index, appendix A: the Chinese reader guide,
  which repeated the exercises with their answers, and six English templates the
  book never cited are removed. The snapshot difference is named
  `snapshot_minus_expected_bps`, the direction the keyed reconciliation uses.
- Figures 1, 2, 5 and 6 use their chapter's words and steps, without an
  unexplained dark box.
- One task interface: Mise keeps `ci-supply` and the toolchain verbs ETHOS asks
  for (`bootstrap`, `check`, `fix`), and the local `test` task runs the tests as
  the proof does. Unused build tables, a leftover `.zip` cleanup
  and a second copy of the Prettier arguments are gone.
- One contributor guide, `CONTRIBUTING.md`, replaces the guide and index under
  `docs/`; the acceptance document states the release steps and drops
  migration-era passages; the OpenSpec configuration no longer says that no
  public licence is implied.
- The tests read the measure, the exercise cases and the printed hook from their
  owners instead of pinned numbers and positions, and resolve the declared
  Poppler once instead of starting Homebrew for every PDF read; two cases that
  tested Homebrew's own behaviour are gone.
- GitHub's publication job takes its supply as every other job does, through
  `mise install --locked` and `mise run ci-supply`, instead of 48 shell steps of
  its own; `ci-supply` reads the Typst packages from their manifest. The offline
  replay of 2026-11-10 (`typst-inputs.sha256`, `pdf-isolated` and its tests),
  `toolchain.json` and the unused diagnostic entrypoint are retired; the layout
  declares its faces once and the font test reads them there. The publication
  README states the current contract only.
- The book's parts are declared once in `book/manuscript.typ`; the chapter heads
  and the contents follow them, and the tests check rules (numbered chapters
  without a gap, each part's chapters together) instead of pinned lists. Layout
  functions nobody called and the second way of writing a relative reference
  are gone, and the entry file's layout rules live in the layout module. The
  PDF's text is unchanged.
- Errors found across the whole book before the release are corrected, except
  a quoted brief kept as it was written.
- Further errors and two more places of the same kind are corrected: a figure
  box's measure word, what host rules lessen, ordered series set with 顿号, a
  gloss at the first use of 「token」, and a git label in code type.
- oxifmt, which CeTZ imports, joins the locked Typst packages and the notices; a
  test holds every package the compile reads to the supply.
- Chapter 17 says five of six runs named their basis; appendix D gives the first
  kind of run its host, model and dates; chapters 11 and 15 again say what their
  runs did not test; figure 2 sends the set-aside securities from the step where
  each leaves. The book is 197 pages.
- Twenty-six places are reworded. Clock times take two-digit hours throughout,
  and chapter 24's lead ends on its question.
- Chapters 28 and 29 say that judging rests on work performance and name
  nothing it does not rest on, as DDWG 10.1.2 does; 37 sentences across the
  book that denied a meaning nobody gave, repeated the point just made or
  explained the obvious are cut.

## [0.2.6] - 2026-11-25

### Changed

- Alignment is declared once in the layout, one rule per kind of element
  (W3C clreq; CY/T 170—2019 for tables): body text is justified, narrow text
  (boxes, cards, cells) flush left, headings and code flush left, captions
  centred. In tables the first column and text columns are flush left and a
  column of numbers is set flush right on its units digit, its heading over
  it; nothing in a table is centred. A test reads each table's columns and
  holds the rule. Five tables change: the two coverage tables, the source
  comparison, the token table and the snapshot table.
- The text block holds exactly 43 characters a line, and a curly quotation mark
  takes a full character cell, as the other Chinese marks do; two marks side by
  side take one and a half. An opening mark at the start of a line or paragraph,
  and a closing mark at the end of a line, drop the blank half of their cell
  (W3C clreq 6.3.2.3). List text starts two cells in, on the same grid, and a
  number keeps the date or time unit after it on its line. Specimen tests hold
  the cells and the spacing.
- Chapter 29 states the tiers as DDWG v10.0.3 does: five tiers named 评定等级 (S 远超预期, A 超出预期, B 符合预期,
  C 及格 as the passing line, D 不及格), D read first and one yes-or-no question
  for each tier above it, the evidence each rests on, the assessment's steps,
  promotion, the evidence for entering senior and expert as v10.0.3 reads it
  (in each of two pieces of work a method another adopted, the methods free to
  differ; a borne-out prediction in a sentence of its own), and a worked example
  read tier by tier.
- Chapter 3's passage on responsibility is revised.
- Every CI job runs on the macOS label `macos-latest`: GitHub's two jobs, and
  GitLab's jobs with `review` or `protected`; each forge's label is declared
  once in `.config/ci/verification.toml` and read by `.config/ci/pipeline.cue`.
- Text is tightened where the new measure left a loose or short line, a lone
  character or a chapter's last page nearly empty, each edit keeping its facts;
  other passages are revised as well.

### Fixed

- A paragraph that ends in a colon stays with the command, box, table or list
  it introduces, so no page ends with a lead-in; practice cards are set whole
  or, when tall, split with at least three lines on each page, like sample
  boxes; figures float. A lead-in is spaced as any paragraph is, before and
  after a command, table, list, card or box, which a test of a compiled
  specimen holds. Tests hold these rules over the whole book, a split
  code block keeps at least three printed lines on each page, and the
  loose-line check also measures words with Chinese punctuation. Where the
  rules moved pages, text was tightened or split, each change keeping its
  facts; four tables have column widths that keep their cells whole; the
  preface's return link is set right. The book is 200 pages, its ceiling.
- A quoted brief's full stop now sits inside its closing quotation mark
  (chapter 9), and a computed percentage is written in Arabic numerals
  (chapter 11), as the book writes others. The same kinds are corrected in
  practice 4 and chapter 29, and the brief of chapter 10 ends with a full stop
  like the book's other briefs.
- Further errors found before the release and their kinds are corrected, except
  page 148's 「都合乎题材和读者」, which restates the shared rules'
  definition of 雅 and is left until that definition is settled.
- More errors and their kinds across the book are corrected: figures are set
  where they are called, inside their own section and after the text that
  introduces them, where three had floated above its heading; a code block that
  continues on the next page parts between two commands, never inside a command
  continued with `\`; a measured size of five digits is in Arabic numerals;
  quotations match the words they quote; a colon's scope no longer runs past a
  semicolon or holds a second colon (eighteen places); the hook sentence of
  chapter 12 no longer says that every hook matches a tool; practice 4's card
  takes chapter 26's second question. Tests hold the figure and code-block
  rules.
- Errors in the appendices and the preface are corrected: the preface no longer
  says that every example is from data work, every exercise file is in the pack,
  or every tool sits in a layer; appendix C's first column reads 「层或类别」
  and its `AGENTS.md` row says when Claude Code reads it; appendix D's run
  descriptions match their counts and conditions, and its punctuation follows
  the book's rules. A quoted question keeps its question mark where the words
  are quoted as asked, here and in chapter 9 and practice 2.

## [0.2.5] - 2026-11-24

### Added

- A head that changes the book's text or exercises is proved only with its
  reviews on record: `publication/acceptance/reviews.toml` records each review
  of the printed commands (keyed by the trees of `book/` and `exercises/`) and
  each reading of changed passages (keyed by `book/`), with how every point was
  settled or declined, and `tests/test_acceptance.py` fails a head that no
  record covers.
- The book's decided wording and the decidable cases of Chinese punctuation are
  checked on every change: a Vale style in `.config/checks/vale/` holds
  the replacements and avoided words decided in the whole-book review of
  2026-11-21 and half-width punctuation against a Chinese character, each rule
  with its source, date and cases, and the `book-prose` proof gate runs the
  cases and the rules over `book/` in the proof and both CIs. Vale 3.28.1
  joins the locked toolchain. Chapter 29 now says 「有权决定的人」, the decided
  form, and practice 3 answers its requester's 「靠不靠谱」 in written words;
  the requester's own words, in a box titled 原话, are not read.
- Chapter 29, 「怎样评一个人的表现」, states how the department judges work and
  a member's performance: a work score for one piece, a tier S to E for one
  period at the member's own grade, and a professional sequence of eight grades
  in four bands (器、术、法、道), joined by one chain of evidence; where the
  evidence comes from, five steps of assessment, a worked judgement, promotion
  with its two crossings, and hiring. It is derived from the department's
  guidelines and written so that a reader without them can apply it. Former
  chapters 29 and 30 are now 30 and 31.
- The layout declares a page ceiling of 200 pages, and a test fails when the PDF
  exceeds it.

### Changed

- Across the book, 195 repairs restore missing premises and referents, narrow
  overstatements to what the book and its records support, explain terms where
  they first appear and keep each in one sense, and split crowded sentences.
  Chapter 19 keeps its six pages.
- The definition of 信 quoted in the chapter on writing names who does the work
  beside who is responsible, following the shared definition of 2026-11-23.
- Chapter 29 lists the four hard lines of the department's standard (truth,
  bounds, an accountable person, no claim of completion without evidence) as
  the standard does; it had merged two of them, so one fabrication and one
  unsupported completion claim counted as the same line crossed twice.
  Attainment is measured against the goals agreed for the period.
- Every reference to a chapter, a practice or an appendix by its number is
  derived from the number the chapter's opening declares (`chapref`,
  `chapnum`), so a renumbering changes them with it; the printed book is
  unchanged. Rules of the book's Vale style refuse a written chapter, range,
  appendix or practice reference, and a test holds every 上一章 and 下一章
  to the reading order.
- The checks of the built edition are split by what they read it for:
  `tests/test_publication.py` keeps identity, inputs, navigation and printed
  commands, `tests/test_layout.py` takes how the edition is set, and
  `tests/edition.py` builds the edition once per test process for both. No
  check changed.
- To hold the book at 200 pages with the new chapter, chapters 1, 3, 7, 13, 17,
  21, 25, 26 and 28 were rewritten more concisely and chapter 11 lost one
  repeated clause: second statements of what a chapter or a table already says
  were cut or merged, the closing blocks of chapters 3, 25 and 28 lost their
  headings as the other chapters' do, and chapter 26's section 「苗头」 joined
  the section before it. No printed command, output, case date, qualification
  or exercise changed.
- The accepted specification declares what qualifies an edition for release
  (fresh readers under chapter 24's 信、达、雅, a whole-book cold read with
  later changes read again, the prose beside printed commands against the run
  records and every command whole in the PDF, every page looked at, and an
  error-rate sample of the final text), and the acceptance guide describes each
  stage.
- Tests check that the PDF embeds only the declared fonts, compiles without
  warnings, and ends no body paragraph with a single character alone.

### Fixed

- Errors found before the release are corrected with the same kinds elsewhere
  in the book: a word, punctuation between clauses joined by 却 or 但, a colon
  after 如下, list items separated by 顿号, corner brackets in a comment, and
  one table's durations, now all in Arabic numerals.
- Typst's own Libertinus Serif, which draws the ℹ of one printed output, is
  declared in the toolchain and the notices instead of being reached unnamed.
- No body paragraph ends with one character alone on its last line: eight are
  gone, by a runt cost in line breaking. One paragraph on page 118 sets two
  lines of quoted output with wider spaces as a result.
- No line of a table cell or a sample box ends with one character alone either,
  and no table or sample box that continues on the next page leaves less than
  three body lines on a page. Twenty-seven such lines and three such splits
  are gone: fourteen tables have new column widths, one time keeps its time
  zone on its line, and one paragraph of chapter 17, three of chapter 25, a
  field and a card item of practice 2 and three cells of appendix D's
  「结论的依据」 say the same in fewer words. Tests hold both rules over the
  whole book.
- No justified body line opens the space between its Chinese characters by
  more than 0.05 em, the bound the layout now declares. Eleven lines were set
  letter-spaced because a Latin word, a time or a command too long for the
  rest of the line made it break early; in chapters 9, 10, 12, 17, 19, 21 and
  27 and practices 1 and 2, a few characters were added or removed so that
  each break moves. A test measures every body line.
- A hook that exits 0 is no longer said to 放行 a call, which chapter 13 uses
  for a call that runs without asking: chapter 13 again says that the host
  still asks about a call the hook did not refuse (a shortening for the page
  ceiling had written 「它放行的」), and two sentences of chapter 13, one of
  chapter 12 and one row of appendix D say what the hook does instead.

## [0.2.4] - 2026-11-22

### Changed

- The whole book is reviewed and repaired.
- Book-wide terms are fixed once and used alike in every chapter; names that one
  chapter defines (the record's five fields, the conditions for handing work
  over, the role names, the stop conditions) are copied verbatim elsewhere.
- Chapter 3 states the responsibility convention: responsibility follows the
  decision that let an error through, not rank.
- Chapter 24 states 信、达、雅 as the shared definition does: 信 is
  fidelity, 达 is clarity on which the reader can act, and 雅 is grace on top
  of both, with restraint and concision as means to it, not its definition; the
  order is a precedence when they conflict. Exercise four measures 雅 the same way.
- Counts and values written beside their owners now name the owner instead:
  the number of exercise checks, diagrams, chapters, Typst packages, font files
  and locked tools, and each locked tool's version, in the contributor notes and
  the accepted spec. Three of them had gone stale (the diagram count twice, the
  tool count once). The pipeline declaration states the artifact retention once.
- The book's appendix and the exercise notes state the expected result of the
  exercise checks without their number; the reader note in the edition archive
  is filled with it at build time from the test file.
- The repository runs ETHOS 0.2.0-beta.11, from the release's own declaration;
  the generated pipelines keep hosted artifacts for 14 days.
- The hosted jobs bootstrap Mise 2026.11.10, which runs the pinned npm under
  `mise exec`; the pipeline declaration states the Mise release once.

### Fixed

- Statements about how the hosts behave now say what they rest on. The starting
  permission mode is stated as the vendor documents it (from Claude Code 2.1.283,
  `auto` for an interactive session with no mode in the settings, Manual when
  `auto` is unavailable; `default` for `claude -p` from 2.1.302). Chapter 13 states what
  `acceptEdits` lets through as run on 2.1.311 and 2.1.329: output redirection
  into the working directory passes, and `sed` asks when it edits a file in place
  on macOS. Appendix D records these runs and the helper types, which rested on
  documentation alone in 0.2.3, and the reader run of 0.2.3's final text.
  Chapter 14 describes what the second recall may return, and chapter 12 how the
  hook's report varied. The reader is told of the first-launch screens, the LSP
  plugin offer when a session is continued, where `none.duckdb` is left, and a
  second Ollama install.
- No body line opens with a closing punctuation mark. A short inline command is
  set whole in a box, and a box may break on either side; a word joiner after
  the box now keeps the mark that follows it on its line (two lines of the
  reviewed text had opened with a semicolon). A test checks every body line.
- Figure 2 no longer breaks words inside its boxes, and figure 1's return arrow
  points to the judgement it changes, as its caption says.
- Printed commands survive copying from the PDF, which turns a visual line break
  into a newline. The clean-up after the sandbox trial and the two identity
  commands of chapter 10 are blocks of their own, so no copied line reads
  `rm -rf /tmp/`. Nine shell lines that wrapped (among them the hook setting's
  JSON, an appended rule and a jq filter) are rewritten to print on one line and
  do exactly what they did; the tools table gives each command a line of its
  own; inline code is kept whole by its display width, so short commands with
  Chinese words no longer break. A test checks every line of a code block with a
  declared language.
- Errors found before the release are corrected, each with its kind across the
  book: figure 6 matches chapter 15, the Hermes `--no-agent` sentence and the
  `is_async` reference say what the text around them says, practice-card titles
  keep to their items, and an ordinal, a direct question and a status value
  follow the book's punctuation and type.
- Further errors are corrected: chapter 4 names both of its deviations as
  behaviours, chapter 5 states the limit of ingest time as its example shows,
  and three questions, two percentage-point figures and one colon follow the
  book's convention.

## [0.2.3] - 2026-11-20

### Fixed

- Chapter 18 now says that the registered `reconcile` job is live and prints
  its removal; chapter 20 says that dispatching a card starts the gateway. The
  boundary exercise of chapter 13 starts in the `default` mode:
  in `acceptEdits` the host wrote the protected file through a shell command
  without asking and the hook never fired. Chapter 10 drops two trailing `#`
  comments that an interactive zsh passes to the command, states that an
  interactive session without `--permission-mode` started in `auto` under the
  one sign-in tried, and names
  the mode in the commands that continue a session; chapter 13, which held
  the old statement too, is corrected with it, and three later exercises now
  print the command that starts their session. Both blocks of chapter 19
  wait a second before requesting a process they start. Chapters 9, 11 and 14
  correct a prerequisite, two items a configured machine does not show, two
  numbers and the delay before an observation appears. Chapter 20 and the
  appendices state that only a helper of the general type reads the project's
  instruction files; Explore and Plan helpers do not. Appendix D records the
  run of 0.2.2's printed commands.

### Added

- A check of the printed shell blocks fails on a `#` word outside quotes and
  here-documents, on a background start without a wait, and on a registered
  scheduled job that nothing removes.

### Changed

- The contributor notes and the proof profile's gate comment point to the test
  notes for how the tests run and what they hold themselves to, instead of
  restating it beside them.
- The proof runs the publication tests once instead of twice. The
  `publication-inputs` gate, which ran them under the host's plain Python, is
  removed; `source-behavior` runs them with coverage, and its reports serve the
  publication-input checks as well. Two checks replace the plain-Python run. A
  test fails when a file under `tests/` or `exercises/cases/` imports anything
  beyond Python's standard library and its own directory. The archive test now
  runs the reader's exercise command outside the locked environment, as a reader
  runs it. pytest takes the same test files as `just test`, which still runs the
  tests locally without the locked environment.
- The layout leaves fewer page feet empty. A section heading needs room for
  three body lines under it instead of six. A table or a sample box taller
  than six body lines continues on the next page instead of moving there whole,
  a table under a repeated header with each row whole; a code block of more than
  six lines may continue as well. The same text takes 187 pages instead of 190,
  and the pages short by six or more lines fall from 29 to 6. The wording does
  not change; page numbers do. The three pages that an exercise ends on purpose
  say so through `page-turn()`, and a check fails when the page before a table
  or a sample box is left emptier than a whole block allows.

## [0.2.2] - 2026-11-19

### Changed

- **Breaking:** the edition archive is now a gzipped tar,
  `rethinking-work-<version>.tgz`, the format of the other repositories ETHOS
  manages, instead of a zip. Its folder, reader notes, PDF, exercises and
  `SHA256SUMS` are unchanged; a rebuild of the same commit still gives the same
  bytes, names beyond ASCII travel as UTF-8, and no host user name enters the
  archive.
- The publication checks read every document fact from one layout of the book
  instead of one layout per fact, and each view of the PDF once; the six
  figures render at the same time. On the author's workstation the
  `publication-inputs` gate went from 117 s to about 16 s and `source-behavior`
  from 135 s to about 17 s. Each document check now fails when it spends half of
  that layout's CPU time, and both test gates' timeouts come down to 180 s.
- The repository declares a 24-hour release age for its supply: Mise's
  `minimum_release_age` (it was "0h") and uv's `exclude-newer`, whose span the
  lock records. ast-grep moves to 0.51.3, oasdiff to 1.39.0, uv to 0.13.9 and
  the hosted Mise that the GitHub jobs bootstrap to 2026.11.9, each the newest
  release at least 24 hours old on 2026-11-19.

### Fixed

- `exercises/reader-guide.zh.md` names the exercises folder as the edition
  archive lays it out (`重新理解工作/实战练习`); the 0.2.1 archive still carried
  the earlier folder name in that line.
- `publication/README.md` no longer says the private peer has no publication
  job; its `publication:macos` jobs have built the artifacts since 2026-11-17.

## [0.2.1] - 2026-11-19

### Changed

- **Breaking:** a release now carries one edition archive,
  `rethinking-work-<version>.zip`, and its SHA-256, instead of a separate PDF
  and practice archive. The archive holds one folder `重新理解工作/` with a
  reader note, `重新理解工作-<version>.pdf`, the exercises under `实战练习/` and
  a `SHA256SUMS` of every file, so the book and its exercises stay paired after
  download. Names are stored as UTF-8 for Windows and macOS unpackers, and a
  rebuild of the same commit gives the same bytes.
- The cover prints the version from `VERSION` beside the edition date, and the
  edition identity carries it; the publication test checks both against
  `VERSION`.
- Both reader notes are generated from `VERSION` and the edition date; the
  exercises' note no longer claims to pair with the 2026-11-15 manuscript.
- Appendix A and the hands-on example path `PACK=` follow the archive layout.
- The `practice-pack` task is replaced by `edition-archive`; both forges keep
  the edition archive as the publication job's artifact.

## [0.2.0] - 2026-11-19

### Changed

- **Breaking:** part five gains chapter 27 「共用的环境」, on a team's shared
  skills, rules and instruction files: one team repository is the authority,
  copies on each host are derived and checked, taught through TeamAI. Chapters
  27 to 29 become 28 to 30.
- Each Agent layer is now taught through the tool the team uses for it, with a
  hands-on section whose commands and outputs come from recorded runs: model
  and host (AIGW, Ollama, Claude Code, Codex), context (instruction-file
  discovery, semble, code-review-graph), tools (MCP with mcporter, skills with
  skills-manager and skill-scanner, hooks, RTK), boundaries (permission modes,
  path-scoped allow rules, the Codex sandbox, a `PreToolUse` hook, the
  Bitwarden CLI), memory (Hindsight), unattended runs and diagnosis (Hermes
  scheduled jobs, a port conflict), and several Agents (sub-agents, Git
  worktrees and Orca, Hermes kanban, Multica, Paperclip).
- Statements about how an Agent behaves rest on headless runs of 2026-11-16
  and 2026-11-18. Where a run did not reproduce a statement, the passage now
  describes a risk to check rather than a regular behaviour; where a run
  contradicted it, the statement was corrected. Appendix D states every run's
  conditions and counts once.
- Chapter 17's rule experiment rests on two rounds of six runs each, and the
  strong and light models were rerun under the same refusals.
- Appendix A lists install lines and the commands each chapter needs, appendix
  B the commands the chapters teach, appendix C every tool with its version.
- The hands-on material was compressed from 208 to 190 pages without dropping
  an argument, a run's conclusion or a command a reader needs.
- The diagram browser build is declared once, and the diagram task refuses
  clearly when no browser is available. Chinese inside commands and outputs
  uses the sans face. The layout test counts a chapter's closing block as a
  break between paragraphs.
- The publication-inputs gate's time limit is 600 s, a guard against a hung
  run; the suite exceeded 300 s once on a hosted macOS runner.

### Added

- The companion pack holds the second round of control answers and the strong
  and light models' answers of the rerun, with the light model's saved query.

## [0.1.0] - 2026-11-17

### Changed

- **Breaking:** rebuilt the manuscript as an account of work and team
  collaboration in the agentic era, set in a quantitative data team's business
  context, in twenty-nine chapters with four
  practice modules, an epilogue and an afterword. The definition of work yields
  four unavoidable conditions and three working criteria; responsibility stays
  with people, so understanding stays with people. The same question, how
  understanding is reached, is then asked for one person, after work is handed
  to an Agent, and for several people, before the book returns to the person.
  The Agent has a part of its own that explains one Agent layer by layer
  (model, harness, context, tools, boundaries, memory); several Agents and
  evaluation close the handing-over part, after delegation has been taught.
  Chapters on the Agent end with a hands-on section, most run in a
  scratch repository the reader builds in the first-session chapter. Examples are
  scenarios in that context. The figure set is
  six diagrams; the book gains a one-page quick reference; the companion pack
  carries two session briefs with the returned query and the conditions those
  sessions ran under, the unchanged answers of a control group and of one run
  each on a stronger and a lighter model, the hook and skill files of the tools
  chapter, two model-free evaluation files and two Chinese templates in the
  book's own terms, and its self-check has seventeen tests.
- Details that could identify a vendor, a colleague, an internal system or a
  schedule were rewritten or dropped, and the practice figures of the second
  part's fourth exercise were replaced by an invented set; the book was revised
  for argument and teaching, for Chinese prose and for disclosure. Terms are
  explained at first use and keep one meaning, and hands-on steps say where to
  run, what to do and what to expect. The edition acceptance guide now requires
  a cold read of every sentence after the last content edit. The whole book was
  then rewritten for standard written Chinese in the author's register:
  non-standard words and calques replaced, oral fillers and colon-and-semicolon
  chains reduced, and fitting idioms used where they say a thing more exactly.
  The whole book was then rewritten in an objective third-person register: the
  business context is stated once, examples are scenarios that do not claim to
  have happened, nothing stresses who did or wrote what, and details weakly
  related to a point were cut. The preface opens on one scenario whose stake is
  a decision; appendix D keeps the run conditions of the demonstrated sessions
  and the table of premises. A section heading now starts the next page unless
  about six body lines fit under it.
- Check the edition's layout over every body paragraph: the publication test now
  joins Typst's own paragraph positions with the PDF's lines and requires flush
  starts, 16 pt line steps and 32 pt paragraph steps, instead of locating two
  manuscript sentences. Appendix D's sections are found by label, and the
  practice-pack test counts the pack's own tests.
- Build the PDF and the practice archive on both peers. The private peer's
  local macOS runners now run the same `ci-artifacts` recipe as the hosted job
  and keep both files as job artifacts for 14 days. The private peer had lacked
  this job only because its earlier Linux runner could not use the licensed
  Apple fonts. Each released version carries both files on both peers.
- Configure the third-party release age as `0h` in the repository Mise settings,
  keeping the value explicit and adjustable without changing global policy.
- Run private-peer source verification on local macOS arm64 runners, as other
  repositories do, with one runner for protected refs and one for review. The
  runner supplies Mise and its account keeps the
  locked tools between jobs. The earlier Linux job on a department runner, its
  job cache and its 15-minute script deadline are withdrawn; the lock keeps its
  Linux x64 records without a consumer.
- Adopt the verification model of the other repositories ETHOS manages: the
  installed ETHOS release generates both pipelines from
  `.config/ci/verification.toml`, and each job runs the full proof with ETHOS
  0.2.0-beta.10 and uv 0.13.8 locked as tools. A supply task provides the Noto
  faces, Typst packages, test environment and PDF tools against the
  repository's manifests. The hosted publication build remains as the
  repository's own job. The publication-inputs gate's time limit is 300 seconds;
  120 seconds was exceeded under host load. On CI runners Mermaid uses Chrome
  for Testing's headless shell, which the supply task installs checksum-checked;
  Google Chrome did not start under the local runner's launch context.
- Organized synthetic exercises by teaching case, separating reusable templates
  and transfer assessment while preserving fixture bytes and behavior.
- Separated publication layout, diagnostics, supply manifests and third-party
  notices, updating their native task and manuscript consumers.
- Moved the publication Node lock to the 26.13.1 security release, preserving
  the other five tool versions and npm sidecars.
- Bound the native Mermaid task to software rasterization through supported
  Puppeteer configuration, with a real-browser replay regression. Same-host
  stability is qualified; changed raster pixels still require successor review.
- Reworked the opening around a quantitative data department's complete work
  chain, from the research question and source evaluation to modeling,
  production, quality, delivery and feedback.
- Connected tool choices to consequential uncertainties and inspectable outputs,
  and expanded the teaching path from repeated answers to transferable judgment.
- Dated the substantive PDF successor 2026-11-11; reader qualification and source
  integration retain their independent acceptance boundaries.

### Added

- Shared-source native GitHub and GitLab CI for pipeline consistency, formatting
  and all 15 synthetic exercise contracts, with exact-commit checkout and a
  checksum-bound, job-local toolchain. Private-peer execution needs a suitable
  Runner; source CI does not replace full PDF qualification or editorial review.
- Exact macOS arm64 locks for the four CI tools and Linux x64 records for the
  seven native source-CI tools, preserving existing records and npm sidecars.
- A modular Chinese handbook for quantitative data teams, with worked data,
  research, engineering, delivery and team-learning cases, explicit source
  qualifications and decision-led tool guidance.
- A single edition metadata owner and native Typst, Mermaid, formatting and
  verification tasks, with navigable figures and reader references.
- A synthetic practice companion with 15 executable checks covering source
  selection, entity-level reconciliation, effective-date mapping, explicit UTC
  cutoffs, exports, structural search and API contracts.
- A checksum-bound compiler, font and complete Typst package input manifest,
  with native replay and three missing/altered-input regression tests. The
  same-host network-disabled replay matches the delivered PDF. Approved native
  Mise locks now bind six publication tools on macOS arm64; independent-machine
  bootstrap and cross-machine reproduction remain unqualified.
- A repository version source and contributor links distinguishing source
  releases from PDF editorial editions.
- Repository-specific GitLab collaboration and GitHub public-distribution peer
  declarations, with exact signed-source publication and separate remote checks.
- An MIT license for the authored source, copyright 2026 衡阳.
- A locked Python 3.12 verification environment and native JUnit/Cobertura
  reports from the existing test cases, including subprocess exercise coverage.
