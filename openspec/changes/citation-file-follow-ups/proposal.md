## Why

The `citation-file` Change left three follow-ups (its tasks 1.4 and 3.2), and the Change
`bind-ethos-beta-15-and-declare-cc-by`, which declared `CC-BY-4.0` and added lock rows, left two more:

- ETHOS 0.2.0-beta.15 reports, without blocking, that the three guides under `docs/` still carry the document
  vocabulary it retires: `state: active`, which it now writes `canonical`, and the `canonical_for` relation.
  `CONTRIBUTING.md` carries the same two fields, outside the docs root that the audit reads.
- The four `[script]` tasks of `publication/justfile` open with `#!/usr/bin/env bash` and `set -euo pipefail`, but
  just 1.59 runs a `[script]` recipe with its `script-interpreter` setting, `sh -eu` by default, and reads the
  shebang as a comment. The tasks work only because macOS's `/bin/sh` is bash 3.2.
- `just --list` shows the last comment line above a recipe, so five tasks are listed with half a sentence and
  `ci-supply` with its second sentence.
- The `citation` task strips a `LicenseRef-` prefix that `pyproject.toml` no longer has, since it declares
  `CC-BY-4.0`.
- The Changelog entry of `citation-file` says the lock moves ETHOS alone. That is true of that Change, but in the
  Unreleased section it reads as the release's whole lock change, and the entry below it states the linux-arm64 rows
  of nine other tools.

## What Changes

- `ethos lane repair-paradigm` rewrites the three guides' front matter to `state: canonical` and `relations: {}`;
  `CONTRIBUTING.md` takes the same two lines.
- `publication/justfile` sets `script-interpreter := ['/bin/bash', '-euo', 'pipefail']` once, and the four script
  tasks drop their shebang and `set` lines.
- The six tasks whose explanation runs over one line state their summary in a `[doc]` attribute, and the comment
  above keeps only the detail.
- The `citation` task passes the declared licence identifier through unchanged.
- The `citation-file` entry in the Changelog drops the clause that the lock moves ETHOS alone, and the Changelog
  records this Change.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. No requirement names the guides' front matter, the tasks' interpreter or their listing; `CITATION.cff` stays
byte for byte as it is, so `.openspec.yaml` sets `skip_specs: true`.

## Impact

`docs/README.md`, `docs/how-the-repository-is-built.md`, `docs/publication-acceptance.md`, `CONTRIBUTING.md`,
`publication/justfile` and `CHANGELOG.md`. The book, the edition and `CITATION.cff` do not change.
