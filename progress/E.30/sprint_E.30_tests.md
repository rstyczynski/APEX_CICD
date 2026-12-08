# E.30 validation in progress

Stock A/B shell gates are not selected by PLAN none/none. Mandatory operational acceptance remains open in the [checklist](sprint_E.30_requirements_evidence.md).

Primary feature PR1 first fails with ORA-20210, normal merge is policy-refused, correction4f0e91c passes hosted Oracle run48046116071. It merged into develop dd631b0. Fresh integrated develop run48046396963 passes. Separate develop-to-release PR2 passes run48046419647 and is promoted. Partner receiving PR1 passes run48046201462 and merges. Reverse source/receiving PRs and primary release-to-main PR4 have since passed their own receiving checks and merged; current identities are recorded in [PR snapshot](tests/pr-state.json). These real Oracle SQL fixture checks do not prove native APEX deployment.

Local actual Oracle receiving fixture passes and uniquely named E30_CI is dropped. Initial reused preservation script is not read-only: it attempts fixed-ID writes and refuses a duplicate, rolling back. Its failure is retained, not counted as a migration replay. Corrected read-only source passes and finds369 history rows,368 successful requests, both consumers2.0.0, clear maintenance, original history/configuration preservation and exact readbacks. No new migration/deployment acceptance is claimed.

## Artifacts

- [Oracle failure](tests/feature-first-failure.log)
- [Policy refused merge](tests/feature-refused-merge.log)
- [Local receiving fixture](tests/local-receiving-fixture.log) and [cleanup](tests/local-receiving-cleanup.log)
- [Toolchain/target access](tests/toolchain-and-target.log)
- [Reused script refusal](tests/qualified-preservation-readonly.log), whose original filename incorrectly implies read-only
- [Corrected read-only preservation](tests/qualified-preservation-corrected.log) and [executed SQL](tests/qualified-preservation.sql)
- [Baseline refs](tests/hosted-baseline.json) and [current PRs](tests/pr-state.json)

Release tags beyond baseline, native artifacts/deployment identity, fresh migration replay, complete UI guide/publication/demo/deck and final audits remain unverified. No external blocker has been established.
