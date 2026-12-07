# E.29 requirement-to-evidence checklist

[PLAN](../../PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app) assigns [PBI-129](../../BACKLOG.md#pbi-129-replay-the-foundation-migration-across-partner-repositories). [Setup](sprint_E.29_setup.md) records baseline facts; [design](sprint_E.29_design.md) owns implementation choices. This checklist states mandatory outcomes; schema names, labels, helper layout and finite traffic counts are choices, not extra acceptance requirements.

## R29-1 — Independent partner releases and receiving PR

Source: PBI-129 first paragraph and PLAN E.29. Pending: extend the real E.28 handoff in the two named public E.29 repositories, independently produce releases, transfer a visible actual Home-page update from 2.x through a receiving PR to 1.x main, carry forward source/diff/test-evidence review and candidate freshness, and record receiving PR, deployed tag/archive and E.30 handoff.

## R29-2 — Running page and exact persisted greeting

Source: PBI-129 Test and PLAN E.29 second paragraph. Pending: actual deployed before/after page observations; submit via updated control; refresh Greeting history and compare exact text. Database-only success cannot qualify browser behavior. UI access failures are recorded in setup; alternatives are being evaluated.

## R29-3 — Separate maintenance and mixed versions

Source: PBI-129 text/Test, PLAN E.29 third paragraph and linked E.14 journey. Pending: Hello/World 1.1.0 to 2.0.0 in separate windows, unaffected consumer reads and writes during each, explicit mixed-version operation, installed version observations and independently released input identities.

## R29-4 — Recovery and preservation

Source: PBI-129 Test and PLAN E.29. Pending: interrupt migration, independently verify rollback/recovery and retry; compare preserved configuration and original history; every successful new greeting exactly once. Historical E.14 fixture runs do not qualify a new E.29 installation.

## R29-5 — Illustrated manual, gallery and publication

Source: PLAN E.29 final paragraph and current Product Owner capture/gallery instructions. Pending: one switchable CLI/VS Code HTML tutorial, shared deployed/greeting/migration checkpoints, E.28 backlink, E.30 identities, real legible application captures with captions and evidence index, local thumbnail/previous/next/full-size navigation and verified links, published E.29 page on existing Pages with both modes checked.

## R29-6 — Workflow, handover, audit, commits and closure

Source: current execution instructions, canonical manager and local P8/P9. In progress: explicit activation and source review complete; setup/design are recorded. Pending implementation, mandatory live checks, affected regression checks, actual demonstration, presentation pair/render inspection, reconciled audit, scoped local commits, origin publication and truthful sprint closure.

## R29-7 — Accessible conversation archive

Source: current chat archive instructions. In progress: [archive index](chat/index.md) retains timestamp/thread snapshots with readable conversation and separate tools. Sandboxed native reader failed; outside-sandbox native read succeeded. Refresh before handover/final response. Buffered/later turns and upstream truncated output remain explicit limitations; do not reconstruct them.
