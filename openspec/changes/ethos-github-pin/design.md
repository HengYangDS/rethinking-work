## Context

`.config/mise/config.toml` declares ETHOS as `[tools."http:ethos"]` with one URL, one checksum and one `bin_path` per
platform, and `.config/mise/mise.lock` repeats them. ETHOS's distribution requirement names the bare GitHub pin
instead, with `locked_verify_provenance = true`, and treats the `http:ethos` table as an adoption conflict, so the
next paradigm repair would delete it anyway. dmgr made this change first (`046943c73`, Change `ethos-github-pin`);
its lock entries rename the backend and add `url_api` and `provenance`, and their checksums equal the `http` entry's
three to the digit, as this repository's own table does.

## Goals / Non-Goals

The goal is one configuration that ETHOS accepts, whose install verifies the release's origin as well as its bytes.
Not in scope: moving the version, a token or credential for any machine, the host's existing installations, and the
other repairs `ethos lane repair-paradigm --pin` would plan beside the pin.

## Decisions

- Take the form ETHOS states and leave the version at 0.2.0-beta.15. The version is a separate question, and the
  checksums are equal, so this Change cannot change which bytes a machine runs.
- Do not run `ethos lane repair-paradigm --pin`: it brings a larger patch, front-matter state changes among it, and
  dmgr found the three edits were enough.
- Keep the 24-hour release-age hold and ETHOS's own admission once published, as `source-verification` states them.

## Risks / Trade-offs

A hosted job without access to `api.github.com` fails at bootstrap, and whether verification needs a token is not
proved here: dmgr's jobs passed on its own peer. The local macOS install proves its platform; the hosted run proves
Linux on this branch's push. The `http` and `github` backends install under different names, so the machine keeps a
second copy of the same release until the host supply is cleaned.

## Migration

`mise install` after the lock, or `mise exec` on first use, downloads each platform's archive and verifies its
attestation. Rolling back is the previous two entries and a `mise lock`; the release that was installed is unchanged.

## Authority

The owner chose the move on 2026-12-16; this Change grants no publication, release or host-supply authority.
