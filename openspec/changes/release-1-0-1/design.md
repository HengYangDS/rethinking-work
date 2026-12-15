## Context

See [proposal.md](proposal.md). The release follows the six steps of `docs/publication-acceptance.md` ("Release"); the
previous release Change is `openspec/changes/archive/2026-12-14-release-1-0-0/`.

## Goals / Non-Goals

**Goals:**

- Publish the 1.0.1 edition from the proved head, with the edition archive as 1.0.0's release carried it.

**Non-Goals:**

- Any text change beyond the errors the sample finds and the passages they belong to: the book is the tree the
  readings of 2026-12-15 cover, with those repairs applied.
- Re-opening the criteria route or measuring the book again (O302, O303).

## Decisions

- **Version 1.0.1.** The correction Changes placed their work here (O310, O311); the number states the owner's word,
  as 1.0.0's did.
- **The Changelog section is written, not moved.** `Unreleased` is empty on this head: each correction Change entered
  its own record with the Change instead. The `[1.0.1]` section therefore states what reached readers since 1.0.0 in
  `Fixed` and `Changed` groups.
- **The release PDF is read before the tag**, built at this head with the release inputs the tag will give it (edition
  `release`, the tag's date); after the tag, the tag event's build is compared with it by hash.
- **Who judges.** The owner reads the result and is the gate (O305, O306); the commands review is mechanical, and
  the record states what it read — this head's is text-only, `pdf = "none"`.

## The sample of this head

`tools/sample.py draw` on the release PDF of `f5d8f8e` (200 pages, A4): **51 pages, 45 to 95, 100,878 layout
characters**, the first page drawn from the commit hash; the 1.0.0 sample read pages 107-157, so this run does not
reuse them and reads pages this body has not carried before. Five readers read ten pages each from the PDF's images and
the sources of the same commit; the session judged every item, and recorded the counted ones in `errors.tsv`. Result:
**four errors, 4.2 points, 0.42 per 10,000 (pass, the bar allows 10.09)**; `build/evidence/release-1-0-1/sample/`.
Every counted error is repaired with the passages its kind belongs to, and the rebuilt PDF is checked at those places.
The readers are one model family and the session judges them: the sample is a model's self-test, and the release notes
say so.

## The fifteen corrections and where they land

The owner narrowed the book's part of this release to fifteen evidenced items on 2026-12-15: the four errors this
head's sample counted, the seven defects the exercise run of 2026-12-14 found, and its premises 8-11. One artifact has
one owner, so these fifteen are carried here; the repairs Change keeps the repository repairs and the typography it
collapsed, and its design records the move.

The seven and the premises were checked against this head's text, not against the report's line numbers: that reader's
copy of the book predated `a00026e` ("make seven exercise steps reproduce their printed results", the 1.0.0
corrections), which had already repaired the same steps. The four sampled errors are repaired in `e085c19`.

| #   | What the report found                                                                 | Where this head stands                                                                                                                                                                                       |
| --- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 1   | `context` p.62: the condition was written as having run `rtk init -g`                 | the section 「每次都读的说明文件」 and its 上手 state the condition as the user-level `~/.claude/CLAUDE.md` existing, and give the two workarounds; no `rtk` condition remains                               |
| 2   | `context` p.63: no command reads the summary's body                                   | the 上手 prints the message whose `isCompactSummary` is set and its `message.content`, added in `a00026e`                                                                                                    |
| 3   | `tools` p.72: the printed `SAFE` holds for one wording only                           | the 上手 says the same skill is judged unsafe, `HIGH`, once the step is written as a `curl` command; the scan table records both runs                                                                        |
| 4   | `tools` 表 19: the hook standard asks for a disabled try, the 上手 never disabled one | the third try removes the `hooks` entry and checks that `hook.log` gains no line                                                                                                                             |
| 5   | `boundaries` p.82: `git diff` in a directory that is not a repository                 | the passage says so and prints the file with `cat work/export.py`                                                                                                                                            |
| 6   | `boundaries` p.79: a rerun fails on the table that already exists                     | the block begins with `rm -f research.db`, and the text says a rerun prints the same output                                                                                                                  |
| 7   | `agent` p.48: `aigw model list` models may not serve Claude                           | the text asks for one labelled `Anthropic Messages` and says `aigw use` fails when the provider has no endpoint for it                                                                                       |
| 8   | `agent` p.47: where the provider and its token come from                              | stated as a premise: `aigw setup` must have run, and `Configured` appears only after `aigw client enable`; the reader's 0.18.2 output differs in shape from 0.8, which the back matter's version table notes |
| 9   | `boundaries` p.79: 「主目录：可写」 on a home under `/tmp`                            | stated: the `workspace-write` paragraph notes that a home under `/tmp` shows 可写 because `/tmp` is writable there, and that the run measured a home under `/Users`                                          |
| 10  | `agent` p.48: 18 GB and 29 GB are the mlx figures                                     | stated: the passage gives the `-q4_K_M` figures, 17 GB and about 15 GB, and says `SIZE` need not equal the memory a process holds                                                                            |
| 11  | `agent` p.47: the team file's syntax was the reader's own                             | not a defect: the book requires a configured AIGW, so this is a consequence of premise 8                                                                                                                     |

## Risks / Trade-offs

- A correction release can be read as a promise that nothing else changed. The Changelog names every reader-visible
  change since 1.0.0; the points the two readings declined did not change the text, and the record keeps their count,
  not the passages they were about.
- The tag is cut on `main` after `dev` is published; a failure between the two publications leaves one peer behind
  until the release step resumes, which the tag's job does not repair.
