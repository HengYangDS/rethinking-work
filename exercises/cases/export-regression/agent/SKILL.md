---
name: check-export
description: Use when asked to check, verify or review a change to export.py in this directory.
---

# Check a change to the export function

1. Show the change: `git diff HEAD -- export.py` for uncommitted work (staged and unstaged), `git show <commit> -- export.py` for a commit.
2. Run the contract test: `EXPORT_MODULE=export python3 -B -m unittest -v test_export.py`. It tests the working tree: for a commit, run `git diff --quiet <commit> -- export.py` first and, if it reports a difference, say in the Test part that the tested file is not the commit's.
3. Read the changed lines against the conventions in `AGENTS.md`.
4. Report four parts, in this order:
   - Changed: file and line, old and new.
   - Test: the command, then how many tests ran, passed, failed and were skipped.
   - Conventions: each convention in `AGENTS.md` the change meets or breaks; if there is no `AGENTS.md`, say so.
   - Not checked: what this check does not cover, such as other callers of `export_rows` and inputs the test has no case for.
