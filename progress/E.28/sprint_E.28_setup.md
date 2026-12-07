# E.28 setup

## Contract

E.28 is the only active sprint in the current working tree: E.27 and E.27.1 are Done. The Product Owner explicitly authorizes activation and end-to-end YOLO execution, repositories, commits and final push. The earlier [activation review](sprint_E.28_activation.md) describes a superseded state. Preserve unrelated uncommitted changes. Follow the [local policy](../../RUP_patch.md), [preferences](../../USER_PREFERENCES.md), canonical manager and role procedures through quality and handover. Exact token accounting is unavailable; no estimated usage is presented as measured.

## Analysis

[PBI-131](../../BACKLOG.md#pbi-131-validate-partner-sql-transfers-through-receiving-pull-requests) requires receiving PRs targeting main, explicit source commits/order/diffs, real receiving checks and merge traceability. The [checklist](sprint_E.28_requirements_evidence.md) separates acceptance from choices. Continue E.27's SQL-only simulation with the same whitespace fix and three dependent changes, excluding diagnostics. E.29 owns APEX deployment. No SQLcl PROJECT processing is needed for these plain SQL fixtures.

Use the existing empty private APEX_CICD_E.28 repository for the 1.x receiver and an authorized companion APEX_CICD_E.28_Foundation_2x for 2.x. Restore pre-transfer baselines from verified E.27 history, preserving original source SHAs on partner main. Do not replay onto already-transferred historical tips. Add native receiving PR checks before opening the transfer PRs. GitHub Actions owns check execution; Git owns selection and history; Oracle executes SQL.

Ready for design under delegated YOLO authority. Screenshots, archive coverage, published manual and inspected presentation remain required, with no inherited completion claims.
