## Context

See [proposal.md](proposal.md). The release follows the steps of `docs/publication-acceptance.md` ("Release"), as 0.2.9
did.

## Goals / Non-Goals

**Goals:**

- Release 0.2.10 from the proved head with the archive form of 0.2.9.

**Non-Goals:**

- Changes to the text: the book is as the sixth sample read it, with the places it counted and their kind corrected.
- GitHub repository settings (topics, immutable releases, Dependabot): outside the owner's agreement, confirmed apart.

## Decisions

- The edition qualifies by the sixth sample of the whole body, at 0.52 errors per 10,000 characters as its judges
  decided; its five places and their kind were corrected and re-read before the release. The five samples and the
  read-through before it failed (2.49, 2.08, the read-through's 19 places, 1.04, 1.99, 2.03); each was corrected with
  its kinds, and each correction re-read until a re-read counted none.
- The release PDF is read before the tag at this head, built with the release inputs the tag will give it (edition
  `release`, the tag's date); the tag event's build is compared with it by text after the tag.
- The book's and exercises' trees are those of `0cc7229`, whose commands review and reading the record keeps; the
  reviews read before them are removed with the release reading, as the acceptance document's release step 2 says.
- The tasks end before archiving; the steps after it are recorded by Git, the tag and the forges.

## Risks / Trade-offs

- [A public release is not withdrawn] → The archive is built from the proved and tagged head and read back by hash on
  both forges before delivery.
- [The tag falls after midnight] → The edition date would then differ from the changelog's; the tag is made the same
  day, or the date is moved before it.
- [Judges' verdicts on unchanged text varied between samples] → Recorded in the samples' results as an observation;
  the rule counts each run's verdicts, as the owner kept it, and the edition qualifies under that rule.
