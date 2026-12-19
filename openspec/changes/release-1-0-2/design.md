## Context

See [proposal.md](proposal.md). The release follows the six steps of `docs/publication-acceptance.md` ("Release"); the
previous release Change is `openspec/changes/archive/2026-12-16-release-1-0-1/`; the release before 1.0.1's is
`openspec/changes/archive/2026-12-14-release-1-0-0/`.

## Goals / Non-Goals

**Goals:**

- Publish the 1.0.2 edition from the proved head, with the edition archive on the one peer, GitHub, as 1.0.1's
  release carried it.

**Non-Goals:**

- Any text change beyond the errors the sample finds and the passages they belong to.
- Re-opening the criteria route or measuring the book again (O302, O303, O305, O306).

## Decisions

- **Version 1.0.2.** The owner said 「开始发布 1.0.2」 on 2026-12-19; the number is the next patch release of the
  repository's version line.
- **The Changelog section moves `Unreleased`.** On this head `Unreleased` carries the 16 entries the Changes since
  1.0.1 wrote, under `Changed`. The `[1.0.2]` section states them unchanged, dated the day the tag is made.
- **The release PDF is read before the tag**, built at this head with the release inputs the tag will give it (edition
  `release`, the tag's date); after the tag, the tag event's build is compared with it by hash.
- **Who judges.** The owner reads the result and is the gate (O305, O306); the commands review and the reading of the
  changed passages are the records the head already holds, and the release reading is the owner's.
- **One peer.** GitHub alone (O312): the release page carries one archive, `rethinking-work-1.0.2.tgz`, and its
  `SHA256SUMS`; the previous release's note gains the supersede line.

## The sample of this head

`tools/sample.py draw` on the release PDF of `941713e` (211 pages, A4, SHA-256 `7796292a…`): **51 pages, 30 to 80,
100,878 layout characters**, the first page drawn from the commit hash; `draw-apart` found no run of 51 body pages
clear of the earlier two samples, so the draw took the first run from body page 30. Five readers read ten to eleven
pages each from the PDF's images and the sources of the same commit; the session judged every item, and recorded the
counted ones in `errors.tsv`. Result: **five errors, 10 points, 0.99 per 10,000 (pass, the bar allows 10.09; one
more error of 2 would fail)**; `build/evidence/release-1-0-2/sample/`. Every counted error is repaired with its
kind in `197053e`, the sample stays pinned at `941713e`, and the rebuilt PDF of `197053e` (211 pages, SHA-256
`9fe19fc1…`, no page-diagnostics finding) was read at each of the five places and confirmed. Before the draw, seven
readers read the book pages this edition had not read before (6-45, 100-111, 168-190; 75 pages) and found one
counted error (p180, 1-11, 2 points), repaired in `941713e`. The readers are one model family and the session
judges them: the sample is a model's self-test, and the release notes say so.

## The five sample errors and where they land

| Error                         | Page | Source                       | Kind    | Repair in `197053e`                                                       |
| ----------------------------- | ---- | ---------------------------- | ------- | ------------------------------------------------------------------------- |
| `property-six-map-chapters`   | 42   | `book/manuscript.typ:25`     | 1-11, 2 | chart span changed to `chaprun(<context>, <walkthrough>)`, 第十一、十七章 |
| `fenqingchu-collocation`      | 44   | `book/parts/agent.typ:21`    | 1-11, 2 | 「分清出」 changed to 「分清错」                                          |
| `reset-hard-leaves-new-files` | 52   | `book/parts/first.typ:86`    | 1-10, 2 | the sentence adds 「新增的文件另行删除」                                  |
| `codex-second-line-number`    | 55   | `book/parts/first.typ:187`   | 1-11, 2 | the text numbers the printed block's lines three to six                   |
| `instructions-jq-not-ch10`    | 64   | `book/parts/context.typ:172` | 1-11, 2 | names the `jq` below for `instructions` and chapter 10's for tool calls   |

## The reviews of this head

The reading of the changed passages and the commands review were done by one fresh reader who had not written them,
at `698b428`. The reading found nothing in the six changed passages. The commands review raised one point in the
paragraph of the first-session chapter beside the three check commands: the sentence named only untracked files while
`git status --short --untracked-files=all` also lists modified tracked files. It is settled in `42affe3` by rewording
that sentence to 「第一条列出尚未提交的改动，`--untracked-files=all` 让它把尚未纳入版本控制的文件逐个列出，不按目录合并；」;
the command block is unchanged. The reader's first wording for it left page 52 a line stretched past the open bound
of the page report, so the sentence was written again to keep the report clean. The rebuilt PDF of `42affe3` (211
pages, SHA-256 `a19f0edd…`, no page-diagnostics finding) prints the sentence and the three commands whole on page 52;
the reader read the new sentence at `42affe3` with no finding and restated the commands verdict there (1 point,
settled 1, declined 0). The record holds both reviews at `42affe3`. The rebuilt PDF of `197053e` (`9fe19fc1…`) had
been read at the five sample places before this wording changed.

## Risks / Trade-offs

- A correction release can be read as a promise that nothing else changed. The Changelog names every repository-visible
  change since 1.0.1 and cites each Change at its archive path.
- The tag is cut on `main` after `dev` is published; a failure between the two publications leaves one peer behind
  until the release step resumes, which the tag's job does not repair.
