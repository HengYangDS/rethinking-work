# Design

## Context

The manuscript is written in standard written Chinese. The owner asked that the card-noun
construction be removed where it is a label; the earlier edition carried it in six places, and
one remains in this edition.

## Goals / Non-Goals

- Goal: the callout's title reads as written Chinese and still says what the callout is.
- Non-goal: renaming the tools' own objects. Hermes 看板's 卡片 and the release 关卡 are their
  products' nouns; changing them would obscure what the commands and gates do.

## Decisions

Rename the callout to 「目标模板」 and leave every other use of the character alone.

- 「模板」 is what the callout is: a shape to fill with the reader's own five lines. The section
  introduces it as 「目标可以照五行来写」, so a template's name is the plain reading.
- Hermes 看板上的「卡片」 is the kanban board's own object, written in the tool's documentation and
  in this book's command table; renaming it would obscure what the command creates.
- 「关卡」 in the roles chapter names a checkpoint that stops a release, a standard word with no
  card sense.

Alternatives rejected: 「目标说明」 (a description, not a form to fill); 「目标清单」 (the five lines
are not independent items to tick off).

## Risks / Trade-offs

None beyond a single line. The manuscript compiles as before; the compile and page-level checks
have not been rerun for this word, and the change records that rather than claiming them.

## Migration Plan

None.

## Open Questions

None.
