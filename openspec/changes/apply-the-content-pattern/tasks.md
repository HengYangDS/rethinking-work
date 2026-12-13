## 1. The Change validates

- [x] 1.1 The OpenSpec validation passes on the lane head with `skip_specs` declared and no capability named;
      evidence: `ethos status --json` reports `pass` with no required gap on `c4fe1db0`.

## 2. The layers and the openings

- [x] 2.1 `CONTRIBUTING.md` declares the four layers with their owners and the rule that a page links upward and
      adds only what its owner does not state; `docs/README.md` links the declaration and stays a pointer page
      that states no rule; evidence: `CONTRIBUTING.md#the-guide-layers`, `docs/README.md`.
- [x] 2.2 `CONTRIBUTING.md`, `docs/how-the-repository-is-built.md` and `docs/publication-acceptance.md` open in
      the one grammar: **When to use**, **Applies to** only where narrower, a route paragraph, one purpose
      paragraph; evidence: the three openings read in one pass.

## 3. One rule-reading section, one terms block

- [x] 3.1 `CONTRIBUTING.md` states how to read a rule here — the requirements are the rules, a guide's steps are
      procedure, and openings, terms, labelled examples, link lists and pointers state no rule — and cites DDWG's
      text by link, copying no sentence; evidence: `CONTRIBUTING.md#how-to-read-a-rule` read against `design.md`'s
      four bullets.
- [x] 3.2 `CONTRIBUTING.md` holds the **Terms** block for candidate, delivered edition, qualification, edition
      archive and release; each guide links a term instead of defining it again; evidence: `CONTRIBUTING.md#terms`;
      no second definition remains under `docs/` or in `README.md`.

## 4. Each fact has one owner

- [x] 4.1 The release steps are stated only in `docs/publication-acceptance.md#release`; the build guide's Release
      section says the shape in prose and links them; evidence: one numbered release list survives.
- [x] 4.2 The build commands are listed only in `README.md#build-a-candidate`; `CONTRIBUTING.md` states which
      check an edit needs and links the commands; evidence: the command list appears once.
- [x] 4.3 The retention rules are stated only in `README.md#source-and-output-boundaries`; `CONTRIBUTING.md` links
      them; evidence: no retention rule remains in the contributing guide's body.
- [x] 4.4 `AGENTS.md` keeps its ETHOS entry paragraph and routes to the owners — README for source ownership,
      CONTRIBUTING for editing and how to read a rule, `docs/` for the guides, the specifications for the
      requirements — and states no ownership map, retention, supply or limits rule of its own; evidence:
      `AGENTS.md`'s third paragraph.

## 5. The checks and the outside reader

- [x] 5.1 On the lane head, `just --justfile publication/justfile format-check` passes, the guide-only checks
      `CONTRIBUTING.md` names pass, and every changed link resolves; evidence: the format check and the status
      check pass on `8742947`, and `rg` finds no reference to a removed section.
- [x] 5.2 A reader from outside the department answers the five questions in `design.md` from the entry alone;
      each answer names the section it came from, and the walk with its false starts is recorded in
      `build/evidence/content-pattern-trial/`; evidence: the walk by a fresh reader dispatched by ETHOS 仓库纳管
      at `c8f9dc22`, recorded there, and every route finding it made repaired in `8742947`.
