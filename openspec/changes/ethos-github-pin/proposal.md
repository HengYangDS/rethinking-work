## Why

The repository selects ETHOS through a `http:ethos` table copied from the release's packet. ETHOS's own distribution
requirement names one form: `"github:HengYangDS/ethos" = "<version>"` under `[tools]` with
`locked_verify_provenance = true` under `[settings]`, and no other option for that tool; a configuration that still
holds an `http:ethos` table is an `adoption_conflict`
(`openspec/specs/distribution/spec.md`, "A release installs through one exact GitHub pin";
`docs/architecture/adoption-profiles.md`). Under the `github` backend a locked install checks each archive against
the release's GitHub attestation; the `http` backend checks a checksum that says nothing of where the bytes came
from. The owner decided on 2026-12-16 to move the adopter repositories once dmgr proved the route, and dmgr's
identical Change landed on its main with its pipelines passing.

## What Changes

- `.config/mise/config.toml`: the `http:ethos` table and its platform table leave; the bare entry
  `"github:HengYangDS/ethos" = "0.2.0-beta.15"` takes their place under `[tools]`, and
  `locked_verify_provenance = true` joins `[settings]`. The version does not move.
- `.config/mise/mise.lock`: a full `mise lock` writes the new tool's entries for the three declared platforms, each
  with its URL, its checksum and `provenance = "github-attestations"`; the `http:ethos` entry leaves. The three
  checksums are the ones the `http` entry held.
- `docs/how-the-repository-is-built.md`: the sentence that says how an ETHOS release is admitted names the GitHub pin
  and the provenance check its install makes.
- `CHANGELOG.md`: one entry under Changed.
- Not changed: the ETHOS version, product code, tests, the gates the profile declares, the generated pipeline, the
  rest of the locked supply and its 24-hour hold.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. `source-verification` already requires the toolchain to be declared once and an ETHOS release to be admitted
once published; only the form that selects it changes, and no test holds this configuration, so the Change declares
`skip_specs`.

## Impact

Every `mise install --locked`, local and hosted, now resolves ETHOS through the GitHub API and checks the release's
attestation as well as its checksum: a machine without access to `api.github.com` fails at bootstrap. The macOS
install is proved locally; the hosted jobs prove Linux when the branch is pushed. The host's earlier `http-ethos`
installation stays on disk until the session that owns the host supply removes it.
