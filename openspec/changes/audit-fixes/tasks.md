## 1. Fix the confirmed points

- [x] 1.1 Restore the model ruler's cases and remove the dead constants. Complete when the restored cases pass and fail
      with the ruler's safe mode removed.
- [x] 1.2 End ledger rows before part title pages and the colophon, and refuse a shifted baseline. Complete when the
      diagnostics tests pass and the two new expectations fail on the previous module.
- [x] 1.3 Build `render` and the release reading's PDF with the edition's inputs, and stop `release-assets` on a PDF
      other than the one read, before it builds the archive. Complete when a mismatched hash stops the check with both
      hashes, a matching one passes, and the acceptance guide names both steps.
- [x] 1.4 Remove the unread output, the nonexistent task, the single-use parameters and the stale placeholder; move the
      comments of `plain-text` and `code-face` to their code; check line length. Complete when ruff passes on every tracked Python file with E5 selected.

## 2. Verify

- [x] 2.1 Have the whole change reviewed by a reader that has not seen it, and answer each finding in the change or in
      this design. Complete when every finding has its answer.
- [ ] 2.2 Run the full proof on the head through host admission. Complete when every gate passes.
