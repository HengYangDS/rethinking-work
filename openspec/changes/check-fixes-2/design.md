## Context

A whole-repository review by three models (`build/evidence/full-audit-20261217/ocr-summary.md`) and the delta
review of the fifth-audit-fixes head (`build/evidence/deep-retrospective-20261217/ocr/ocr-delta-*.json`) found
defects outside the manuscript. `build/evidence/full-audit-20261217/next-change-scope.md` groups them by what a
fix touches; `build/evidence/deep-retrospective-20261217/notes-editor-checks.md` lists the points of the
ponytail audit that stand. Each confirmed point is reproduced by a probe or a test before it is fixed.

## Goals / Non-Goals

The goal is that every check finds what its rule states, every record check refuses what it should refuse, the
rights notices state what their sources grant, the contributor docs describe the repository as it is, and the
tests of this Change fail on the old code and pass on the new. Not in scope: the manuscript (`book/`,
`exercises/`), `publication/layout/`, and the spec prose that `manuscript-spec-fixes` owns — another lane holds
them — and any publication, release or tag authority.

## Decisions

- `split_code` matches a block line only where the printed lines read it whole: a printed line starts the block
  line it prints (`want.startswith(printed)`), and a printed line shorter than the block line continues onto
  the lines below it, which together read `want`; a line that does not complete the block line is not a match.
  A prose word that is a prefix of a block line (`echo` above `echo hello`) is therefore skipped, as is a
  block opening like an earlier block's line. A match returns the span's first and last printed line: the scan
  for the next block line starts after the span, and the page cursor (`seen`) after a block is the line after
  its last span, so a following block cannot anchor on a wrapped continuation. When every line is found on the
  first page the block is whole and is skipped (`for ... else` clears the remaining lines) — the regression of
  e693e7d. A block with no non-blank line is skipped before the lookup. When the remaining lines are not all
  found on the next page, the lines found there still count as the block's part on that page, so a block
  spanning three pages is reported at its first boundary and matched on to the next pages: each boundary whose
  smaller part has fewer lines than `least_lines` is reported as `(page, above, below)`. The parted-command
  scan is removed: the last block line found on the first page is the command that ends there, found by the
  block scan itself.
- `--input` on the shared parent and on the subcommands write distinct destinations and are concatenated after
  parsing in command-line order, so a value given on either side of the command reaches Typst.
- `read_rows` skips only blank lines and the ledger's own non-row text (the `total pages` header); any other
  line whose first field is not a digit is refused by name, as a malformed row is.
- `report_slack` reads `book.page_total()` once and refuses a ledger row whose `first` or `last` page lies
  outside `1..total` by name, before indexing the pages.
- `record.py` finds record blocks by lines that start (after whitespace) with `[[`, so an indented valid table
  is read as the table it is; a block that parses to a table whose fields have the wrong shape, and a TOML
  document that does not parse, end with the module's refusal (exit 2), not a traceback.
- The acceptance and front-door tests check the shapes the records declare: a release PDF is 64 hex digits, a
  comment inside a record is refused, a `read` entry covers its timestamp inclusively; the commands-review
  identity includes `tests/test_exercises.py` through the test count the note prints; a release is a tag on
  `main` only; the archive name requires the repository's own name and version form.
- A probe of Vale 3.30.0 showed that one `existence` rule applies its lookaround and its plain tokens
  alike: the delta review's reading that a lookaround token is skipped when another fires was wrong, so
  the half-width-punctuation rule stays one rule and gains the tokens the delta found missing. One token
  passes a colon pair such as `主题::键`; another flags a pair opened with either width, holding at most
  60 non-parenthesis characters on one line and closed by a half-width `)` before a Chinese character,
  unless it follows an ASCII letter, digit, underscore or `#`. A probe showed `\w` in Vale's regexp2 is
  ASCII-only: `用Python(3.12)跑一遍。` and `Smith(2020)的研究。` pass, while `Café(2020)的研究。` and the
  mixed-width `智能体（Agent)的基础。` fail; `\p{Han}\(` still flags a half-width `(` directly after a
  Chinese character, so a longer pair after one is flagged at its opening mark. `decided-terms.yml` maps
  `有权的人` to `决策负责人`, and its `头一` comment says where the rule cannot tell by sense. The prose
  spec states the exemption the rule holds.
