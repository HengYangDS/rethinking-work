## Context

See [proposal.md](proposal.md). Keep a Changelog 2.0.0 (published 2026-06-07; read at
<https://keepachangelog.com/en/2.0.0/> on 2026-12-02) changes the guidance and the site, not the format: its own
entry for 2.0.0 says that the six types, the date format, and the `Unreleased` and `[YANKED]` markers are unchanged and
that an existing changelog stays valid. It asks that the link to Keep a Changelog be pinned to the version followed.

## Goals / Non-Goals

**Goals:**

- The preamble names and links the version the changelog follows: 2.0.0.

**Non-Goals:**

- Rewriting released entries. They already use only Added, Changed and Fixed, `YYYY-MM-DD` dates and a
  `**Breaking:**` marker inside a type, which 2.0.0 keeps.
- Adding compare links at the bottom of the file. 2.0.0 recommends them, as 1.1.0 did; the version headings here
  have carried no links since 0.1.0, and adding them is a change to the file's form, not to the version it follows.
  It can be a Change of its own.

## Decisions

1. Pin the link to `https://keepachangelog.com/en/2.0.0/`, as the page asks, and keep the version in the link text
   (「Keep a Changelog 2.0.0」), as the preamble did for 1.1.0, so that a reader sees the version without following the
   link.
2. Record the change under `Changed`: it changes what the file says it follows, not its entries.

## Risks / Trade-offs

- The site's version picker listed 1.1, 1.0 and 0.3 only and its translations were out of date on 2026-12-02; the
  English 2.0.0 page is the one the link names.
