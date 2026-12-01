## Context

See [proposal.md](proposal.md). uv resolves a universal lock unless `tool.uv.environments` narrows it; with the
declaration, the lock records the markers as `resolution-markers` and `supported-markers` and keeps only the
distributions those platforms can install.

## Goals / Non-Goals

**Goals:**

- The platforms this repository supplies are declared once for the Python lock, as the Mise platform table declares
  them for ETHOS.
- The lock holds nothing that only Windows installs.

**Non-Goals:**

- Moving any package version, or changing the release age the resolver applies.
- A test that searches the lock for Windows names: the declaration is the source, and every `uv run --locked` in the
  checks refuses a lock that does not follow it.

## Decisions

1. Declare the platforms by `sys_platform` (`darwin`, `linux`), not by machine: the checks run on ARM macOS, and
   Linux x86-64 and ARM are both kept, as the ETHOS table keeps Linux.
2. Resolve with plain `uv lock`, not `uv lock --upgrade`: a trial on a copy of the two files (2026-12-01, offline)
   resolved 9 packages, removed colorama 0.4.6, changed no other name or version, and left no Windows wheel.
3. No entry in a specification: no requirement states the lock's platforms, and adding one would repeat the
   declaration.

## Risks / Trade-offs

- A contributor on Windows can no longer synchronise the test environment from the lock. The repository has not
  supported Windows since 2026-11-25.
