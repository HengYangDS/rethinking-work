## Context

The repository's only product is a book; its exercises, scripts and publication sources exist to teach or build
that book. Editions 0.2.x were released under MIT. ETHOS's paradigm check pins the MIT and Apache-2.0 texts and
accepts any other licence that the package metadata names with a `LicenseRef-` identifier (`license.py`,
`_custom_license`, which reads only a string value).

## Goals / Non-Goals

Goals:

- The repository's licence is CC BY 4.0, declared in a form ETHOS's licence check accepts, and stated to readers.

Non-Goals:

- The Python line, the printed edition notes and the archive note; they move with the next edition rebuild.
- Changing ETHOS's licence check; that belongs to the ETHOS product session.
- Relicensing editions 0.2.x already released.

## Decisions

### One licence for the whole repository: CC BY 4.0

Decided by the owner on 2026-12-04. Reason: a reader of a book recognises CC BY 4.0, and one licence over book, exercises and scripts is easier to read and to comply with than a split. Alternative considered: CC BY 4.0 for prose and figures with MIT for code; rejected because the code is teaching material inseparable from the book, and a split needs a boundary statement in every directory. Scope: all tracked content of this repository from this change on. Editions 0.2.x already released keep their MIT grant, which cannot be withdrawn; `README.md` says so.

### Declare it as `LicenseRef-CC-BY-4.0`, as a string

`pyproject.toml` carries `license = "LicenseRef-CC-BY-4.0"`. The table form `{text = ...}` is not read by the paradigm check. `LICENSE` holds the official legal text, not the SPDX template, which contains optional-text markers. When ETHOS accepts licence identifiers independent of a fixed template and pins the CC BY 4.0 one, the declaration moves to the SPDX identifier `CC-BY-4.0` in a follow-up change and the `LicenseRef-` form is retired.

### The Python line and the printed licence notes wait for the rebuild

`docs/publication-acceptance.md` lands a head that changes `book/`, `publication/notes/` or the Python line its commands name only with a commands review of the head's trees and line and, for `book/`, a reading of every changed passage by a reader who did not write it; `tests/test_acceptance.py` fails a head without them. The next edition's rebuild already produces one such review and its readings across the revised text. Moving the Python line to 3.14, the edition note in `book/front-matter.typ` and `book/back-matter.typ`, and the archive note into that Change keeps this head provable without a review the rebuild would immediately supersede, and keeps the paid command run to one. Between this change and the rebuild no edition is built: the source's printed note still says MIT, while `README.md` and `LICENSE` state the repository's licence, and the rebuilt edition prints CC BY 4.0 before any release.

### ETHOS moves to 0.2.0-beta.13

The repository moves to the current stable ETHOS release in this change, as the global version policy prefers. beta.13 also replaces the module-floor rule that fixed Python at 3.12 with one that takes the version a repository declares (`7e1985278`), which is the rule the later move to 3.14 needs; taking it now avoids a second runtime selection. The lane selects beta.13 through `ethos hook install --runtime <path> --reason <text>` until the pin lands on the accepted branch.

## Risks / Trade-offs

- A reader holding a 0.2.x PDF holds the MIT grant; the README states which editions carry which licence.
- Until ETHOS ships its licence-agnostic check, the licence check passes only through the `LicenseRef-` path; if upstream removes that path, the check reports a gap and the declaration moves as described above.
- Until the rebuild lands, the source's printed edition note says MIT; no edition is built or released from that state, and the rebuild updates it before any build.
