## 1. Change the declaration and its lock

- [ ] 1.1 Replace the `[tools."http:ethos"]` table and its `.platforms` table in `.config/mise/config.toml` with
      `"github:HengYangDS/ethos" = "0.2.0-beta.15"`, and add `locked_verify_provenance = true` to `[settings]`.
      Complete when `git grep 'http:ethos' -- .config/mise/config.toml` finds nothing and the bare pin is the only
      ETHOS entry.
- [ ] 1.2 Run a full `mise lock` in the lane. Complete when the lock holds `github:HengYangDS/ethos` at 0.2.0-beta.15
      for linux-arm64, linux-x64 and macos-arm64 with `provenance = "github-attestations"`, the `http:ethos` entry is
      gone, and the three checksums are the ones this Change's proposal names.

## 2. State the change and verify it

- [ ] 2.1 Add the `CHANGELOG.md` entry under Unreleased / Changed and the sentence in
      `docs/how-the-repository-is-built.md` that names the pin and its provenance check.
- [ ] 2.2 Install the pinned release on this host. Complete when the install reports the release's GitHub attestation
      verified and `mise exec --locked -- ethos --version` prints `0.2.0-beta.15`.
- [ ] 2.3 Run the full proof on the head through host admission. Complete when every gate passes.
