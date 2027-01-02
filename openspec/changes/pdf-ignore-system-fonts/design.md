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

Pending.
