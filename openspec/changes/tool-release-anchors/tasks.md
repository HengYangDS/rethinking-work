# Tasks

## 1. One text for each of the four passages

- [x] 1.1 Chapter 9's 上手: keep the AIGW 0.18 excerpt with the paragraph that reads its marks, and `dev`'s later sentences on rollback, `check --depth client` and the two Ollama figures; done when `book/parts/agent.typ` holds one text and every sentence under the excerpt names something `aigw status` of AIGW 0.18.2 prints or a command the passage gives. Evidence: `build/evidence/lane-merge-20261215/printed-commands-37afa28.txt`; the sentences that did not match it were repaired in 0f915b6.
- [x] 1.2 The tool map's cells and header, the Codex network sentence with its probe paragraph, and the `hermes cron runs` block survive the merge; done when each cell names the release the host reports, the header dates the check, and the block's ids and times are the run kept in `build/evidence/release-1-0-1/probes/`. Evidence: `build/evidence/lane-merge-20261215/tool-versions-37afa28.txt` and `printed-commands-37afa28.txt`; the oasdiff cell and the run block are decided in `reader-points-and-dispositions.md`.
- [x] 1.3 Read the changed pages again as one text, by a reader who did not write them; done when every sentence the reading finds against its evidence is repaired, or recorded in the reading's notes with the reason it stands. Evidence: `build/evidence/lane-merge-20261215/reader-report-0f915b6.md` and `reader-points-and-dispositions.md`; repairs in 0f915b6.

## 2. Ceiling, records and proof

- [x] 2.1 The build stays at no more than 200 pages with no chapter's first page moved; done when the build reports no layout warning, the page count is 200 or fewer, and the page diagnostics show the chapter openings the 1.0.0 release PDF has. Evidence: `build/evidence/lane-merge-20261215/chapter-openings-81ed5ac.txt`, `build-81ed5ac.log` (200 pages, no warning).
- [x] 2.2 The merged book tree's records are in `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` accepts a commands record and a reading record keyed to that tree. Evidence: `book/` 58ccb73b at d1e49cf, read 2026-12-15T18:23:33+08:00; `tests/test_acceptance.py` 8 passed.
- [x] 2.3 The full proof passes on the merged head; done when the proof reports pass. Done 2026-12-15 18:45: the full proof of a721cb24 passes all 13 gates (attestation 92e1e795), admitted 18:44:19 and finished 18:45:26; evidence `build/evidence/lane-merge-20261215/proof-a721cb242c1a.{log,out}`.
