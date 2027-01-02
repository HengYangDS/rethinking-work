## Context

Typst compiles with the fonts named to it plus, unless told otherwise, the system's fonts. The book's
supply names every face the layout declares, and the code faces are Typst's embedded fonts, so a system
font only ever shadows a font the build already has. On a host with DejaVu (the CI Linux guest) that
changed the bytes; on macOS hosts it did not.

## Goals / Non-Goals

**Goals:**

- The `pdf` and `render` tasks build without system fonts on every host.
- A default `pdf 2` on the CI Linux and macOS guests gives the release PDF's bytes.

**Non-Goals:**

- No change to the `ci-supply` or `pdf-tool` tasks.
- Not the tests' fixture compiles in `tests/`, which manage their own invocation.

## Decisions

- Use Typst's native `--ignore-system-fonts` flag in the recipe rather than an environment default, so
  the task's behaviour does not depend on the caller's environment.
- Apply it to `render` too, so previews are built the way the PDF is.

## Risks / Trade-offs

- [A future face installed only as a system font] → a face that the build relies on must be declared in
  the supply; the layout test already holds the PDF to `declared-faces`.

## Review

An independent review by a fresh agent of `git diff f36a8c0f 6306eb45` found six findings and confirmed
the rest: `publication/README.md` still said a host face could take the place of Typst's embedded font;
the comment above `TYPST_FONT_PATHS` still said a host without the cache folder reads system fonts; the
build guide's bullet had lost the `pdf 2` / `pdf 2 2026-12-30` distinction's scope and its antecedent;
`README.md` stated the 2027-01-01 Linux run without the conditions it had; "default build" in the
CHANGELOG and guide named only the unset setting while the command was the dated release build; and the
`pdf` comment was imprecise about which faces the supply names. The commit that records this review
answers all six: `publication/README.md` states the flag and keeps the caveat for a direct `typst
compile`, the `TYPST_FONT_PATHS` comment matches, the guide names the release build per guest, `README.md`
states when Linux matched, the "default build" wording names `pdf 2 2026-12-30`, and the `pdf` comment
says the supply and the locked Typst provide every face.
