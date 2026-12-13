# Proposal

## Why

The retest of group 1 on the book built from dev head `eb42824` (both families, six readers each; exchange of grounds
on 2026-12-13, `criteria-90-20261211/verdicts/r3/`) left 构4 split: Claude judged 达到 and maintained it after the
exchange; GPT judged 未达 and maintained it, counting three repeated expansions.

- GPT: page 98 and page 151 both expand the probe that the practice chapter sets at page 35 (the two-step query, and
  the rows lost when the order is reversed); page 146 expands again the zero-fill run page 44 reports (its two
  groups, with their counts).
- Claude: those three places reuse the earlier examples under new points and do not expand the original point.

The owner chose to repair (O300, 2026-12-13 20:41:57). The third Change for this group
(`argument-skeleton-repair-2`, archived) treated pages 2, 22, 53, 73 and 99; it did not touch these three places.
This Change treats pages 98 and 146: each point is expanded once, and the later place cites it. Page 151 keeps its
one-line consequence, because the record specimen is unusable without it; the criterion counts up to two repeated
expansions as 达到, and one remains.

## What Changes

- Page 98 (verify): the probe paragraph cites the practice chapter's time-point checklist for what a probe is and
  how the two query errors show, and keeps the point this section makes — a probe is cheap, and these two errors
  show on its own row.
- Page 146 (review): the zero-fill run is named as the earlier chapter's, without its counts or the report's
  wording; the sentence keeps both branches and the scope of 「没有一次」, which this section's conclusion rests on.
- Page 151 is not edited: the record specimen's 「排除的做法」 keeps its consequence. The chapter says the item
  exists so that 「让人不必再试一遍」, and without the consequence a reader cannot see why the practice is wrong.
  It is one repeated expansion, within the criterion's limit of two.

Every new sentence restates what the book already says; nothing new is claimed.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. This is an editorial revision of the manuscript; it changes no requirement of `book-argument`,
`manuscript-structure` or `chinese-prose`.

## Impact

Two files under `book/parts/`: `verify.typ`, `review.typ`; and the commands review and the reading recorded in
`publication/acceptance/reviews.toml`. The edition keeps at most 200 pages and no chapter gains a page. The retest
covers 构4 and the items these pages carry (意1, 意2, 意6, 构1, 构2, 构5, 读5, 读6, 文1, 准3); it is dispatched by
the measuring session after this Change lands on dev.
