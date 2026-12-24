# Tasks: state the pinned ETHOS version in the book-delivery Skill

Scope: the `book-delivery` Skill's version statement, its package digest and one Unreleased changelog entry. Landing,
publication and the lane's retirement follow the archive as workflow.

- [ ] 1.1 Change the sentence in `.agents/skills/book-delivery/SKILL.md` to name ETHOS 0.2.0; done when the skills
      gate reports the new digest and no other gap.
- [ ] 1.2 Copy that digest into `.agents/skills/book-delivery/package.toml`; done when the skills gate passes.
- [ ] 1.3 Record the correction under Unreleased in `CHANGELOG.md`; done when the light gates pass.
- [ ] 1.4 Run one independent review whose manifest lists both Skill files and the changelog, and answer its findings
      in `design.md`.