- The prose check covers every governed Chinese path: `vale.ini` gives `exercises/**/*.zh.md` and
  `publication/notes/*.zh.txt` a path-scoped section of the book style (a global Markdown section would
  flag unrelated Markdown across the repository), `activation.toml` lists `book/**`, `diagrams/**`,
  `publication/**/*.zh.txt` and `exercises/**/*.zh.md` for `book-chinese-prose`, and `prose-check` runs
  Vale over `book/`, `diagrams/`, `exercises/` and `publication/notes/`.
- ETHOS's code-size rule holds each file to 500 effective lines, and the added split-code cases took
  `publication/diagnostics/page_diagnostics.py` to 530 and `tests/test_diagnostics.py` to 512. The module
  is split by ownership: `pdf_pages.py` reads one page's lines and body, `layout_rules.py` holds the five
  rules, and `page_diagnostics.py` keeps the book evaluation, the reports and the command line,
  re-exporting the moved names so existing importers are unchanged. Running it under `python -I` leaves
  the repository root off `sys.path`, so the script adds the root before importing its siblings by
  package path. The rules' direct cases move to `tests/test_diagnostics_rules.py`.
- Configuration points that the audit named for a probe are probed first; each confirmed one is fixed at its
  owner and each refuted one is recorded in this design with the probe result, not changed.
