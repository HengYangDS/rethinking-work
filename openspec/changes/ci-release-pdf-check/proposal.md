# Check a tag's release PDF against the release reading in the publication job

## Why

The tag event's GitHub `publication` job builds the PDF on a hosted runner — a third machine beside the two
CI guests — but only runs `ci-artifacts`: it prints the SHA-256 and uploads the PDF, and no step refuses a
PDF whose bytes differ from the one the release reading read. `_read-pdf` makes that comparison for
`release-assets`, which runs on the maintainer's checkout, and `tests/test_practice_pack.py` covers it
there; the hosted runner's tag build is not held to it.

## What Changes

- `.config/ci/pipeline.cue`: the `publication` job gains a tag-only step after the build that runs
  `just --justfile publication/justfile _read-pdf`; `ethos lane project` writes `.github/workflows/verify.yml`
  from it.
- `publication/justfile`: `_read-pdf` prints the matched SHA-256, so the job log records which PDF the
  hosted runner built.
- `publication/README.md`, `docs/how-the-repository-is-built.md`, `docs/publication-acceptance.md` and
  `CHANGELOG.md`: state the tag check and that the hosted runner joins the qualified list once its next
  tag job passes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: `.openspec.yaml` sets `skip_specs: true`.

## Impact

`.config/ci/pipeline.cue`, `.github/workflows/verify.yml` (generated), `publication/justfile` and the guides.
