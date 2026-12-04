## Context

See [proposal.md](proposal.md). The release follows the steps of `docs/publication-acceptance.md` ("Release"), as 0.2.10
did.

## Goals / Non-Goals

**Goals:**

- Release 0.2.11 from the proved head with the archive form of 0.2.10.

**Non-Goals:**

- Changes to the text: the book is as `dev` holds it at this release's base.
- GitHub repository settings (topics, immutable releases, Dependabot): outside the owner's agreement, confirmed apart.

## Decisions

- The release PDF is read before the tag at this head, built with the release inputs the tag will give it (edition
  `release`, the tag's date); the tag event's build is compared with it by hash after the tag.
- The tasks end before archiving; the steps after it are recorded by Git, the tag and the forges.

## Risks / Trade-offs

- [A public release is not withdrawn] → The archive is built from the proved and tagged head and read back by hash on
  both forges before delivery.
- [The tag falls after midnight] → The edition date would then differ from the changelog's; the tag is made the same
  day, or the date is moved before it.
