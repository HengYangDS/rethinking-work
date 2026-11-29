## Context

See the [proposal](proposal.md). The candidates were read on 2026-11-29 with `mise outdated --bump` under the
repository's `minimum_release_age = "24h"` and `uv lock --upgrade` under `exclude-newer = "24 hours"`; the eleven Typst
packages of `publication/supply/typst-packages.sha256` against the Typst package index, and the Noto CJK source of
`noto.url` against its project's releases. The reads are in the local evidence `supply-latest-stable/inventory.md`.
An independent review of the first commit is answered in decisions 2 and 3 and in the risks.

## Goals / Non-Goals

Goals: every third-party pin of this repository at its latest stable release past the release age, with the checks
and the proof passing on the new versions: the Mise tools, the packages of `uv.lock`, the Typst packages and the font
source.

Non-Goals:

- The ETHOS pin and the CI files its model generates, with the GitHub Actions pins in them: they move with a new
  ETHOS binding. The GitLab jobs run on the repository's own runners and pin no image.
- Python 3.14, for the reason in decision 1, and Python 3.15 (the owner's decision).

## Decisions

1. **Python stays on 3.12 in this Change.** The rule of 2026-11-26 has every governed repository other than ETHOS,
   dmgr and di-effect support Python 3.14 only, each through its own Change. ETHOS 0.2.0-beta.12's repository paradigm
   declares the Python module's floor as 3.12 and reports `repository_paradigm_module_floor:pyproject.toml` when
   `requires-python` declares another lower bound, which blocks every proof. A first draft of this Change moved to 3.14
   (3.14.10 locked and installed, `uv lock` resolved) and met that gap. Declaring `>=3.12` while running only 3.14
   would claim support that no check proves. The move waits for an ETHOS release whose paradigm allows the floor 3.14;
   the gap is reported to the session that coordinates the family's supply moves.
2. **The CUE pin is removed rather than moved.** ETHOS compiles `.config/ci/pipeline.cue` with the CUE packaged in its
   release and reads a repository's CUE only when the projection policy declares a supply, which this one does not. No
   task, check, test or CI step here runs `cue`; the pin dates from when the publication recipes compiled the
   pipelines themselves. Moving it to 0.18.0 would make every CI job install a CUE that nothing runs, and one that
   differs from ETHOS's 0.17.1 for anyone who formats the file by hand. The owner's other repositories whose CI ETHOS
   projects and which run no CUE of their own pin none; ETHOS's own release is the one CUE this file needs.
3. **Reviews.** The tool map in the book's appendix names the tools' versions as of November 2026, and oasdiff's cell
   followed the pin; it now reads 1.41. The book's tree therefore changes, and the head needs a new commands review
   and reading in `publication/acceptance/reviews.toml`, which the next Change in this lane records for the final
   head. The exercises and the Python line do not change.

## Risks / Trade-offs

- **Vale 3.29.0** reads the prose with the same styles; the prose gates passed at the commit.
- **DuckDB 2.0.1, oasdiff 1.41.0 and uv 0.13.10** are run only by the full proof's tests: the exercises' queries are
  compared with their expected files, oasdiff's breaking-change check with its exact finding and exit codes, and the
  test environment is synchronized by the locked uv. The readiness gates at the commit do not run them.
- **One proof for the lane.** The full proof runs once, on the lane's final head after the next Change
  (`sample-01dc80a-corrections`), whose tasks carry it; a failure there from these moves is corrected in that lane
  before it lands.
