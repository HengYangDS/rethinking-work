# Tasks

## 1. Corrections the notes name

- [x] 1.1 Agent chapter: say what the `Configured` mark on the host row requires — the host must have been enabled, and enabling needs a saved provider token; done when the passage in `book/parts/agent.typ` says so and a reader who did not write it has read it.
- [x] 1.2 Agent chapter, the figures of 18 GB on disk and 29 GB in memory: qualify them by quantization, or keep them and record here why; done when one of the two is in place.

## 2. Steps that need a host session or a model call

These steps spend model budget; they start only with the owner's word.

- [x] 2.1 First chapter, ten steps — a host session, the trust prompt, `/exit`, the `jq` over a session record, a Codex session, resume, `claude -p`, `codex exec`; done when each printed command has run and every difference from the book's printed result is recorded with its evidence.
- [x] 2.2 Context chapter, five steps — three sessions, `/context`, `/compact`, the `jq` over a real record; done as in 2.1.
- [x] 2.3 Agent chapter, six steps — AIGW against a configured provider and model, and a host session; done as in 2.1.
- [x] 2.4 The remaining units, two steps; done as in 2.1.
- [x] 2.5 Fix every defect the run shows, each with its evidence; done when the changed passages have been read again by a reader who did not write them. The release's acceptance record belongs to the release procedure, not to this Change.

## 3. Anchoring the book to the latest stable releases

The owner asked for this on 2026-12-14: 「aigw 的行为，锚定最新版吧」, then 「其他书中的工具行为，都锚定最新稳定版」. It replaces the earlier decision that a version difference is recorded and left.

- [x] 3.1 Check every version the tool map names against the host's latest stable release, and repair each stale cell; done when each cell names the release checked on 2026-12-14, and the versions the prose header names are those of the releases the passages were read against.
- [x] 3.2 Re-read every passage that quotes a tool's output, and repair each excerpt the release no longer produces; done when the `aigw status` excerpt, the `aigw use --dry-run` excerpt and the `hermes cron runs` block each reproduce what the release printed on that run, and their reading prose says what the excerpt shows.
- [x] 3.3 Keep the added text inside the page ceiling: the added passages carried two chapters onto an extra page each (202 pages against the declared 200); done when the build is back at the ceiling with no chapter's first page moved, and every cut is taken inside a passage this Change touches.
