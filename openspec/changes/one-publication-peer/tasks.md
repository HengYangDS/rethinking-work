# Tasks

## 1. One peer in the declarations

- [ ] 1.1 `.ethos/release.toml` declares `github` alone, in the public-distribution role, with its remote and its CI surface; done when `ethos status --json` reports pass and the topology it reads names one peer.
- [ ] 1.2 The GitLab CI surface is gone — `.gitlab-ci.yml` deleted, and `.config/ci/verification.toml`, `.config/ci/runners.toml`, `.config/ci/pipeline.cue` and `.config/checks/ci-projection/policy.toml` declare no GitLab input — done when `ethos lane project --check` passes with one projection and no file that names a GitLab runner remains under `.config/`.

## 2. One peer in what the repository says

- [ ] 2.1 `README.md`, `CONTRIBUTING.md`, `docs/how-the-repository-is-built.md`, `docs/publication-acceptance.md` and `publication/README.md` describe one peer, its CI, its release pages and its addresses; done when no document that describes the repository as it now stands says two peers, and the Changelog's history keeps its own words.
- [ ] 2.2 `.config/ci/verification.toml`, `.ethos/profile.toml` and `publication/justfile` state each remaining parameter's reason against the runner that reads it, and `tests/test_acceptance.py`'s note no longer names a GitLab flag; done when `just --justfile publication/justfile check` passes.
- [ ] 2.3 The `source-verification` and `edition-delivery` requirements read for the declared peer; done when `openspec validate --strict one-publication-peer` passes and each `MODIFIED` requirement restates its complete block.
- [ ] 2.4 `CHANGELOG.md` records the retirement under Unreleased; done when its entry names the owner's word of 2026-12-16 and the surfaces that went with it.

## 3. Proof and closeout

- [ ] 3.1 The generated `.github/workflows/verify.yml` carries the head's declarations with no change beyond what `ethos lane project` writes; done when `ethos lane project --check` passes on the committed head.
- [ ] 3.2 The full proof passes on the head that lands; done when the proof reports pass with every gate.
- [ ] 3.3 The checkout stops naming the GitLab remote after the head lands; done when `git remote -v` lists `github` only and `ethos status` still passes.
