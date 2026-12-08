# E.30 requirement and evidence checklist

All items below remain unverified unless an execution record is linked. Existing preparation work is not completion evidence. Sources: [assigned PBI](../../BACKLOG.md#pbi-130-demonstrate-the-partner-repository-branch-and-release-workflow), [sprint plan](../../PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases), [SRS](../../docs/srs.md), and the Product Owner execution instructions in the chat archive.

- [ ] R1 — PBI-130: linked source/receiving PRs in both directions; selected commit order, fixtures and excluded unrelated change.
- [ ] R2 — PLAN E.30: tagged main baseline v1.0.0; develop and release seeded at identical revision; feature PRs originate from develop.
- [ ] R3 — PLAN E.30: blocked feature merge, correction and revalidation on the same PR; develop maintainer reviews feature evidence and integrated tests.
- [ ] R4 — PLAN E.30: separately checked develop-to-release and release-to-main PRs; validate release edits; v1.0.1 patch and v1.1.0 minor tags identify validated main commits.
- [ ] R5 — PLAN E.30, NFR-5: approved SQLcl release/build, native release/package/deploy, tag-to-artifact-to-running-app identity and preservation/migration results.
- [ ] R6 — PBI-130, PLAN E.30: released history returns to develop; next development ancestry verified.
- [ ] R7 — PLAN E.30: regress real E.28 receiving PR path and E.29 application/migration journey using verified baselines.
- [ ] R8 — FR-14: beginner VS Code steps from isolated profile through cleanup; every operation has matching readable screenshot, locally and published.
- [ ] R9 — FR-15/16/17: shared CLI/VS Code manual, concept introduction, reading sequence, Pages publication revision, live modes/index/backlinks/images verified.
- [ ] R10 — PO instructions: captured major interactions, indexed local screenshot gallery, ordered navigation and working relative links, representative captures in demo/deck.
- [ ] R11 — PO instructions: timestamped thread archives, readable Markdown/HTML and separated tool activity, source and coverage limitations; refresh before final response.
- [ ] R12 — RUP P8/P9 and PO instructions: implementation/tests/docs/demo/presentation audited, required checks pass, commits, closure and final push.

## Implementation choices

Reuse verified E.29 source history rather than recreate native database source. This is a proposed approach pending baseline inspection. Do not equate synthetic rehearsals, static checks or historical claims with current real acceptance.
