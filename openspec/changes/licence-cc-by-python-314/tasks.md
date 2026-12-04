# Tasks

Scope: relicense to CC BY 4.0, upgrade Python to 3.14, upgrade supply-chain tools to current stable. New scope
enters as a task here before it is worked.

## 1. Licence

- [x] 1.1 `LICENSE` holds the CC BY 4.0 plain text; `pyproject.toml` declares `LicenseRef-CC-BY-4.0` as a string;
      done when `ethos status` reports no licence gap.
- [x] 1.2 `README.md`, `book/front-matter.typ`, `book/back-matter.typ`, `publication/notes/archive-start.zh.txt`,
      `publication/rights/third-party-notices.md`, and `publication/rights/neat-book-notice.md` name CC BY 4.0;
      done when no tracked file outside `openspec/changes/archive` and `CHANGELOG.md` refers to this repository's
      licence as MIT.

## 2. Python and supply chain

- [x] 2.1 `pyproject.toml` declares `requires-python = ">=3.14"`; `.config/mise/config.toml` pins `python = "3.14"`;
      `.config/mise/mise.lock` resolves to 3.14.10 on both platforms; `uv.lock` re-resolves under 3.14; done when
      `mise install` succeeds and `uv lock --check` exits 0.
- [x] 2.2 Node, Typst, prettier and uv are pinned at their current stable releases in `config.toml` and
      `mise.lock`; done when `mise install` succeeds.
- [x] 2.4 ETHOS moves to 0.2.0-beta.13 in `config.toml` and `mise.lock`, and the lane selects it; done when
      `ethos --version` in the lane reports 0.2.0-beta.13 and `ethos status` no longer reports
      `repository_paradigm_module_floor`.
- [x] 2.3 `publication/acceptance/reviews.toml` declares `python = "3.14"`; done when
      `tests/test_acceptance.py` passes.

## 3. Verification

- [ ] 3.1 The changelog records the change; done when the light checks pass.
- [ ] 3.2 `ethos status` passes on the committed head with no required gaps.
- [ ] 3.3 `tests/test_acceptance.py` passes (Python line declared in `reviews.toml` matches `mise config`).

The full proof runs once, on the archive head, as the landing procedure orders.
