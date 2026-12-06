## Context

The re-run review `79138ef` declined its reading point 10 (the three passages), and the 0.2.11 re-run's probes
prove the contradiction: P2/P4/P5 (`~/discover/repo/sub` inside the home directory, `~/.claude/CLAUDE.md`
present, answer `NONE`) against C1 (the same structure outside the home directory, all three code words).
`rtk init -g` — which#chapref(<tools>) teaches — writes that user file, so a reader who followed the book
holds it. The three passages still speak as if the repository's `AGENTS.md` is always read.

The rule itself was already corrected by the previous Change (the paragraph now states the chain and the
home-directory condition). What remains are the three places the reviewer named:

1. The placement paragraph's closing sentence (`context.typ:58`): "只属于一个仓库的，写进这个仓库根目录下的那
   一份，在仓库里任何一层启动，两个宿主都读得到" — the guarantee is conditional, and the sentence's own
   paragraph two lines above already states the condition.
2. The practice's session step (`context.typ:144–167`): it starts a terminal session in `~/first-session`
   (inside the home directory) and expects the agent to answer the conventions from the `AGENTS.md` just
   written there.
3. The orchestration step (`orchestrate.typ:112–127`): "帮手如果回答没有收到项目说明，先看它是哪一种类型"
   names only the agent-type cause.

## Goals / Non-Goals

**Goals**

- Each of the three passages carries the condition the probes showed, in the book's own register, without
  widening the correction beyond the reviewer's three points.
- A reader who follows the practice with `~/.claude/CLAUDE.md` present can still reach a working agent.
- The edition stays within 200 pages and its layout rules.

**Non-Goals**

- No change to the rule paragraph itself (already corrected), to `tools.typ`'s `rtk init -g` description, or to
  the `instructions` line explanation (both already corrected by the previous Change).
- No new probe or re-run; the correction cites the existing record.

## Decisions

- **The placement sentence keeps its guarantee, with the condition folded in.** The sentence's work is to tell
  the reader where a repository-only rule lives; the condition it needs is the one its own paragraph already
  states two lines above. One clause, no restatement of the mechanism: the guarantee holds unless a terminal
  session from inside the home directory meets a user-level `~/.claude/CLAUDE.md`. The desktop app is not
  named here; the paragraph above already carries that difference.
- **The practice's session step gains a parenthetical, not a reroute.** The step's purpose is to see the
  conventions arrive from the file just written. A reader with the user file has one recovery inside the same
  step: open the session in the desktop app, which the rule paragraph says reads both. The parenthetical names
  that one recovery; it does not move the practice, which the appendix already anchors under
  `~/first-session`.
- **The orchestration sentence names the second cause in place.** The existing sentence already answers "先看
  它是哪一种类型，办法见下"; the correction adds the second thing to check — the session was started inside
  the home directory while `~/.claude/CLAUDE.md` is present — so the diagnostic stays one sentence of the
  same shape.

## Risks / Trade-offs

The corrections are additive (a clause, a parenthetical, a second cause). The longest addition is in
`orchestrate.typ:118`; it names one new phrase and one new pair of conditions. No text is removed. The page
count is not expected to change; if the new text in `context.typ` causes a line wrap it may add one line to a
paragraph, which is absorbed by the existing ceiling reserve.

## Open Questions

None. The reviewer named the three passages; the probes fix their content; the register is set by the
surrounding corrected text.
