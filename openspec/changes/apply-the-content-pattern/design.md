# Design

## Context

The pattern is the DDWG committee's. Its reusable parts are the three layers, "link upward, add only what
differs", one opening grammar, a section that says how to read a rule, and definitions held in the core and in
local terms blocks rather than a separate glossary. Its applied text in DDWG is
`docs/charter.md#how-to-read-a-rule` and `#from-principle-to-action` of
`https://github.com/HengYangDS/data-department-work-guidelines`, and the committee states it at
`build/evidence/expert-committee-20261201-repo/content.md` in that repository.

This Change applies the pattern here in this repository's own words and cites that text by link; it copies no
sentence from it. The pattern's owner after the trial is ETHOS (request 10), and this repository then inherits it
from ETHOS instead of citing DDWG.

The current guide layer divides as `AGENTS.md`, `README.md`, `CONTRIBUTING.md` and `docs/`, and several pages
restate each other; the proposal lists them. The OpenSpec requirements are the repository's normative text already,
so the pattern's "core" has an owner here: `openspec/specs/`.

## Goals / Non-Goals

**Goals:**

- Declare the guide layers once, with one owner each, and the rule that a page links upward and adds only what its
  owner does not state.
- Give the three guide pages that carry rules one opening grammar.
- State how to read a rule here, in this repository's words, citing the pattern by link.
- Hold the cross-page terms once, and state the release steps, the build commands and the retention rules once each.
- Have a reader from outside the department answer five questions from the entry alone, recorded as evidence.

**Non-Goals:**

- The four subject READMEs' openings; they take the grammar in their own later Change.
- Any grammar checker; if one is ever wanted it joins ETHOS's shared gates, not this repository's code.
- Inheritance from ETHOS; the Change records the citation the inheritance will replace.
- Any manuscript, figure, exercise, layout, supply or test change.

## Decisions

### The layers

Declared once, in `CONTRIBUTING.md`, the shared guide; `docs/README.md` indexes them and states no rule.

| Layer        | Owner                                                                                                                                   | What it states                                                                                                   |
| ------------ | --------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| Requirements | `openspec/specs/<capability>/spec.md`                                                                                                   | what must hold, as SHALL or MUST requirements with a scenario that can falsify them; the proof runs their checks |
| Guides       | `CONTRIBUTING.md` (the shared guide), `docs/README.md` (index), `docs/how-the-repository-is-built.md`, `docs/publication-acceptance.md` | how the work is done; each owns one procedure, cites a requirement and never restates it                         |
| Entries      | `README.md` (readers and contributors), `AGENTS.md` (agents)                                                                            | where each kind of source lives and where to go; states no rule                                                  |
| Subjects     | `book/README.md`, `publication/README.md`, `exercises/README.md`, `diagrams/README.md`                                                  | each directory's own facts                                                                                       |

Rule of the system: a page links upward and adds only what its owner does not state. Two pages never define the
same term and never list the same steps.

### The opening grammar

The three guide pages that carry rules open in one order:

- **When to use:** triggers that no other guide claims.
- **Applies to:** only where narrower than the contributing guide's "any contributor".
- A route paragraph: where the work starts, where it stops, where its result is verified.
- One purpose paragraph, which states no rule.

`README.md` and `AGENTS.md` are entries, so they keep their own openings — the book's identity and the agent
entry respectively — and route. `docs/README.md` is a pointer page and states no rule.

### How to read a rule

A section of `CONTRIBUTING.md`, stated in this repository's words:

- The rules are the requirements in `openspec/specs/`: SHALL or MUST with a scenario that can falsify them, and
  the proof runs their checks. A guide cites a requirement and does not restate it.
- A guide's steps are procedure. In a guide's body **must** and **must not** allow no departure; **should** and
  **should not** set the default, from which a stated reason allows departure; **may** leaves a choice. A rule
  stated as fact in a guide's body binds as procedure unless it continues a should or a may.
- The same words bind every contributor the page names; a rule that binds only a role names that role.
- What is not a rule: an opening (When to use, Applies to, route, purpose), a **Terms** block, an example
  labelled as such with all of its paragraphs, a list of links, and a section that only points elsewhere.

### Terms

`CONTRIBUTING.md` holds one **Terms** block for the terms used across pages, giving meaning only: candidate,
delivered edition, qualification, edition archive, release. The build guide's four states keep their explanation —
each state with the evidence that establishes it — and link the terms; the acceptance guide links them where it
uses them. The subjects keep their local terms in their own terms blocks when their later Change touches them.

### Each fact has one owner

| Text that stops being stated twice                    | Owner that keeps it                                                                |
| ----------------------------------------------------- | ---------------------------------------------------------------------------------- |
| The release steps in the build guide                  | `docs/publication-acceptance.md#release`; the build guide says the shape and links |
| The build commands in contributing                    | `README.md#build-a-candidate`; contributing keeps which check an edit needs        |
| The retention rules in contributing                   | `README.md#source-and-output-boundaries`                                           |
| The ownership map in `AGENTS.md`                      | `README.md#read-and-edit` and the four subject READMEs                             |
| The supply and limits rules in `AGENTS.md`            | `publication/README.md` and the build guide's limits section                       |
| The four states' duty wording in the acceptance guide | the build guide's states section; acceptance links it                              |

### Alternatives considered

- State nothing here and wait for ETHOS to own the pattern. Rejected: the trial is what request 10 waits for, and
  ETHOS cannot state a pattern no second repository has tried.
- Copy the rule-reading text from DDWG. Rejected: the trial's acceptance is that this repository passes its checks
  without DDWG's text, and a copy drifts from its source.
- Apply it to the four subject READMEs in the same Change. Deferred: one bounded trial first, then the subjects in
  their own Change, so a defect in the pattern's fit is found before it is spread.

### The outside reader's walk

Five questions, answered from the entry alone by a reader from outside the department (an ETHOS session, not the
department's own): each answer names the section it came from and the reader records where the route first
misled them. The walk is recorded in `build/evidence/content-pattern-trial/` and its result is the evidence of
this Change's last task.

- Change one sentence's wording in the book: which file owns it, and which check does the edit need?
- Build a candidate PDF: which commands, and what does a build not establish?
- What must a candidate pass before it is a delivered edition, and who accepts it?
- Where do the repository's tools and versions come from, and how is one changed?
- A sentence here says must: does it bind me, and which parts of a guide are not rules?

## Risks / Trade-offs

- A guide becoming a pointer with no substance. The rule "add only what the owner does not state" moves no duty:
  each removed sentence is mapped above to the page that keeps it.
- The pattern's fit for a book repository. `README.md` serves readers in Chinese and cannot take an English rule
  opening; the design applies the grammar to the guide layer only, and that limit is stated in `docs/README.md`.
- Link rot to the cited pattern. The citation names the anchor `charter.md#how-to-read-a-rule`; DDWG's own pattern
  asks a moved anchor to be listed in the mover's Changelog, and this repository's Changelog entry records the
  citation so a later move is traceable.
- Attribution. The pattern is the committee's and DDWG's; this Change records the citation and claims nothing
  about ETHOS's adoption.
