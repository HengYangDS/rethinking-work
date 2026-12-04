# Tasks

Scope: relicense to CC BY 4.0 and move the tool pins to current stable releases. New scope enters as a task
here before it is worked; the Python line, the printed edition notes and the archive note belong to the next
edition rebuild.

## 1. Licence

- [x] 1.1 `LICENSE` holds the CC BY 4.0 legal text and is marked `linguist-vendored`; `pyproject.toml` declares
      `LicenseRef-CC-BY-4.0` as a string; done when `ethos status` reports no licence gap and the LICENSE sha256
      is `9ba9550a...`.
- [x] 1.2 `README.md` and the two rights notices name CC BY 4.0, the README names the holder, and its download
      journey names the CC BY 4.0 text among the package's contents; done when no tracked file outside
      `openspec/changes/archive` and `CHANGELOG.md` describes this repository's licence as MIT except the
      recorded 0.2.x grant and third-party licences.

## 2. Tools

- [x] 2.1 Node, prettier, uv and ETHOS are pinned at their current stable releases in `config.toml` and
      `mise.lock`; done when `mise install` succeeds.
- [x] 2.2 The lane selects ETHOS 0.2.0-beta.13 until the accepted pin carries it; done when `ethos --version`
      reports 0.2.0-beta.13.

## 3. Verification

- [ ] 3.1 The changelog records the change; done when the light checks pass.
- [ ] 3.2 `ethos status` passes on the committed head with no required gaps.
- [ ] 3.3 `tests/test_acceptance.py` passes: the recorded reviews cover the committed head.

The full proof runs once, on the archive head, as the landing procedure orders.
