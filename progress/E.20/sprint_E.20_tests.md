# E.20 verification

Status: In progress. No final gate or sprint completion claim.

## New test scope

SM-20 checks source/workflow syntax, disjoint declarations and the qualified native guard. UT-20 uses synthetic valid/invalid evidence to test disjointness, completeness, A/C selection, original stage identity fields, retention and zero-work repeat requirements. It establishes no database behavior. IT-20 will revalidate real hosted run/source receipts, exact tested native migration bytes, unchanged feature branches, actual author/target APEX observations, preserved original A/C stage bytes in numbered release, absent B stage, equal retained-data snapshots and zero new repeat migrations. The [checklist](sprint_E.20_checklist.md) maps acceptance to underlying observations.

## Observed native and browser behavior

Baseline export captures three real tables and three applications. Native baseline verify reports Errors: 0 with one expected no-soft-object warning. Baseline release/deploy installs six changesets. Real Chrome password login and database-backed rendering pass for all author baseline/current views and all three target baseline views. Linked worktrees omit native table migration output and native verify refuses them; ordinary clone staging passes with actual nonempty ALTER TABLE scripts. Full combined comparison against main exposes a branch-associated verification limitation; diagnostic duplicate restaging is rejected before deployment, and scoped native graph verification passes. The [bug record](sprint_E.20_bugs.md) and [design refinement](sprint_E.20_design.md#combined-verification-scope-refinement) describe the exact accepted verification scope.

## Hosted feature tests

Initial A/B/C runs fail because SERVEROUTPUT was enabled before switching PDB. The PL/SQL assertion block completed but the required explicit marker was missing. The correction moves only that setup command; native feature source, migrations and assertions are unchanged. Corrected real runs A 46602029286, B 46602189312 and C 46602241449 pass. Their source/run receipts and exact native migrations are retained under tests/pipeline-A, pipeline-B and pipeline-C. Hosted database/query tests and actual prepared-host browser behavior are separate evidence and are not conflated.

## Artifacts

Every direct native invocation writes its exact captured output under tests using its operation label. [Initial red unit test](tests/red-unit.log), [native baseline install](tests/baseline-install.log), [normal-clone A staging](tests/author-a-clone-stage.log), [normal-clone B staging](tests/author-b-clone-stage.log), [normal-clone C staging](tests/author-c-clone-stage.log), [failed combined comparison](tests/selected-verify.log), [rejected diagnostic restage](tests/selected-stage-verify.log) and [scoped native graph verification](tests/selected-graph-verify.log) are retained. The final gate ledger will list every timestamped gate log.
