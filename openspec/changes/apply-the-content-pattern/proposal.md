## Why

A second documentation repository must try the content pattern before ETHOS states it: the DDWG committee's
request 10 waits for it, and the owner's plan (item E1, 2026-12-01 retrospective) names this repository for the
trial. The trial answers two questions the pattern's first repository could not: whether it carries over to a book
repository's contributor guidance, and what does not carry over.

This repository's guidance is divided across `AGENTS.md`, `README.md`, `CONTRIBUTING.md` and `docs/`, and several
pages restate each other: the release steps appear in both guides, the build commands in two pages, the retention
rules in two, and the Agent entry states duties whose owners are elsewhere. A reader can follow a link into a
second copy without learning which one binds.

## What Changes

- Declare the guide layers once in `CONTRIBUTING.md`, the shared guide: the requirements (`openspec/specs/`, one
  per capability), the guides (`CONTRIBUTING.md` and `docs/`), the entries (`README.md`, `AGENTS.md`) and the
  subjects (the four directory READMEs). A page links upward and adds only what its owner does not state;
  `docs/README.md` indexes the guides and links the declaration.
- Give `CONTRIBUTING.md` and the two guides one opening grammar: **When to use**, **Applies to** only where
  narrower than the contributing guide, a route paragraph, and a purpose paragraph that states no rule.
- Add "How to read a rule" to `CONTRIBUTING.md`: the requirements are the rules, a guide's steps are procedure,
  and an opening, a **Terms** block, a labelled example, a list of links and a pointer state no rule. The section
  cites the pattern's source text in the Data Department Work Guidelines and states its rules in this
  repository's own words.
- Hold the terms used across pages once, in a **Terms** block in `CONTRIBUTING.md`; each guide links a term
  instead of defining it again.
- Remove the restatements: the release steps stay in edition acceptance, the build commands in the README with the
  contributing guide owning which check an edit needs, the retention rules in the README; `AGENTS.md` keeps its
  ETHOS entry paragraph and routes to the owners instead of repeating them.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The change edits contributor guidance only, and `skip_specs` is declared: no behaviour a test holds changes.

## Impact

`AGENTS.md`, `README.md`, `CONTRIBUTING.md`, `docs/README.md`, `docs/how-the-repository-is-built.md`,
`docs/publication-acceptance.md` and `CHANGELOG.md`. No manuscript, figure, exercise, layout, supply or test input
changes; `tests/test_front_door.py` reads the README's first section, and the facts it holds there are unchanged.
The four subject READMEs take the same openings in a later Change, not this one.
