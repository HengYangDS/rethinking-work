# Tasks

## 1. Corrections the notes name

- [ ] 1.1 Agent chapter: add one sentence that a saved provider token is a prerequisite for the host row `aigw status` shows; done when the sentence is in `book/parts/agent.typ` and the changed passage has been read by a reader who did not write it.
- [ ] 1.2 Agent chapter, the figures of 18 GB on disk and 29 GB in memory: qualify them by quantization, or keep them and record here why; done when one of the two is in place.

## 2. Steps that need a host session or a model call

These steps spend model budget; they start only with the owner's word.

- [ ] 2.1 First chapter, ten steps — a host session, the trust prompt, `/exit`, the `jq` over a session record, a Codex session, resume, `claude -p`, `codex exec`; done when each printed command has run and every difference from the book's printed result is recorded with its evidence.
- [ ] 2.2 Context chapter, five steps — three sessions, `/context`, `/compact`, the `jq` over a real record; done as in 2.1.
- [ ] 2.3 Agent chapter, six steps — AIGW against a configured provider and model, and a host session; done as in 2.1.
- [ ] 2.4 The remaining units, two steps; done as in 2.1.
- [ ] 2.5 Fix every defect the run shows, each with its evidence; done when the changed passages have been read again and the acceptance record covers the head.
