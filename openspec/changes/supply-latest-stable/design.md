## Context

See the [proposal](proposal.md). The candidates were read on 2026-11-29 with `mise outdated --bump` under the
repository's `minimum_release_age = "24h"` and `uv lock --upgrade` under `exclude-newer = "24 hours"`; the read is in
the local evidence `supply-latest-stable/inventory.md`.

## Goals / Non-Goals

Goals: every third-party pin of this repository at its latest stable release past the release age, with the checks
and the proof passing on the new versions.

Non-Goals:

- The ETHOS pin, the CI files its model generates and the `mise-action` pin: they move with a new ETHOS binding.
- Python 3.14, for the reason in decision 1, and Python 3.15 (the owner's decision).

## Decisions

1. **Python stays on 3.12 in this Change.** The rule of 2026-11-26 has every governed repository other than ETHOS,
   dmgr and di-effect support Python 3.14 only, each through its own Change. ETHOS 0.2.0-beta.12's repository paradigm
   declares the Python module's floor as 3.12 and reports `repository_paradigm_module_floor:pyproject.toml` when
   `requires-python` declares another lower bound, which blocks every proof. A first draft of this Change moved to 3.14
   (3.14.10 locked and installed, `uv lock` resolved) and met that gap. Declaring `>=3.12` while running only 3.14
   would claim support that no check proves. The move waits for an ETHOS release whose paradigm allows the floor 3.14;
   the gap is reported to the session that coordinates the family's supply moves.
2. **CUE 0.18.0.** ETHOS compiles `.config/ci/pipeline.cue` with its own CUE and reads a repository's CUE only when its
   projection policy declares a supply, which this one does not (the coordinating session, 2026-11-29). No other task
   or check here calls `cue`; the pin dates from when the repository compiled its pipelines itself. 0.18.0's stricter
   closedness and its aligning formatter cannot reach a file that no command of this repository reads with it.
3. **Reviews.** The book's tree, the exercises and the Python line do not change, so the commands review and the
   reading of `5f06c8e` stay valid for the head.

## Risks / Trade-offs

- **Vale 3.29.0** reads the prose with the same styles; the prose gates pass before the commit.
- **DuckDB 2.0.1** runs the exercises' queries in the full proof's tests, which compare their output with the expected
  files.
