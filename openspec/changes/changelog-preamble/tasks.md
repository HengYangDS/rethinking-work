Every command here is light. No task changes a book source, edition, test, gate or CI file.

## 1. The preamble

- [x] 1.1 In `CHANGELOG.md`, replace the versioned convention sentence with the sentence ETHOS
      declares, keeping the repository's other preamble sentences (design decisions 1 and 2). Done
      when the ETHOS 0.2.0-beta.14 checker `ethos.repository.release.changelog.preamble_errors`
      reads this file without an error.
- [x] 1.2 Confirm no released entry changed: the diff shows changes above the first entry heading
      only (design decision 3).

## 2. Check

- [x] 2.1 Run the repository's check `mise run check` on the lane's head, under a host ticket when
      it keeps more than two cores busy, and record the result here. Done when it passes.
      (2026-12-08: `mise run check` passed — the publication check, prose check and 80 tests,
      exit 0.)
