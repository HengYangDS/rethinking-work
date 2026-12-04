## Context

The repository's only product is a book; its exercises, scripts and publication sources exist to teach or build that book. Editions 0.2.x were released under MIT. ETHOS's paradigm check pins the MIT and Apache-2.0 texts and accepts any other licence that the package metadata names with a `LicenseRef-` identifier (`license.py`, `_custom_license`, which reads only a string value).

## Goals / Non-Goals

Goals:

- The repository's licence is CC BY 4.0, and its package metadata declares it in a form that ETHOS's licence check accepts.
- Python 3.14 and the current stable tools are pinned consistently in `pyproject.toml`, the mise configuration and `uv.lock`.

Non-Goals:

- Changing ETHOS's licence check; that belongs to the ETHOS product session.
- Changing the book's text beyond naming the licence, or rebuilding the edition; the rebuild follows in the release batch.
- Relicensing editions 0.2.x already released.

## Decisions

### One licence for the whole repository: CC BY 4.0

Decided by the owner on 2026-12-04. Reason: a reader of a book recognises CC BY 4.0, and one licence over book, exercises and scripts is easier to read and to comply with than a split. Alternative considered: CC BY 4.0 for prose and figures with MIT for code; rejected because the code is teaching material inseparable from the book, and a split needs a boundary statement in every directory. Scope: all tracked content of this repository from this change on. Editions 0.2.x already released keep their MIT grant, which cannot be withdrawn; `README.md` says so.

### Declare it as `LicenseRef-CC-BY-4.0`, as a string

`pyproject.toml` carries `license = "LicenseRef-CC-BY-4.0"`. The table form `{text = ...}` is not read by the paradigm check. `LICENSE` holds the official legal text, not the SPDX template, which contains optional-text markers. When ETHOS pins a CC BY 4.0 template, the declaration moves to the SPDX identifier `CC-BY-4.0` in a follow-up change and the `LicenseRef-` form is retired.

### Python 3.14 and current stable tools

`requires-python` becomes `>=3.14` and the mise pins follow the latest stable releases, as the global version policy requires. ETHOS moves from 0.2.0-beta.12 to 0.2.0-beta.13 in the same step: beta.12's paradigm fixes the Python module floor at 3.12 and compares it for equality, so `>=3.14` is refused as `module-floor`; beta.13 (commit `7e1985278`, release `v0.2.0-beta.13`) takes the version the repository declares, and any single `>=` clause conforms. The lane selects beta.13 through `ethos hook install --runtime <path> --reason <text>`, the documented Work Lane selection, until the pin lands on the accepted branch. `reviews.toml` declares the Python line under which the head was reviewed, and `tests/test_acceptance.py` checks it against the mise configuration, so it moves with the pin. The commands review record that the acceptance specification asks for when the Python line changes belongs to the book rebuild that follows this change.

## Risks / Trade-offs

- A reader holding a 0.2.x PDF holds the MIT grant; the README states which editions carry which licence.
- Until ETHOS pins the CC BY 4.0 text, the licence check passes only through the `LicenseRef-` path; if upstream removes that path, the check reports a gap and the declaration moves as described above.