- `coverage.toml` (neon#33, carbon#16, astra#137) was refuted by probe: a coverage run of
  `tests/test_record.py` and `tests/test_diagnostics_rules.py` under this configuration reported
  `publication/acceptance/record.py` at 95% (75 of 77 lines) though the tests only start it with `python -I`,
  and listed `layout_rules.py`, `pdf_pages.py` and `page_diagnostics.py` beside it although neither folder
  has an `__init__.py` (19 files in all). The comment now names both modules under `publication/`.
- The pytest configuration (astra#2) is confirmed and stays at its ETHOS carrier: `.config/checks/pytest/pytest.toml`
  lies below the root, so a bare `pytest` from the root reads no configuration and collects
  `exercises/cases/export-regression/test_export.py` (158 tests collected, the fixture's 2 among them). Moving
  the settings into `pyproject.toml` leaves the paradigm gap
  `repository_paradigm_embedded_policy:pyproject.toml:tool.pytest`, which keeps `[tool.pytest]` out of package
  manifests, and the paradigm's root catalogue refuses a config file at the root; the carrier is fixed and
  passed explicitly. The justfile runs `python -m pytest --config-file .config/checks/pytest/pytest.toml
--rootdir .` (156 tests collected, no fixture), and `just test` and the proof are the supported runners.
  neon#19 was refuted by probe: pytest resolves the `paths` type against the config file, so
  `pythonpath = ["../../.."]` resolves to the repository root and `python -P -m pytest --config-file
.config/checks/pytest/pytest.toml --rootdir . tests/test_references.py` passes 3. fable#157's comment now names
  the pattern as the repository's test-module pattern, and fable#158's comment names `--rootdir` as `cache_dir`'s
  base.
- Four Vale rules are corrected with cases and `vale test` passes (38 cases in 8 files):
  `appendix-row-pointers` matches `中的` as one word (`(?:中的?|的)?`) instead of one of its characters;
  `derived-chapter-references` and `derived-part-references` drop the 12-character cap and accept `第` inside a
  run (`第[一二三四五六七八九十、至第]+章`), so a long run is flagged whole; `avoided-words` reads `更较最`
  before `强的模型`/`轻的模型` with a lookbehind instead of consuming the character, so `大半东西` reports both
  words; `decided-terms` adds `回手口` to the characters that end a word in `头` (`回头一次`, `手头一份`,
  `口头一句`) and maps `有权的人` to `决策负责人`.
- `vale.ini`'s note exemption moved from `TokenIgnores` to one `BlockIgnores` pattern that matches both call
  forms `#note("原话", [...])` and `#note("原话")[...]` with optional spacing, nested brackets and paragraphs;
  the pack-code block accepts a trailing comma in its argument list. Cases in `book.test.yml` cover each form,
  the nested bracket, the paragraph break and the trailing comma.
- The justfile now records each compile and reads that record: `pdf` writes `compile.inputs` (the `--input`
  arguments it compiled with) and `compile.deps` (Typst's `--deps` list of every file it read) beside the PDF,
  and removes all four files before a compile; `diagnostics` and `ledger` pass the recorded inputs rather than
  recomputing them, so a report on a `release` build reads the same edition as the PDF. `_settled` refuses a PDF
  without a complete record, or one whose recorded input file is missing or newer than the PDF, and
  `edition-archive` depends on it: the standalone archive no longer pairs an old PDF with other sources.
  `edition_inputs` reads a tag's date only through its signature block, so an unsigned annotated tag or a
  lightweight tag gives a draft; `release-assets` clears its output directory in its first prerequisite; the
  archive is staged in a per-run `mktemp` directory and renamed into place, so two invocations share nothing
  and a failed run leaves no partial archive; a tracked input name containing a newline is refused by name.
  `tests/test_practice_pack.py` holds each case.
- `tests/test_exercises.py` sets `PYTHON_COLORS=0` in the child unittest environments and runs the export checks
  under `FORCE_COLOR=1`; it reads `AGENTS.md` as UTF-8 and runs that test under a C locale. `tests/test_layout.py`
  matches each printed line to one printed occurrence in order (no reuse) and reads a specimen through its exit
  status and diagnostic text rather than a raised warning. The diagnostics fixture seeds the `opened` rule with
  an over-spaced Han pair and the check asserts its page.
- Mise's `[settings.task] run_auto_install = false` makes `mise run` report missing tools instead of installing
  them, as the README states; the uv comment says the locked uv runs when the recipe starts through Mise. The
  single `minimum_release_age` (fable#70) is recorded, not changed: it cannot admit the pinned ETHOS release at
  once and still refuse another tool's young release by the same exact pin; which of the two the
  source-verification requirement yields to is the spec's choice, and this Change changes no pin.
- `pipeline.cue` selects the first runner declared for GitHub that matches `^macos`, and projection fails when
  none is declared (fable#10); a tag event runs `_release-edition` before `ci-artifacts`, so a tag that is not
  this checkout's signed release edition fails the job rather than building a draft (fable#15); the comment
  above `outputs` says the glob's extension selects one output (fable#16). `ethos lane project --apply`
  regenerated `.github/workflows/verify.yml` and `--check` reports it conforming. Two model-level findings are
  recorded, not changed here: `compiled.providers.github.concurrency` is refused by the projection schema (a
  probe adding it failed with `field not allowed`), and the checkout ref
  `github.event.pull_request.head.sha || github.sha` comes from the installed model; both belong to ETHOS's
  verification model (fable#11, astra#135, astra#136).
- `.ethos/profile.toml`'s timeout comment states the measured local range (26–29 s at three recorded heads);
  `tests/test_profile.py` holds the gate list, the `[[proof.gates]]` declarations and the code-correctness map
  to the same gate ids. The errata template accepts `cover` in the page field and an element name with its
  printed label in the text field for a figure or the cover. `.gitattributes` gives `make_inputs.py` and
  `model_ruler.py`, the two exercise Python files the repository's tests run, `ethos-role=code`; `zero_task.py`
  stays `ethos-role=docs`, as `coverage.toml` omits it: no test runs it, and readers run it with their own
  Inspect install (neon#20). `.gitignore` ignores the eval template's `results.json`, `logs/` and `runs/`.
- The code-quality points are answered at their owner: `tables()` refuses a `#` comment line, a failed compile
  removes its temporary directory (`edition.build()` cleans its scratch folder on any exception; a probe whose
  evaluation raised left none behind), an unknown chapter in `slack` is refused by name, the running-head test
  reads the head's words left to right before stripping each expected piece from its start instead of its
  first substring match (`tests/test_publication.py`), the three folio strips share `pdf_pages.body_range`,
  and `record.py` writes its file through a temporary file in the same directory renamed over it
  (`tests/test_record.py`).
- The Neat Book notice is the pinned release's `THIRD_PARTY_NOTICES.md` quoted verbatim as one blockquote
  (astra#347, fable#97); the earlier text had rewritten its licence statements under this repository's
  MIT-to-CC BY change. `tests/test_rights.py` removes the quote prefix and compares the result's SHA-256
  with the manifest's `preview/neat-book/0.1.0/THIRD_PARTY_NOTICES.md`, so the quoted bytes change only
  with the pinned release. Prettier realigns tables inside a quotation and would change those bytes, so
  `prettierignore` names this one quoted file.
- `third-party-notices.md` states only what its sources grant (fable#18, #79): the publisher notice is
  named as the complete notice retained in its own document, and its statements about the example book
  are described as the publisher's examples, not an assertion that this edition uses every listed asset.
  A new section lists the language icons this edition prints: the six tags in the book (`sh`, `json`,
  `md`, `python`, `sql`, `yaml`), the icon codly-languages 0.1.10 binds to each, its Devicon or
  vscode-icons set and MIT grant, and the Python PSF trademark note; Neat Book's code setup displays
  those icons (`display-icon: true`). The tool sentence points to `.config/mise/config.toml` and
  `publication/brewfile` as the declaration of what the build and its checks run (fable#19), and the
  sentence about a dependency audit is removed (fable#26). fletcher's URL was confirmed against the bound
  `preview/fletcher/0.6.0/typst.toml` (`repository = "https://github.com/fletcher-package/fletcher"`) and
  is unchanged (fable#74). `tests/test_rights.py` also checks that every face in
  `edition.declared()["declared faces"]` and every package root the manifest pins is named in the notices
  (fable#27).
- The `book-chinese-prose` Skill states what its own rules do (fable#6, #8, #9, #21, #22, #71–#73, #75–#77,
  carbon#1, #2, #5, #8, #10–#15, neon#4, #5, #26–#29, astra#2, #140–#144): the reading brief's sixth lens
  is `F, machine-made` and it ends with up to three priorities or a statement that the change has no finding;
  `terms.md` leaves the guidelines' grade, tier and duty names to the department and gives the sense rule for
  落地; `translated-forms.md` keeps `各人先写下自己的评定，再一起核对` and `指出了自己的工作最可能错在哪里`;
  `composition.md` cites the book's own 信、达、雅 section, names the quoted-title forms worth searching and
  says where `book-prose` stops and the reader decides; `human-voice.md` states the C and D branches; `SKILL.md`
  points the layout check at the `pdf` recipe and says which paths the prose gate covers and which rest on the
  reader. The `book-delivery` Skill names ETHOS 0.2.0-beta.15 (the pin in `.config/mise/config.toml`), reads the
  guidance at `governance_context.agent_guidance.path`, bounds its wait for a run and reconciles the remote ref
  even when no run exists, adds the retire step the acceptance guide's Release section orders, and merges its two
  ETHOS-invocation steps so its workflow stays at the eight-step limit of the skills gate (fable#2,
  #7, #13, #14, #69, carbon#3, #9, neon#22, #23, astra#3, #145). Both `package.toml` digests are recomputed from
  the edited files (`book-chinese-prose` `sha256:ea331f3a…`, `book-delivery` `sha256:0c86937e…`); no test holds
  a Skill's stated ETHOS version to the config pin (fable#69's suggestion is left as the pin is read at upgrade).
  `.agents/skills/README.md` repeats each Skill's description scope (fable#12, #14).
- The `book-decided-terms` style maps `拍板的人` and `有权决定的人` to `决策负责人` and `评审的人` to `评审人`,
  with a test case for each and one for `评审的人` (fable#71, neon#28, carbon#10); `vale test` passes 40
  cases and `prose-check` reads 63 files with no error, which also brought the one `审的人` in
  `exercises/assessment/leading-views.zh.md` to `评审人`.
- The contributor docs state the repository as it is: `README.md` names pull requests targeting `dev` or
  `main` and manual dispatch as the workflow's triggers (fable#24, neon#1, astra#154), gives the MIT editions
  as 0.1.0 and 0.2.0 through 0.2.11 — the range read from `LICENSE` at the tags, 0.2.12 onward being CC BY 4.0
  (fable#78) — and gives `test-env` (or `ci-supply`) as the one-time step before `check` on a new machine
  (astra#155). `SECURITY.md` scopes the pinning claim to the Mise-locked tools, the Typst packages, the fonts
  and the Python lock, naming Poppler (unversioned in `publication/brewfile`) and the hosted runner's own tools
  as not pinned (fable#23, neon#18, astra#156). `AGENTS.md` includes creating a source file in the prewrite rule
  (astra#153); `CONTRIBUTING.md` gives `tests/test_front_door.py` as the targeted test for reader-section and
  errata-form edits (astra#8). `publication/README.md` weakens its recipes claim and lists `format`,
  `format-check`, `prose-check` and `test-proof` (fable-live-scan#25), scopes the no-install claim to the
  inspection tasks and names `ci-supply` and `test-env` as the exceptions (fable-live-scan#24, astra#122), says
  `ci-supply` installs the PDF tools when missing, and limits both face-pinning statements to what `ci-supply`
  and the family-name test enforce (fable-live-scan#144).
- `docs/how-the-repository-is-built.md` says the checksums are verified by `ci-supply` and the tests compare
  face families and package listings (fable#85, astra#200); the edition's identity is a tag whose signature
  block is present, not a verified signature, the test holds the tag, the PDF and archive names come from the
  title or project name and `VERSION`, and the pre-tag `pdf "" <tag date>` reading and its digest check are
  named (fable#83, #84, neon#39, astra#199); the proof's triggers are the pull requests targeting `dev` or
  `main` and manual dispatch (astra#154); `tests/README.md` gains the `test_practice_pack.py` and
  `test_pdf_tools.py` entries the list lacked (fable#56). `docs/publication-acceptance.md` states the guide
  binds every contributor with roles named in each rule (fable#57), lists only the checks that exist and says
  when they run, leaving first-person narration and declared internal names to the reader (fable#86), names
  six reading lenses (fable#41, neon#40), and moves the release Change's archive after `record-release` in
  step 2 (fable#94). `CHANGELOG.md`'s 0.2.11 section names 做法清单 as the practice cards' name with 要点 as an
  intermediate draft name (astra#6) and marks the intermediate page counts as draft builds beside the released
  200 pages (astra#7). The prose spec delta adds the modified `Chinese prose` requirement with the
  machine-made lens in the reading scenario.

## Risks / Trade-offs

`split_code` now requires the printed fragments of a wrapped line to join exactly to the block line after
whitespace normalisation; a wrap that hyphenates or alters characters would not match and would leave the
block reported from that line. Wrapped lines are joined with a space or with none, whichever continues the
line. The three-page loop reports one tuple per thin boundary; a block with a thick boundary and a thin one is
reported only where it is thin.

## Review

A reader that had not seen the Change reviewed 57dc8cdb in an isolated worktree and raised six points, each
answered in the Change:

1. `composition.md` named a gate that does not exist: no Vale rule reads `下表`, so the sentence now leaves
   `下表` followed by a pointer with the editor, and names only the bare `#chapref(...)“……”一行` form as held
   by `book-prose` (the spec's "A pointer the gate cannot see" governs the rest).
2. `composition.md`'s two-row example passed no `row`, which `tabref` returns early from without checking a
   cell; it now uses the book's two-call form `#tabref(<tag>, row: [A])与#tabref(<tag>, row: [B])两行`.
3. `book-delivery` pointed at release step 3 for drafting the release notes; the rule is in release step 5,
   and the pointer says so.
4. `main_ref()` took the local `main` branch over the remote-tracking one, so a local `main` behind the
   peer's could drop a fetched release tag; it now prefers the remote-tracking branch and falls back to the
   local one, with a case whose local `main` sits behind `refs/remotes/github/main`.
5. The tie test restated `max()` and a comprehension over a local list instead of the rule the record check
   reads; the latest-instant selection is now `latest_reviews()`, called by both tests.
6. The `release-assets` rerun case failed at `build` before reaching `_read-pdf`; it now calls
   `_clear-release-assets` then `_read-pdf`, asserts the SHA-256 refusal, and checks the attachments are gone
   before a rerun that fails leaves none.

The Change also edits one word of the `exercises/` tree, so the head's commands review is recorded in
`publication/acceptance/reviews.toml` after the answers and before the proof.

## Migration

None.

## Authority

The owner's goal of 2026-12-16 to fix every confirmed point (O318) and of 2026-12-17 to start the next item of
the retrospective's plan. This Change grants no publication, release or tag authority.
