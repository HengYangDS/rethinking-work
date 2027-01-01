## Context

The guides qualified the independent-machine PDF bootstrap on the CI macOS ARM64 guest (2026-12-31)
and kept "another machine or another font supply is not proved". On 2027-01-01 the v1.0.13 tag was
cloned fresh in the Parallels guest `CI Linux ARM64`, reached over ssh, and built after `mise install
--locked`, the supply steps and `just --justfile publication/justfile pdf 2`. The first compile
produced `bbfb303d…`, differing from the release PDF in the embedded `DejaVuSansMono` font program
because the guest's system DejaVu Sans Mono 2.37 shadowed Typst's embedded font; with
`TYPST_IGNORE_SYSTEM_FONTS=true` the compile produced `543d69cf…`, the release hash. The `ci-supply`
task's Homebrew PDF tools step fails on Linux (no `brew`), after its fonts, Typst packages and `uv
sync` steps; the PDF build does not use poppler.

## Goals / Non-Goals

**Goals:**

- The two guide sentences state the Linux measurement, its setting and its remaining limit.

**Non-Goals:**

- No build, supply or task change; no claim about machines other than the two guests or about a
  different font supply.

## Decisions

- State the setting as a condition, not a default: the repository's `pdf` task is unchanged, and a
  Linux host with a system DejaVu font needs `TYPST_IGNORE_SYSTEM_FONTS=true` for the same bytes.
- Keep "another machine or another font supply is not proved" as the limit.

## Risks / Trade-offs

- [A dated observation] → the sentence carries the dates and the tag; a later supply or Typst change
  re-measures.

## Review

Pending.
