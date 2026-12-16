# Proposal

## Why

The owner retired the repository's second publication peer after the 1.0.1 release, on 2026-12-16: his words named
the GitLab side for deletion and the GitHub side as the one to keep. Until now the same accepted source was published
to two peers — a private GitLab project in the owner's guest, which held the organization-collaboration role, and the
public GitHub project — and both ran the full proof and built the edition's artifacts.

A declared peer whose project is being withdrawn collects nothing and will receive no further release. Left in place
it would keep a second CI surface, a second set of runner prerequisites and a second release page to read and certify,
and the repository's own documents would keep telling a maintainer that a release reaches two forges.

## What Changes

- The publication topology declares one peer: `github`, in the public-distribution role, with its remote and its CI
  surface. The GitLab peer's declaration goes.
- The GitLab CI surface goes with it: the generated pipeline file, its projection declaration, the verification and
  runner parameters that only it read, and the repository's GitLab publication jobs.
- The documents, the contributor terms and the book-delivery Skill state what the repository now does — one peer, its
  CI, its release pages and its addresses. History entries in the Changelog keep their words.
- The `source-verification` and `edition-delivery` specifications restate their obligations for the peer that remains.
  The scenario about a private peer without a runner goes with its subject.
- The checkout stops naming the GitLab remote.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `source-verification`: the proof runs on the publication peer the topology declares, and the projection check holds
  the surfaces that are declared.
- `edition-delivery`: a version reaches, and is released on, the publication peer the topology declares.

## Impact

`.ethos/release.toml`; `.config/ci/` (`verification.toml`, `runners.toml`, `pipeline.cue`); the projection declaration
in `.config/checks/ci-projection/policy.toml`; the generated `.gitlab-ci.yml` and `.github/workflows/verify.yml`;
`README.md`, `CONTRIBUTING.md`, `docs/how-the-repository-is-built.md`, `docs/publication-acceptance.md`,
`publication/README.md`; two specification requirements; `.ethos/profile.toml` and `publication/justfile` comments;
`CHANGELOG.md`; `tests/test_acceptance.py`'s note. The book-delivery Skill keeps its words: its sentence on each peer's
run of a head stays true of the one peer.

No book source changes, so no edition, page count or review record changes. Out of scope: the GitLab project itself.
Whether it is archived or deleted, and when, is the owner's decision and this Change takes none; it also grants no
authority to remove a remote without the owner's word.
