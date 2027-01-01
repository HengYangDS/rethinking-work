## Context

The guides qualified the independent-machine PDF bootstrap on the CI macOS ARM64 guest (2026-12-31)
and kept "another machine or another font supply is not proved". On 2027-01-01 the v1.0.13 tag was
cloned fresh in the Parallels guest `CI Linux ARM64`, reached over ssh, and built after `mise install
--locked`, the fonts and Typst packages that `ci-supply` verifies against `publication/supply`, and
`just --justfile publication/justfile pdf 2`. The first compile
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

An independent review by a fresh agent of commit `61447845` found three wording findings and answered the
rest with no finding: the guides credited `ci-supply` with completing the supply on the Linux guest
(its fonts and Typst packages were copied from the host's verified cache and `ci-supply` stopped at its
Homebrew step); the CHANGELOG entry attributed the DejaVu and Homebrew details to both files while only
the docs carries them; and task 1.1's completion condition was weaker than its action. The commit that
records this review answers all three: the docs name the fonts and packages `ci-supply` verifies
against `publication/supply`, the entry separates what README states from what the docs adds, and task
1.1 names the grep. Dates, tag, hashes, the setting, the DejaVu cause, the Homebrew step and the limit
were checked with no finding.
