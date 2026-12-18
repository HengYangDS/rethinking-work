# Word choice and composition

The shared definition of 信、达、雅 in `book/parts/writing.typ`, section 「信、达、雅」, governs this file: read it
there and cite it, not this file. When this file and fidelity or clarity disagree, fidelity and clarity prevail. What
follows is that practice for word choice and sentence making (遣词造句) and for composition (谋篇布局).

## Words and sentences (遣词造句)

- **The exact word.** Choose the word whose dictionary sense is the thing meant, and the concrete verb over the general
  one: 查明、核对、交回、补写 rather than 做、进行、处理, where the act is known.
- **No near repetition.** A word that is not a term appears once in adjacent clauses; vary by recasting the sentence,
  never by a synonym for a term in `terms.md`.
- **Rhythm.** Mix short and long sentences. Split a sentence that carries more than two qualifications; join short
  sentences that repeat one subject.
- **Modifiers.** At most two 的 before a noun; a longer modifier becomes a clause after it.
- **Parallels.** Items set side by side share one grammatical shape and one weight; a list is as long as its content,
  not padded to three or cut to fit.
- **Connectives.** Name a relation (因为、所以、但、而、于是) only where the reader needs it; a paragraph whose sentences
  each open with 所以 or 因此 has lost its order.
- **The end of the sentence.** Put the new information last; the known comes first and links to what came before.
- **Set phrases.** A four-character phrase or idiom in its dictionary sense, where it says the thing more exactly; not
  two in a row, never as ornament.
- **Classical quotations.** Rare, and only where a classical line says the point more exactly than the book's own
  words could, at the place the argument turns on it; the editor prefers the Daoist texts. Each is exact against a
  named edition, which the Change's record keeps, and glossed in plain Chinese. The text does not announce its
  source (no 「某书说」): the line stands on its meaning, not on its name. A line that only restates the prose, or
  lends it authority, is left out.
- **Positive form.** State what is done and why; a negation carries only a limit that matters.

## Composition (谋篇布局)

- **The chapter.** It opens with a scene that poses its question (the lead line asks it), states its principle once
  with the reason, gives the limits and the practice, and ends on its point, not on a trailing caveat or a summary of
  what was just said.
- **Order.** Sections and paragraphs follow the order a reader needs: what, why, how, where it stops, then hands-on. A
  term is defined before its first use.
- **The paragraph.** One point, carried by its first sentence; the rest supports it. No paragraph restates the one
  before.
- **Transitions.** A paragraph joins the previous one by its content; 下面、接下来、此外 do not stand in for a link.
- **Proportion.** A passage's length matches its weight in the argument; a minor rule is not given a long paragraph.
- **Headings.** Within a chapter, parallel in form and short; each says what its section establishes. Before renaming
  one, search the whole repository for its title in quotation marks (「“…”一节」, 「本章“…”」, 「“…”和“…”两节」, and the
  bare 「“…”」), in `book/`, the exercises and their templates, and change those references in the same edit; a chapter
  title quoted in the same way is found by the same search.
- **Prose or table.** A table when items are compared on the same dimensions; prose when reasoning joins them.
- **A pointer to a table row.** A chapter that points to a row of a table writes the pointer through
  `#tabref(<tag>, row: [...])` (for two rows, `#tabref(<tag>, row: [A])与#tabref(<tag>, row: [B])`), which
  prints the table's number and 一行 after the row name and checks the name at compile time; a pointer to a paragraph of an appendix
  carries no row name. Where the sentence already speaks of another table (下表), end that sentence first. The
  `book-prose` gate holds the bare `#chapref(...)“……”一行` form that omits the table; the forms it cannot see,
  `下表` followed by a pointer without a sentence break among them, stay with the editor and the reader
  (`openspec/specs/chinese-prose/spec.md`, "A pointer the gate cannot see").
- **A chapter's closing.** The last paragraph starts directly with its points, as they stand, and says nothing the
  chapter did not say; it opens with no frame that announces what changes or how many points follow
  (`2026-12-06-cold-read-revisions`). Where a closing contrasts what changes with what stays, that clause names the
  tool kind its points rest on (记忆系统、评测的工具), or the few things they rest on (模型和宿主), or 「工具」 for a
  chapter that spans several kinds; the book states the points, not the shape of the list.
- **A form that repeats.** A sentence shape that recurs chapter after chapter reads as made by a machine: a fixed
  closing frame, the same question at the end of every introduction, 「X 不等于 Y」 or 「不是 X，而是 Y」 as the standard
  turn, 「一是……二是……」 wherever items are listed, a colon and semicolons strung through one long sentence. Each may
  appear where the argument turns on it; none becomes the book's default, and one shape is not used twice for the same
  job.
- **Shortened output.** A block that prints only part of what the command printed says so before the block: in the
  sentence that leads to it, in a bracket in the command's lead-in, 「（输出有删节……）」, or in a sentence of its own
  between the command and the block. The note never comes after the block. Where every cut is marked with 「…」,
  「有删节」 suffices (「路径有删节」 where only paths are cut); where whole lines are dropped without a mark, the note
  says in a few words what was kept or dropped, which lines to read, or which command each line came from, as the run
  record shows. A quoted transcript states the cut once for the chapter and marks each block 「（节选）」 and each cut
  「……」.
- **Scope of a move.** Within a chapter, paragraphs and sections may move. A move across chapters or parts is proposed
  to the owner, not made.
- **Length.** The edition stays within its page ceiling; a file is kept the same length or shorter, and a sentence added
  for structure pays for itself with a weaker one cut in the same chapter.
