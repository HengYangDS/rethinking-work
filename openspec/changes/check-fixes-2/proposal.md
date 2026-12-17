## Why

The whole-repository review of 2026-12-17 (Open Code Review, three models, at 0219016) and the delta review of
ed5d9be found defects outside the manuscript in the diagnostic checks, the acceptance records, the Vale rules,
the tests, the publication recipes, the rights notices and the contributor docs. The delta review also found
that fifth-audit-fixes (e693e7d) broke `split_code`: a whole multi-line block is no longer skipped on its first
page, so a later page repeating one of its lines reports it as split and moves the next block's cursor past its
own lines; a block anchored on a prose word that is a prefix of its first line counts the prose line as part of
the block; the end of a wrapped line is not tracked; and a whitespace-only block raises `IndexError`. Each point
in the first seven groups below was reproduced by a probe or a test before it is fixed; the config points
marked for a probe are fixed only when the probe confirms them.

## What Changes

- `split_code` skips a whole block, matches a block line only where the printed lines read it whole (a wrapped
  line is the printed lines that join to it), advances its page cursor past a wrapped line's last printed line,
  skips a block with no non-blank line, and follows a block that spans three pages to report a thin part at each
  page boundary. Its tests gain the cases the delta review named, and the second scan for a parted command is
  removed because the first scan already gives the line it ends on.
- `page_diagnostics.py` merges `--input` values given before and after the subcommand, refuses a ledger row whose
  first field is not a digit, and refuses a `slack` ledger whose chapter pages lie outside the PDF.
- `publication/acceptance/record.py` splits record blocks at any indentation and refuses a field or a TOML
  document of the wrong shape with its exit 2 message; `tests/test_acceptance.py` requires 64 hex digits for a
  release PDF, refuses a comment in a record, counts a `read` entry that covers an equal timestamp, counts
  `tests/test_exercises.py` in the commands-review identity, and counts a release tag only on `main`.
- The Vale rules stop flagging `主题::键`, map `有权的人` to the term the style holds, and gain the cases the
  delta review found missing; the prose spec states the exemption its rule already holds.
- `.agents/skills/activation.toml` names the notes where they live and runs the prose check on every governed
  path; the `release-assets` recipe clears its output before reading a release PDF.
- The tests and recipes named in the audit (`test_front_door.py`, `test_references.py`, `test_practice_pack.py`,
  `test_layout.py`, `test_exercises.py`) close the gaps found; the config points the audit named for a probe
  (coverage, pytest, Vale, justfile, mise, CI, profile, ignore files) are fixed where confirmed.
- The rights notices state what their sources grant; the contributor docs and `.agents` guidance describe the
  repository as it is; the small code-quality points (tables refusing `#`, a temporary directory on a failed
  compile, an unknown chapter in `slack`, a running head replaced by substring, one folio helper, a
  non-atomic record write) are answered.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `chinese-prose`: the `Chinese prose` requirement adds machine-made wording below the standard to what an
  agent's reading marks, beside translated or wrong Chinese, coldness toward people, behaviour unlike people,
  and unclear sentences or word choice. The other checks and tests come to hold requirements already stated.

## Impact

`publication/diagnostics/page_diagnostics.py`, `tests/test_diagnostics.py`, `publication/acceptance/record.py`,
`tests/test_acceptance.py`, `.config/checks/vale/**`, `.agents/**`, `publication/justfile`,
`publication/rights/*.md`, tests and configuration named above, `docs/*.md`, `README.md`, `SECURITY.md`,
`AGENTS.md`, `CONTRIBUTING.md`, `publication/README.md`, `CHANGELOG.md`. The book's text is unchanged.
