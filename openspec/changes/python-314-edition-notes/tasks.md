# Tasks

Scope: move the Python line to 3.14 and the printed licence notes to CC BY 4.0, and record the reviews that cover
them. The book's editorial revision and the edition identity move belong to the rebuild that follows.

## 1. Toolchain

- [ ] 1.1 `.config/mise/config.toml` pins `python = "3.14"` and `.config/mise/mise.lock` records its release for
      both platforms; done when `mise exec -- python -V` reports 3.14 on the lane.
- [ ] 1.2 `pyproject.toml` declares `requires-python = ">=3.14,<3.15"` and `uv.lock` resolves for it; done when
      `uv lock --check` passes and the test environment syncs on 3.14.

## 2. Printed notes

- [ ] 2.1 The edition note in `book/front-matter.typ` and the pack description in `book/back-matter.typ` name
      CC BY 4.0; done when no tracked file outside `openspec/changes/archive`, `CHANGELOG.md` and third-party
      notices describes this repository's licence as MIT except the recorded 0.2.x grant.
- [ ] 2.2 `publication/notes/archive-start.zh.txt` names CC BY 4.0 in its `LICENSE` line; done when the note
      reads it.

## 3. Verification

- [ ] 3.1 `CHANGELOG.md` records the change under Unreleased; done when the light checks pass.
- [ ] 3.2 `publication/acceptance/reviews.toml` records a commands review of this head's trees, notes and Python
      line and a reading of the changed book passages; done when `tests/test_acceptance.py` passes.
- [ ] 3.3 `ethos status` passes on the committed head with no required gaps.

The full proof runs once, on the archive head, as the landing procedure orders.
