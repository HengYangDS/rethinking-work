Every command named here is light, except the full proof: it runs as the child of one host ticket.

## 1. Correct and land

- [x] 1.1 Rewrite the `Unreleased` entry the bind Change wrote so it states what that Change landed —
      the lock's `linux-arm64` rows, `pyproject.toml`'s `CC-BY-4.0`, and the entry — and names
      `openspec/changes/citation-file/` as the Change that bound 0.2.0-beta.15. Done when the entry
      names both Changes' own acts and no other Change. Met 2026-12-13 13:16: the entry reads
      「`mise lock` now carries a `linux-arm64` checksum and URL beside each declared tool's linux-x64 and
      macos-arm64 rows… The 0.2.0-beta.15 declaration itself arrived with
      `openspec/changes/citation-file/`… this entry moves no pin」; the lock adds that row for nine
      tools (ast-grep, duckdb, oasdiff, just, node, python, typst, uv, vale), counted from
      `git diff b6b5fc2 82c8795 -- .config/mise/mise.lock`.
- [x] 1.2 Prove the corrected head, archive the Change, prove the archive head and land it. Done when
      each proof reports `proven` and `dev` carries the archive head. Met 2026-12-13: `82c8795` proved
      at 13:19:48 (13 gates, Attestation `cece9ac8…`) and landed; the archive commit and its own proof
      follow, recorded here with the commit it writes.
