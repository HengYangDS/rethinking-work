## Context

`edition_inputs` reads the signed `v<VERSION>` tag to tell a release checkout from a draft and dates a
release edition by the version's dated `CHANGELOG.md` section. The two book files were written when the
date came from the tag's signature time; they still say so.

## Goals / Non-Goals

**Goals:**

- `book/README.md` and the comments in `book/metadata.typ` state the rule the task and the record apply.

**Non-Goals:**

- No change to `edition_inputs`, the record or the build; no printed sentence or PDF byte changes.

## Decisions

- Edit comments and README only. The PDF is built from Typst expressions, and comments and
  `book/README.md` are not part of them, so the 1.0.13 release PDF stays the edition's bytes.
- The `_recorded-date` comment in `publication/justfile` gets the same pass: "the tag's own build after
  it" names the noun its sentence had left out; no recipe line changes.
- One Change for the two files: they state one rule in two places.

## Risks / Trade-offs

- [The book tree moves and the proof requires recorded reviews] → a fresh reader reads the changed
  passages; one commands review and one reading review are recorded for the new tree before the proof.

## Review

An independent review by a fresh agent (read-only) reported two findings: `tasks.md` recorded the
Change's own archive, landing and retirement (now workflow in the Scope line), and `proposal.md` said
three comment blocks state the rule where two do. Both are answered here. It confirmed the comments
match `edition_inputs` and no stale tag-date sentence remains.
