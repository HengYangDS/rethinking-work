# Design

## Context

The content pattern's trial produced a guide layer whose five gates pass and whose first outside reader found
eight groups of defects, all repaired in `8742947`. A second outside reader, against the landed head
`a4e7793418a6d3cc9686b75288faee4dcee2d86c`, read only `README.md` and `AGENTS.md`, followed their links, ran no
command and opened no Change or review record; it answered all five questions and listed the places that still
misled it. Its record is in `build/evidence/content-pattern-trial/README.md`.

The findings divide into three kinds: routes that stop short (a sentence's location, the acceptance conditions'
sections, upgrade steps), one owner per fact broken in small ways (two names for one guide, a rule in the
README that belongs to contributing), and one real contradiction in the rule-reading section: **Applies to**
was said to narrow a page's scope and also to state no rule, while a guide's must was said to bind below the
specifications' requirements.

## Goals / Non-Goals

**Goals:**

- Answer every finding of the second walk inside the guide layer, with one owner per fact.
- Make the rule-reading section consistent: a requirement is the promise, a guide's procedure is how it is
  met, and **Applies to** names whom the procedure binds.
- Keep the guide-only checks passing and the links resolving.

**Non-Goals:**

- The four subject READMEs' openings beyond the two name/link fixes this walk found.
- A third outside walk; the next one is the repository's reader-question check, whenever it is run.
- Any specification, manuscript, figure, exercise, layout, supply or test change.

## Decisions

| The walk's finding                                       | Owner and fix                                                                                                                                                                                                 |
| -------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A sentence is hard to locate when its chapter is unknown | `CONTRIBUTING.md`: the part list names each chapter's file; a chapter's first heading is its title; a sentence is found by searching its chapter file for its words                                           |
| Whether one sentence needs a Change                      | `CONTRIBUTING.md`: every tracked edit runs under a selected Change                                                                                                                                            |
| `ethos status --json` vs `--root .`                      | `CONTRIBUTING.md` reads as `AGENTS.md` does; one spelling                                                                                                                                                     |
| Font casks unnamed                                       | `README.md`: the faces are declared in `publication/layout/style.typ`; the repository records the casks `font-noto-serif-cjk-sc` and `font-charis`; `ci-supply` fetches every face from `publication/supply/` |
| Candidate vs release edition                             | **Release edition** defined in the Terms block as the build from a clean signed-tag checkout; `how-built` says identity is not acceptance                                                                     |
| `mise run` verbs undocumented                            | `README.md`: the four verbs are the same recipes through `mise`, and `ci-supply` supplies a runner                                                                                                            |
| Acceptance route names two sections                      | `publication-acceptance.md`: the route names all four condition sections                                                                                                                                      |
| Nobody declares an edition qualified                     | `publication-acceptance.md`'s Release section: the reviewers and the lane's editor qualify from the artifact's bytes; the owner approves the release                                                          |
| One guide, three names                                   | "Edition acceptance" everywhere; `publication/README.md`'s link text changes                                                                                                                                  |
| A Python-line change needs more                          | `how-built`: it also updates `requires-python` and needs the command review                                                                                                                                   |
| Pipeline files and upgrades                              | `how-built`: generated pipeline files are rewritten with `ethos lane project`; a package or face upgrade changes the declaration and its checksum in one change                                               |
| The npm lock directory                                   | `how-built`: `.config/mise/locks/` holds the npm tool's own per-version lock; it is supply, not a declaration                                                                                                 |
| **Applies to** contradiction                             | `CONTRIBUTING.md`'s rule-reading section: a page's Applies to names whom its duties bind; the opening states no duty of its own                                                                               |
| Requirements beside guide must                           | The same section: the specification states the promise; the guide states the procedure and its must binds; a guide cites the requirement rather than restating it                                             |
| A rule in an entry page                                  | The README's "do not add a generic `scripts/`" moves to `CONTRIBUTING.md`                                                                                                                                     |

## Risks / Trade-offs

- The guide grows by a few sentences; each is a route or a distinction the walk showed was missing.
- The fonts sentence names only the casks the repository records; a host that uses another cask reads the
  supply manifests, which are the owner of the face list.
- No third walk is planned; the repairs are read back against the walk's own findings in the evidence record.
