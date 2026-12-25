# Rewrite the book's prose rules for a human voice

## Why

The owner read 1.0.6 and found that the whole book still reads as AI-written (2026-12-25). An expert
committee of six roles, two rounds of review, a chair and an independent verifier found the quality
not in words but in predictable syntax and composition: colon-and-semicolon list sentences, paragraphs
opened by a short judgment, one chapter shape repeated (19 of 31 leads close on a question; at least 10
of 31 close on three parallel clauses or a maxim), principles restated chapter after chapter, and
examples that are schematic rather than concrete. Two sources feed it: `book-chinese-prose`'s
`references/composition.md` prescribes "a scene that poses its question" and "one point, carried by its
first sentence", and the book's own method lays a concept table out cell by cell. The owner said
「按建议开工」 on 2026-12-25: change the rule source first, then rewrite pilot chapters.

## What Changes

- `.agents/skills/book-chinese-prose/references/composition.md`: replace the fixed chapter and
  paragraph templates with chapter-form rotation (opening kinds, closing kinds, a turn in every
  chapter), sentence rules (one main assertion, colon and semicolon not the default, pronouns,
  condition markers, verb first), paragraph openings and closings that do not stamp a judgment, the
  fact-pillar rule for a rewrite, and an opening section, "The voice this book sounds like at its
  best", drawn from the book's own passages and their pages (the package limit of six files folds the
  voice standard into this file).
- `.agents/skills/book-chinese-prose/references/human-voice.md`: a scene is a scene, not a diagram:
  a job title, the recorded time, an action, one slip, and where the book already has one, a recorded line;
  and the register note (standard written Chinese, not officialese).
- `.agents/skills/book-chinese-prose/package.toml`: the digest follows the changed package files.
- `CHANGELOG.md`: one Unreleased entry.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. No requirement names the prose rules; `.openspec.yaml` sets `skip_specs: true`.

## Impact

The `book-chinese-prose` Skill package and `CHANGELOG.md`. The book's text is not changed by this
Change; the pilot chapters follow in the next Change.
