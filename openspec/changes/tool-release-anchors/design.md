# Design

## Context

`dev`'s 7bf612f and 8932bea rewrote chapter 9's 上手 after the lane's commits, so the two sides are newer in different sentences: the lane carries the AIGW 0.18 excerpt and the paragraph that reads it, while `dev` carries the later rollback, check and Ollama sentences. Neither side can be taken whole. The evidence each passage rests on is on disk: the AIGW output was read from the installed 0.18.2, and the `hermes cron` run is kept in `build/evidence/release-1-0-1/probes/`.

## Goals / Non-Goals

**Goals:**

- One text per passage, each excerpt reproducible on the host at the release the book names.
- Where two versions of a sentence exist, keep the newer one, so that no sentence contradicts the output printed above it.
- The build stays at no more than 200 pages with no chapter's first page moved.

**Non-Goals:**

- Checking again every tool the map names: the cells carry what was read on 2026-12-14.
- Any release act. The version number, the tag and the release pages belong to the release lane.

## Decisions

- **The excerpt follows the release; the prose follows the excerpt.** A quoted output is replaced when the installed release prints something else, and the sentences under it then describe what the new output shows. That is why the `Clients` paragraph now reads `Qualified` and `!`, and why `dev`'s 「上面两行宿主出自另一台机器」 goes with the old two-line sample it was written for.
- **Where `dev` says the same thing more precisely, `dev` wins.** The rollback and `--last-change` explanation, the `--depth client --json` distinction and the two-size Ollama note were written after the lane's last read and are more exact; the lane's older versions of those sentences are dropped rather than merged into them.
- **The version anchor carries its date where a reader can see it.** The map's header names the host versions and the day they were checked, so a claim that has aged can be told from one that was wrong.
- **No spec delta.** These passages quote tools; the obligations the book's capabilities state do not change.
- **Cuts stay inside the touched passages.** The page ceiling is held by folding the added text into the passages this Change changes. The ceiling is the owner's, and a build over it is a failure, not a trade-off.

## Risks / Trade-offs

- The anchoring ages with the tools. A release can change an excerpt's wording without changing its meaning, and the version cells and the quoted outputs then age at different rates; the header's date and the case records' per-run versions are what let a reader tell which claim rests on which release.
- The merge joins two lanes' edits to one passage. A sentence kept from either side can contradict the output if it is read alone, so the changed pages are read again as one text before the records are written.
- A reading that finds a passage against its evidence costs a repair and another build. Recording the finding instead would leave a sentence the book cannot support.
