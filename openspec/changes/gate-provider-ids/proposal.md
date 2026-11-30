## Why

The release proof of `e3bc255` printed ten `gate_provider_legacy_name` notes. Two come from this repository's
profile: `source-behavior` declares its verification provider and `source-static-analysis` its provider by module
path. ETHOS 0.2.0-beta.12 resolves both through the `[legacy]` table of its provider catalog and names the IDs to
declare instead; the catalog says a legacy name resolves for one support window. The other eight come from ETHOS's
own packaged gate registry and are not this repository's to change.

## What Changes

- `.ethos/profile.toml` declares `provider.python-behavior` for `source-behavior` and `provider.code-static` for
  `source-static-analysis`. Each ID resolves to the callable the module path named, so the gates run the same code.
- `CHANGELOG.md` records it under Unreleased.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. `.openspec.yaml` sets `skip_specs: true`.

## Impact

`.ethos/profile.toml`, `CHANGELOG.md`. The proof's gates and verdicts are unchanged; its notes drop from ten to eight.
