## Context

ETHOS's provider catalog (`contracts/gate-providers.toml` in 0.2.0-beta.12) maps each provider ID to its callable and
each legacy module path to its ID. A gate that declares a legacy name runs the mapped ID's provider and adds a note.

## Goals / Non-Goals

**Goals:** this repository's two declarations by ID, so its proofs carry no note of its own.

**Non-Goals:** the eight notes from ETHOS's packaged registry (reported to the ETHOS product session on 2026-11-30);
any change to what the gates check.

## Decisions

1. **Declare the IDs ETHOS names.** `provider.python-behavior` and `provider.code-static` resolve to
   `ethos.adapters.gates.python_quality:behavior_report` and `ethos.adapters.gates.code_quality:static_report`
   (`provider_target`, read 2026-11-30), the module paths declared before.
2. **Accepted by the archive head's full proof.** It passes with no `gate_provider_legacy_name` note naming
   `source-behavior` or `source-static-analysis`; the proof belongs to the archive head, as for the archived Changes.

## Risks / Trade-offs

- An ETHOS older than the catalog would not resolve the IDs; the repository pins 0.2.0-beta.12, which has it.
