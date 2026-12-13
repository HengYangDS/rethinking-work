## 1. The Change validates

- [x] 1.1 The OpenSpec validation passes with `skip_specs` declared and no capability named; evidence:
      `ethos status --json` reports `pass` with no required gap.

## 2. The four openings

- [x] 2.1 `book/README.md` opens with **When to use**, a route and its purpose, and holds a **Terms** block for
      part and module; no body fact moves; evidence: `book/README.md`.
- [x] 2.2 `exercises/README.md` opens with **When to use**, **Applies to** (the maintainer's reference), a route
      and its purpose, and holds a **Terms** block for case and ruler; evidence: `exercises/README.md`.
- [x] 2.3 `diagrams/README.md` opens with **When to use**, a route and its purpose; evidence:
      `diagrams/README.md`.
- [x] 2.4 `publication/README.md` opens with **When to use**, a route and its purpose, and holds a **Terms**
      block for supply; evidence: `publication/README.md`.

## 3. The checks

- [x] 3.1 On the lane head, `just --justfile publication/justfile format-check` passes, `ethos status --json`
      passes with no required gap, and every changed link resolves; evidence: both commands pass on `6d7e8b85`.
