## 1. Diagnostics fixture

- [x] 1.1 Put a part page before the last chapter and end the fixture with a colophon, so `part-opening`
      and `colophon` each decide a chapter's last page, and give `compile_fixture` a root. Complete when
      the clean ledger reads five pages with chapter three on page 4 and a probe removing either query
      fails a ledger test.
- [x] 1.2 Seed a paragraph whose second line, `中。`, stands alone on its page under a line that opens
      with `“`, and add cases that rebuild a copied fixture with another `open-most`, `opening-marks`
      or `body-size`. Complete when emptying `opening-marks` drops the new `alone` entry, the
      `open-most` case reports `opened: []`, the `body-size` case still reports `opened`, and only the
      `opening-marks` case fails on the old fixture.

## 2. PDF tools

- [x] 2.1 Run `pdfinfo` through `pdf-tool` with the failing stub first on PATH and name both tools in
      the docstring. Complete when the test passes and a recipe that missed the shadow would fail it.

## 3. Edition-delivery spec and front-door check

- [x] 3.1 Update the `edition-delivery` delta: move the practice-archive scenario to
      `One versioned edition archive`, scope the front-page requirement's address and archive-name
      clauses, complete the declared-name scenario, rename the errata requirement and require four
      fields and the form as the only route, and state the citation forms. Complete when
      `openspec validate audit-residual-fixes --strict` passes.
- [x] 3.2 Add `.github/ISSUE_TEMPLATE/config.yml` with blank issues disabled and hold the four errata
      fields, the configuration and the template folder's contents in `test_front_door.py`. Complete
      when removing the configuration, a required flag or one field, or adding another template,
      fails the test by name.
- [x] 3.3 Read citations anywhere in an inline code span or inline link target, with an optional `./`,
      a forge `/blob/<ref>/` or `/tree/<ref>/` address, a `#` fragment or `?` query and sentence
      punctuation, and add cases for each. Complete when the new cases fail on the old reader and the
      Changelog test passes on the current text.
- [x] 3.4 Update `tests/README.md` and the test docstrings to match 3.2 and 3.3. Complete when both name
      the four fields, the configuration, the template folder and the citation forms.

## 4. Checks and supply

- [x] 4.1 Name the task's work folder in the three `ci-*.sha256` manifests and create the download's
      folder before fetching. Complete when the checksums resolve under the new paths and no manifest
      names `build/runtime/tool-cache/`.
- [x] 4.2 Map `*.cff` to the YAML parser in `prettier.toml`. Complete when `format-check` passes and a
      broken `.cff` is refused.
- [x] 4.3 Declare and lock Ruff, add the `lint` recipe to `check`, fix the import classification and
      the comments, and hold `target-version` to the Python line in `tests/test_standard_library.py` and
      `docs/how-the-repository-is-built.md`. Complete when `mise lock` adds only Ruff, the `lint` recipe
      passes from the root and from `tests/`, and the new test fails when any declaration disagrees.
- [x] 4.4 Correct the practice-reference rule's token and cases. Complete when `vale test` passes, a
      probe deleting any character this Change added fails it, the new inputs fail on the old token,
      and `prose-check` reports no new finding.

## 5. Diagrams

- [x] 5.1 Correct the paragraph count in `collaboration.typ`, draw the middle source of `context.typ`
      directly to the context node, and give `helpers.typ` one named width for its three wide boxes and
      the hand-off edge's start at the node. Complete when each figure compiles through the book layout
      with no warning.

## 6. Verify

- [x] 6.1 Have the whole change reviewed by a reader that has not seen it, and answer each finding.
      Complete when every finding has its answer.
- [ ] 6.2 Run the full proof on the head through host admission. Complete when every gate passes.
