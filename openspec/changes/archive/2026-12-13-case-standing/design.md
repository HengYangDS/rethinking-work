# Design

## Context

Three sentences break rules the repository already states: examples are scenarios and are not said to have happened;
illustrative numbers are marked as set (page 9 does so: 「下面的数字是为说明道理而设定的」); a universal claim
needs a basis in its paragraph or the next.

## Goals / Non-Goals

### Goals

- The three sentences keep to the repository's rules; nothing new is claimed.
- The edition stays at 200 pages or fewer, and no chapter gains a page.

### Non-Goals

- No other page is edited, no criterion is changed, and no re-measurement follows.

## Decisions

- D1 Page 12: 「开头的选型中，两家的数据每天几点到达、几点定稿，是已经发生的事。」 becomes 「开头的选型里，两家数据每天几点
  到达、几点定稿，就是这样的事实。」 The sentence keeps its tie to the chapter's opening case and its role as the first
  instance of 「事实不由人定」; the next sentence's 「也是如此」 still follows. Shorter, so chapter 3 (full) gains no line.
- D2 Page 8: the paragraph opens with 「设想」 and marks its numbers 「（数字为说明而设）」; 「这一步用了一周」 becomes
  「这一步要用一周」. Later chapters that cite 「那次全量比对」 refer to this scenario and are left as they are.
- D3 Page 2: 「都可以」 becomes 「可以」. The claim of possibility is what the preface needs; the universal is what
  lacked a basis.

## Risks / Trade-offs

- A line added on page 8 could carry chapter 2 onto another page; the build's page ledger is checked against
  `fb3791e`'s before landing.

No re-measurement follows; the repository's tests and the full proof are the check (O302, O303).
