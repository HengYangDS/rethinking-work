## Why

`v1.0.2` shipped the edition at `b1acaa1` on 2026-12-20. `dev` now carries the Change `review-remediation`
(2026-12-20) since then: the whole-repository reviews' confirmed findings fixed at their owners in the exercise
queries, the acceptance record's writer, the supply manifests, the layout rules, the edition archive, the prose gate,
the licence text, the CI configuration and the model-call rehearsal. The book's text is unchanged since 1.0.2
(`book/` tree `2ace07d2aa26fa13531548e418187a0eb288317a` at both heads). The owner asked 「用新构建的 PDF 打新版本？」
on 2026-12-21.

## What Changes

- `VERSION` becomes 1.0.3, `CHANGELOG.md` gives it a dated section, and `CITATION.cff` is written by the `citation`
  task.
- The release PDF built at this head with the release inputs the tag will give it is read, and `record-release`
  replaces the `[[release]]` entry with it.
- The 1.0.3 edition archive carries that PDF and the corrected exercises.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: `review-remediation` carried its own `reader-exercises` delta, the other Changes kept their implementations
aligned with the requirements they state, and `skip_specs` records that.

## Impact

`VERSION`, `CHANGELOG.md`, `CITATION.cff` and `publication/acceptance/reviews.toml`. The release follows
`docs/publication-acceptance.md` ("Release") and is recorded by Git, the tag and the forge, GitHub.
