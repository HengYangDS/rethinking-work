## 1. Pin and shared rule

- [x] 1.1 Move
      (2026-12-26: `mise lock` wrote the ETHOS entry 0.3.0-beta.1 for the three declared platforms; `mise lock --check --json` reports 36 targets with no problem.) `"github:HengYangDS/ethos"` in `.config/mise/config.toml` from 0.2.0 to
      0.3.0-beta.1 and regenerate `.config/mise/mise.lock` with native `mise lock`; done when the
      lock holds 0.3.0-beta.1 for the three declared platforms with checksums equal to the
      release's `SHA256SUMS` and `mise lock --check --json` reports no problem.
- [x] 1.2 Move
      (2026-12-26: the lock names node 26.15.1, python 3.14.11 (specifier `3.14`), uv 0.14.0, just 1.60.0, prettier 3.10.3, ast-grep 0.51.4, oasdiff 1.46.0, vale 3.33.1 and ruff 0.17.8; `mise install --locked` reports all 14 tools installed.) the third-party tools and the locked python to their latest stable releases
      admitted by the 24-hour age; done when `mise lock --check --json` passes and
      `mise install --locked` installs the locked set.
- [x] 1.3 Apply
      (2026-12-26: `ethos lane repair-paradigm --apply` reported `pass repaired` with 1 edit; `openspec/config.yaml`'s design rules carry the derived-measures rule.) `ethos lane repair-paradigm --apply` so `openspec/config.yaml` carries the new
      shared design rule on derived measures and protected outcomes; done when the paradigm
      report has no required gap and `openspec/config.yaml` carries the rule in its design rules.
- [x] 1.4 Rebind
      (2026-12-26: `ethos hook install --root <lane> --runtime <0.3.0-beta.1 runtime> --reason …` reported `installed`; `ethos prove --readiness --execute` reports `pass observed` with no required gap.) the repository runtime to 0.3.0-beta.1 with `ethos hook install` and record the
      rollback digest; done when `ethos status --json` reports 0.3.0-beta.1 with no required gap.
- [x] 1.5 Record
      (2026-12-26: the `[Unreleased]` `Changed` block in `CHANGELOG.md` carries the ETHOS 0.3.0-beta.1 and tool/pinning moves; `ethos lane format --check --json` passes.) the move under `Unreleased` in `CHANGELOG.md`; done when
      `ethos lane format --check --json` passes.

## 2. Verification

- [x] 2.1 Check
      (2026-12-26 on commit `9dcf3da`: `mise run check` passed under host-admission ticket `01798292682212221000-33642`, admitted 22:19:29, released 22:20:33, exit 0, 322 passed; `ethos prove --readiness --execute` reports `pass observed` with no required gap.) the repository on 0.3.0-beta.1; done when `mise run check` passes and
      `ethos prove --readiness --execute` passes.
