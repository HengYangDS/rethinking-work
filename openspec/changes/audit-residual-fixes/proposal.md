## Why

The whole-repository review of 2026-12-17 (Open Code Review, three models, at 0219016) left 23 findings on
21 points outside the manuscript after `manuscript-spec-fixes` and `check-fixes-2` were archived. They
touch the page diagnostics fixture and its tests, the PDF-tool test, the `edition-delivery` spec and the
front-door check, the CI supply manifests, the Prettier and Ruff configuration, the Vale
practice-reference rule, and three diagrams. Each point was probed in the lane before this Change was
written: a point that asked for a rule to be exercised was probed by breaking the rule or its declaration
and watching whether a test failed.

## What Changes

- The diagnostics fixture exercises every length and mark it declares and both page queries: it adds a
  colophon and a part page before the last chapter so `part-opening` and `colophon` each decide a
  chapter's last page, seeds a paragraph whose second line, `中。`, stands alone on its page under a line that opens
  with `“`, and rebuilds a copied fixture with another `open-most`, `opening-marks` or `body-size`.
- `tests/test_pdf_tools.py` runs `pdfinfo` through `pdf-tool` too, with the failing stub first on PATH.
- The `edition-delivery` spec states what its checks hold: the practice-archive scenario moves to "One
  versioned edition archive" and names the folder's list; `Edition facts declared once` lists what a
  declared change reaches and that the front page is changed with it; the front page requirement scopes
  "no such page elsewhere" to another address and accepts the archive name with `<版本号>`; the errata
  requirement is renamed and requires all four fields and the template folder's contents so the form is the
  only issue route; the changelog requirement states the citation forms its check reads.
- `.github/ISSUE_TEMPLATE/config.yml` disables blank issues; `tests/test_front_door.py` requires the four
  errata fields, that configuration and the template folder's contents, and reads citations anywhere in an
  inline code span or an inline link target, with an optional `./`, a forge `/blob/<ref>/` or `/tree/<ref>/`
  address, a fragment or query and sentence punctuation.
- `tests/test_standard_library.py` holds `target-version` in `.config/checks/ruff/ruff.toml` to the
  Python line, and the build guide names it.
- The font archives `ci-supply` downloads go to its own work folder; Prettier parses `*.cff` as YAML;
  Ruff is declared in Mise and locked, run by a `lint` recipe in `check`, and its import classification no
  longer depends on the working directory.
- The Vale practice-reference rule stops flagging counts whose number has more than one character, stops
  missing references followed by a word that begins with an excluded character, and its cases hold a
  bare count for every excluded measure word and digit.
- Three diagrams state their counts and rules truthfully: the chapter has three paragraphs, the middle
  source reaches the context through one vertex, and the main session box takes a named width and the
  hand-off edge starts at its node.
- `CHANGELOG.md` records the change under Unreleased.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `edition-delivery`: six requirements are restated to match what their checks hold — the practice
  archive belongs to `One versioned edition archive`, the declared-name and front-page scenarios name
  every declaration and the check's scope, the errata requirement is renamed and requires four fields
  and the template folder's contents so the form is the only issue route, and the changelog requirement
  states the citation forms it reads.

## Impact

`tests/fixtures/diagnostics/layout/style.typ`, `tests/fixtures/diagnostics/book.typ`,
`tests/test_diagnostics.py`, `tests/test_pdf_tools.py`, `tests/test_front_door.py`,
`tests/test_standard_library.py`, `tests/README.md`, `openspec/specs/edition-delivery/spec.md`,
`.github/ISSUE_TEMPLATE/config.yml` (new), `publication/supply/ci-noto.sha256`,
`publication/supply/ci-noto-serif.sha256`, `publication/supply/ci-charis.sha256`,
`.config/checks/prettier/prettier.toml`, `.config/checks/ruff/ruff.toml`, `.config/mise/config.toml`,
`.config/mise/mise.lock`, `publication/justfile`,
`.config/checks/vale/styles/book/derived-practice-references.yml`, `diagrams/collaboration.typ`,
`diagrams/context.typ`, `diagrams/helpers.typ`, `docs/how-the-repository-is-built.md`, `CHANGELOG.md`. The
book's text, the exercises and the layout are unchanged.
