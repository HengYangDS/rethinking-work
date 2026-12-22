## Context

See [proposal.md](proposal.md). The repository selects ETHOS through the bare GitHub pin
`"github:HengYangDS/ethos"` with `locked_verify_provenance = true` (`ethos-github-pin`, 2026-12-16), so a locked
install verifies each archive's GitHub attestation as well as its checksum. The family's runtime selection reads
`.git/ethos/runtime/CURRENT`, which names the 0.2.0-beta.15 runtime `fda39382…`.

Change `r65-screen-surface` put every script's result and refusal through one presentation module and recorded in
its design that the `[screen] modules` declaration belongs to this rebind: the pinned 0.2.0-beta.15 profile model
refuses `[screen]` as `extra_forbidden:screen`, and an invalid profile blocks every prewrite. ETHOS
0.2.0-beta.18 reads `[screen] modules` (ETHOS `docs/governance/product-design-contract.md`, Screen Surface), and
the source-checkout scan of this repository's `dev` at `64f769c` reports no gap without the declaration.

## Goals / Non-Goals

**Goals:**

- Run every gate and lifecycle command of the repository on ETHOS 0.2.0-beta.18.
- Declare the two presentation modules under `[screen] modules` and restore the sentence in
  `publication/README.md` that names the declaration.
- Keep the 0.2.0-beta.15 runtime as the rollback until the landing is accepted.

**Non-Goals:**

- Changing the book, its tests, gates or declared commands.
- Adopting ETHOS's CLI Surface contract, which is not part of 0.2.0-beta.18.
- Moving the hosted jobs' own Mise version or any other locked tool.

## Decisions

- Change the pin version only and run `mise lock`, as `ethos-github-pin` did for the bare form; the three platform
  rows keep their URLs from the release and gain `0.2.0-beta.18`'s checksums and attestations.
- Declare exactly the two modules that write the screen streams:
  `publication/presentation.py` and `exercises/templates/eval/presentation.py`. Both are already named in the
  Change's design; `tests/test_standard_library.py` holds their imports.
- Bind the family's runtime selection to the installed 0.2.0-beta.18 runtime with the locked console's
  `hook install`, keeping 0.2.0-beta.15 as `ROLLBACK`, and read `CURRENT`, `ROLLBACK` and `ethos status` back.
- Re-run the screen scan under 0.2.0-beta.18 to confirm no gap and no declaration naming nothing.

## Risks / Trade-offs

- [A gate that passed under 0.2.0-beta.15 fails under 0.2.0-beta.18] → The light gates run after the bind and the
  full proof before landing; a failure is repaired at its owner, or the 0.2.0-beta.15 pin is restored in a new
  Change.
- [A declaration path does not match the scanner's notion of a module] → The scanner reports an entry gap when a
  declared module names no tracked file; the scan after the change reads it.
- [A rollback after the bind] → Restore the 0.2.0-beta.15 pin and lock in a new Change, bind that retained runtime
  with `hook install --runtime <0.2.0-beta.15 runtime> --reason <text>`, and prove before it lands.

## Review

An independent ocr review of the range `64f769c..26a6d41` selected three items
(`openspec/changes/rebind-ethos-beta-18/.openspec.yaml`, `.config/mise/config.toml` and
`.ethos/profile.toml`) and reported 0 findings
(`build/evidence/rebind-ethos-beta-18/ocr-review.json`). The lockfile and the Markdown documents were not among the
selected items.
