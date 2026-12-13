# Project test profile

## Laboratory validation planning — 2026-11-25

The [validation programme](validation-programme.md) maps laboratory design questions to
grouped capability-focused Elaboration experiments. [PLAN](../PLAN.md) owns
E.5–E.14 assignments; Foundation compatibility, breaking coexistence and component
windows belong to E.12, E.13 and E.14, with catch-up and bridge risks validated
inside their related capabilities.
This is planning authority, not a claim that new requirements, mechanisms,
commands or test results have been accepted. Reconcile this document during
the relevant managed design and retain the existing evidence boundaries.


E.3 reopened — 2026-11-05: [PBI-058 native release correction](../progress/E.3/sprint_E.3_release_correction.md) implements the paper's native release/commit/tag/package sequence and updates the [final gap reassessment](../progress/E.3/sprint_E.3_final_gap_analysis.md). The paper is the authoritative E.3 lifecycle reference. Prior closure and v1.0.4 observations below are historical; corrected local upgrade/repeat evidence does not claim a new GitHub run or clean-host installation.

Current E.3 setup: [GitHub environment configuration and ephemeral native connections](../progress/E.3/sprint_E.3_github_configuration.md). GitHub jobs require no machine environment file or .local-apex settings. The temporary prepared-host interactive credential lookup is the explicit [R1-L1 deferral](../progress/E.3/sprint_E.3_handover_review-1-decisions.md#r1-l1--product-owner-policy-choice-required), not production NFR-4 compliance; that record remains a retained dependency until replaced.

E.3 correction: [native APEX/SQLcl with GitHub Actions control](../progress/E.3/sprint_E.3_native_correction.md) supersedes the earlier Python wrapper and recurring source adapter.

E.3 execution update — 2026-11-03: the Product Owner approved the bounded
[Git pipeline design](../progress/E.3/sprint_E.3_design.md) and authorized
implementation through technical handover. The
[walkthrough](../progress/E.3/sprint_E.3_increment_demo.md),
[implementation](../progress/E.3/sprint_E.3_implementation.md) and
[tests](../progress/E.3/sprint_E.3_tests.md) record real Working Copy/Main capture,
classified Git PRs, Release Please version/changelog preparation and manually
selected-tag deployment. PBI-053 is Done; [PLAN](../PLAN.md) owns lifecycle
status. E.4 and PBI-042/PBI-060 were accepted and closed on 2026-11-25;
[the handover](../progress/E.4/sprint_E.4_handover.md#sprint-closure--2026-11-25)
records the bounded experiment and closure decision. The wider E.1 requirements
below retain their baseline meaning. E.3's ordinary Working Copies, sequential
checkpoint and inherited native APEX approach are approved prototype dispositions,
not proof that atomic reservations, full fencing/drift/identity coverage or
FR-13 automation have been completed. The Product Owner accepted the prototype
and closed E.3 on 2026-11-05; the
[handover closure](../progress/E.3/sprint_E.3_handover.md#sprint-closure) records
the decision and remaining backlog work.



## Status and purpose

The [E.2 analysis scope](../progress/E.2/sprint_E.2_proposedchanges.md) requires
source-traceable gap findings and focused exercises presented through a
reproducible walkthrough. The [revised E.2 verification design](../progress/E.2/sprint_E.2_design.md#testing-strategy)
uses no separate automated/regression suites for disposable helpers, as directed
by the Product Owner and recorded in E.2 PLAN parameters. Actual
exercise assertions, observed outcomes, preservation checks and live handover
remain required. The Product Owner accepted the revised design on 2026-10-19. No separate test skeletons or test manifests are introduced. A shared/production-code change triggers a fresh
verification assessment rather than inheriting this prototype-only tailoring.
The [actual E.2 evidence](../progress/E.2/sprint_E.2_tests.md) and
[walkthrough](../progress/E.2/sprint_E.2_increment_demo.md) record observations,
retained failures. The Product Owner accepted the
[assessment and handover](../progress/E.2/sprint_E.2_handover.md) on 2026-11-03.
E.2 closes with its Test: none / Regression: none experiment profile; no
new suite or production-release pass is implied.

The [original Foundation upgrade scope](../progress/E.5/sprint_E.5_proposedchanges.md) requires
compatible and breaking Foundation upgrade evidence, migration catch-up,
continuous unaffected-consumer traffic, dual-write failure/recovery checks and
separate component maintenance windows. Exact commands and measurable limits
must be approved during the assigned E.12–E.14 designs on the qualified toolchain; existing E.1 checks do not establish these
new acceptance outcomes.



The [E.1 handover checks](../progress/E.1/tests/handover_checks_20261018.txt), [presentation walkthrough](../progress/E.1/sprint_E.1_increment_demo.md) and [completion assessment](../progress/E.1/sprint_E.1_assessment.md) identify current executable evidence and remaining cases. The I.1 future-command statements below preserve the original analysis contract; they are not a current inventory of implemented scripts or a claim that every specified test has passed.

The [repository and pipeline draft](../progress/E.1/repo_layout.md#pipeline-paths-and-release-identities) maps source/artifact/environment roles to these checks. Keep it aligned with this contract and the linked E.1 execution evidence.

Concrete command contract for PBI-009, accepted with the revised I.1 analysis baseline on 2026-10-16. Commands below describe future E.1 interfaces; **none is claimed working or executed in I.1**. SQLcl, application sources, controllers and test runner do not yet exist as project deliverables. E.1 must implement and verify them after its own setup/design approval. This replaces unspecified toolchain fields with exact intended commands without implementing the application early.

I.1 has `Test: none` and `Regression: none`: document consistency, source review, read-only environment assessment and shell syntax are its checks. No PL/SQL tests or application test skeletons are created or run this sprint.

## Review correction gates

[Review decisions](../progress/E.1/sprint_E.1_review-1-decisions.md) and the [bug register](../progress/E.1/sprint_E.1_bugs.md) define focused BUG-2–7 corrections. Run `bash tests/run.sh --unit --new-only tests/manifests/review_fixes.manifest` for release reconstruction/tamper/conflict, pre-SQL config validation, infrastructure exit policy and dirty-test-provenance checks. Native SQLPlus probes and current area/isolation checks supplement those cases. Exact historical input reconstruction is not a new candidate attestation or a claim that the full independent A–H acceptance replay passed. [Preparation steps](../progress/E.1/cicd-walkthrough.md#prepare-reviewed-release-inputs) keep acquisition separate from provisioning.

## SQLcl PROJECT toolchain compatibility (NFR-5)

Production acceptance for [NFR-5](srs.md#quality-requirements-and-initial-release)
requires the following evidence; this list records required coverage, not a
claim that a new automated test suite or toolchain upgrade has passed:

1. A matching project/client release and qualified build complete native export,
   stage, verify, packaging and deployment, with the actual tool version retained.
2. A deliberately mismatched client is rejected before source/distribution or
   target writes. The pipeline reports nonzero failure even if a native command
   returns zero alongside its mismatch diagnostic.
3. Several installed clients do not change selection: processing uses the
   version recorded for the selected Git state, including a historical tag.
4. An approved upgrade updates project metadata and tool setup/pins together,
   and passes the native sequence, repeat deployment and data-preservation checks.

[E.3 evidence](../progress/E.3/tests/native-sqlcl-version-compatibility.md) records
the observed mismatched export rejection and successful matching export. It
does not establish full production acceptance or qualify SQLcl 26.3 for this
project.

## Execution prerequisites for E.1

E.1 must take ownership of executing/adapting the I.1-owned [infrastructure lifecycle procedure](deploy.md), using it to provision, verify and destroy scoped experiment infrastructure as needed. I.1's analysis reference was Podman 6.0.0, database 23.26.3.0.0, APEX 24.2.0 and ORDS 25.3.0.r2671248 on 2026-10-16. Record the procedure/script revision and actual tool/image versions used. Validate lifecycle teardown with disposable fixtures only, preserving retained data, credentials and evidence. Do not assume a VM is already present or recreate infrastructure during ordinary application upgrades.

Run from the operator's project checkout. Use the selected single-host A/B/C proof: separate identities, private application/schema/workspace areas, independent checkouts and concurrent clients against one delivery-control authority. Provision approved collision-checked mappings for developer/task areas, a disposable validation area and retained user_acceptance_test. Candidate and integration_test roles may reuse the disposable area sequentially after verified reset; never run unaccepted candidate work in retained user_acceptance_test. The current integration/UAT schema identities are **E1_INTEGRATION** and **E1_UAT**, with mappings in [areas.json](../config/areas.json). Bootstrap ownership/evidence authority before the first Foundation task; its records must survive ordinary Foundation changes/imports. Use SQLcl 25.3.0.274.1210 and Java 21 with recorded exact patch/checksums. Protected named connections `lab-dev` and `user_acceptance_test` must authenticate as their application schemas to `127.0.0.1:1521/FREEPDB1`; check effective identity before writes. Existing administrator credentials must not become CI credentials.

Proposed E.1 entry points, to implement under its accepted test design:

```bash
bash scripts/cicd-build.sh
bash scripts/cicd-integration-test.sh .local-apex/releases/lab.tar
bash scripts/cicd-promote.sh .local-apex/releases/lab.tar user_acceptance_test
bash tests/run.sh --smoke
bash tests/run.sh --unit
bash tests/run.sh --integration
```

Build must validate the complete source set and package a clean reviewed revision as `.local-apex/releases/lab.tar`, with its commit/tool manifest and external SHA-256 receipt. Reject a dirty product source set or files missing from the declared complete-release/assembly-stage contract. A seed/Foundation-only artifact explicitly contains no application export; its component-specific assembly checks must not be reported as passing the full greeting release gates. Packaging does not export live DEV during promotion. Do not overwrite a retained archive: subsequent archives get distinct retained identities/paths. The example path identifies the selected run's archive. integration_test takes that archive, records its SHA-256/accepted commit, declared starting baseline and controlled nonsecret inputs, and proves clean complete installation plus the one declared additive upgrade path in disposable targets. Assembly archives instead qualify against their declared stage and component-specific checks; they cannot claim complete-release integration_test. Promotion rejects missing integration_test, changed bytes, an unsupported target start or mismatched configuration evidence. It uses those same qualified bytes; PR candidate validation is a separate gate. The project controller must run SQL from the verified archive rather than mutable checkout files. These entry points are proposed, not scripts delivered in I.1.

Smoke verifies target identity, database/APEX version, expected application identity, installed component versions and an HTTP route; declared initial assembly explicitly checks absence where appropriate and records unavailable full-application cases as not applicable, never passed; incorrect targets or incompatible/unknown version combinations fail before deployment writes. Unit tests use small PL/SQL assertions for composition/validation against dedicated test fixtures; no additional test framework is proposed. Integration qualifies/deploys and repeat-deploys the same archive, retaining seeded history. A retry may reuse it only after safe repeat/resume is established. A forward repair containing changed code/migrations uses a new reviewed archive qualified against the approved partial starting state; preserve the original archive and receipts. Every entry point returns zero only when all assertions pass, prints case IDs and outcomes, and retains a redacted timestamped log. The runner must support the method's `--new-only` manifest filter; unfiltered invocation is regression.

## Underlying tool commands

These interfaces are also **proposed and unrun**. Their referenced SQL files are to be created in E.1, not treated as existing working examples.

```bash
sql -version
java -version
sql -name lab-dev @deploy/export.sql
sql -name integration_test @deploy/validate.sql
sql -name integration_test @deploy/install.sql
sql -name user_acceptance_test @deploy/validate.sql
sql -name user_acceptance_test @deploy/install.sql
sql -name user_acceptance_test @tests/unit/greeting.sql
```

`integration_test` is a protected mapping to the disposable integration_test role; candidate jobs use its separately reset candidate role, never user_acceptance_test. The integration_test/promotion controllers establish the verified archive execution directory and input mapping before invoking installation SQL. Low-level SQL commands alone are not a replacement for artifact/ownership/integration_test gates.

`export.sql` loads `APP_ID` from the verified DEV mapping and runs:

```text
apex export -applicationid &APP_ID -split -skipExportDate -expOriginalIds -expSupportingObjects N
```

`validate.sql` guards identity, expected target revision, live fingerprints, state, component compatibility and the upgrade path before the first command below. The deployment controller repeats these checks under exclusive ownership before installation; validation alone does not reserve the target. `install.sql` guards identity, runs the second, sets the explicit APEX installation context, imports the split metadata and applies nonsecret target settings:

```text
lb validate -changelog-file db/changelog.xml
lb update -changelog-file db/changelog.xml
```

Options derive from the [APEX 24.2 export reference](https://docs.oracle.com/en/database/oracle/apex/24.2/aeadm/exporting-one-or-more-applications.html) and [SQLcl 25.3 Liquibase reference](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.3/sqcug/liquibase.html). Prove shell exit behavior for SQL, Liquibase and APEX failures with negative cases; merely printing an error is insufficient.

## Required evidence, not tests implemented in I.1

**SM-1:** Expected target/version/application identity and HTTP route succeed; wrong schema/workspace/application mapping is rejected without writes.

**SM-2:** A reviewed Foundation/Hello/World version triple and supported upgrade path are accepted. An incompatible Hello/World pair, unsupported Foundation version, unexpectedly missing metadata and a mismatch between APEX labels and registry are rejected before deployment writes. Preserve the observed installed set on rejection. Do not infer compatibility from matching major versions alone.

**UT-1:** Seed composition is exactly `Hello World`; prefixes, Unicode and 100-character boundary entries work; empty, oversized and inactive selections fail. **UT-2:** Default ownership/deactivation rules and atomic history insertion hold; configuration changes leave earlier snapshots unchanged.

**IT-1:** Export twice without edits and inspect differences. Validate the current PR candidate in a disposable area; after merge build one accepted-revision archive, qualify those exact bytes for clean reconstruction and the declared additive upgrade, then promote them to user_acceptance_test. Record unchanged archive hash, accepted commit, integration_test/deployment receipts, target configuration identity and observed greeting. Reject stale PR evidence, changed bytes, missing integration_test and unsupported starting versions. Verify disposable reset cannot touch user_acceptance_test history. **IT-2:** Upgrade with an additive database change and a Hello or World change; all 20 prior sentinel history rows retain their complete values. Repeat the archive: migrations/seeds do not duplicate, user_acceptance_test settings remain correct, and DEV data is unchanged. **IT-3:** A failing precheck blocks deployment; a separate failure after committed additive DDL stops subsequent steps. Inspect live partial definitions/version records and authorize a recovery linked to the failed attempt and current generation. Inject an intervening unexplained change and reject recovery until reviewed reconciliation. Qualify the selected new repair archive against the inspected partial state, recheck that starting state under ownership, repair and prove history preservation. Separately establish when unchanged bytes can safely resume. Incomplete observation/unsupported recovery stays blocked; logs alone do not prove what committed. A coordinated upgrade cannot report success with mixed versions. **IT-4:** From the reviewed greenfield seed and bootstrapped control authority, verify the explicit assembly manifest: Foundation-only component checks succeed and release A's reservation while root maintenance blocks ordinary/incomplete dependent behavior; deliberately absent Hello/World are recorded without fake versions. Allow only the declared subsequent assembly stages. Require the complete approved triple for the first operational user_acceptance_test release. The same missing metadata on a previously complete target is rejected. Show Foundation, Hello and World labels, compare them with artifact metadata and installed records, and verify accepted/rejected complete version sets. These are future cases, not tests implemented in I.1.

Automated browser checks sign in, edit each component independently, submit a greeting, reject invalid values, display escaped markup, refresh history and check pagination with 21 rows. SQL and HTTP 200 cannot substitute for that evidence. Manual walkthroughs supplement these automated checks. E.1 covers its accepted thin slice; full-page behavior remains a release gate if deferred from the prototype.

All fixtures are synthetic and confined to dedicated lab targets. Never discard retained history, touch unrelated resources or log secrets; scope teardown to the owned disposable experiment instance. Use local services for execution after tools are provisioned. Record prerequisite failures separately from product failures. Before activating E.1, obtain Product Owner acceptance of this command contract; before claiming tests pass, implement and actually execute them.

## Collaboration evidence proposed after use-case refinement

**IT-5 — Core multi-developer journey:** A starts from the reviewed greenfield seed (or the separately verified UC-12 adoption path), reserves and delivers Foundation through a task branch/PR, passes component-specific assembly checks and releases ownership while the root remains maintenance. Foundation must reconstruct without Hello/World-owned objects. No completed Hello/World application is supplied to bypass their authoring work. From its accepted baseline, B and C reserve and develop Hello and World on separate task branches/targets. The two different-component reservations must coexist. Capture their actual APEX definitions through SQLcl into the appropriate checkout; verify canonical identity/path handling, deletion reconciliation and an unchanged second capture. Reject wrong source mappings or unsafe overwrites of uncommitted work. Merge, import the combined SQL into the validation target and show both intended changes, correct component versions and retained history. Record which state was private/shared. B/C each add a component-owned page/navigation entry so both exports touch shared bookkeeping; retain both additions. After B's acceptance, C incorporates B's accepted revision without treating inherited Hello changes as new C-authored edits. Preserve provenance and revalidate the candidate. The complete accepted application deploys under target ownership without reacquiring authoring reservations for completed/unchanged components.

**IT-6 — Scope enforcement and exceptional reconciliation:** Attempt to capture or integrate a change outside semantic ownership and reject it, including an unauthorized change to shared composition/security/controller behavior. Allow only bounded validated generated-file reconciliation. Discover additional task scope, preserve work, atomically request the complete expanded set and return a conflict if unavailable; verify no partial acquisition or indefinite hold-and-wait. Revalidate the base before resuming. In an explicitly controlled out-of-tool/break-glass variation, introduce same-page/shared version metadata conflicts, then require reviewed reconciliation and renewed import/behavior checks. This variation does not permit two managed tasks to own Hello concurrently. Exercise a page deletion and colliding/ordered database changes. Reject missing dependencies, duplicate page/component identities and stale exports rather than silently dropping work. Use native Working Copy repair only as a break-glass variation, returning the change through reconciliation/PR. Its replacement semantics do not prove Git merge behavior or schema isolation.

E.1 must refine and validate a feasible task-area layout within the selected single-host proof and validate export identity stability before this experiment. These are future case specifications only. No task branches, developer schemas, APEX copies or executable tests were created in I.1.

For the PR flow, IT-5/6 must validate the combined task/target-branch candidate before merge. A changed PR or integration baseline invalidates an earlier result until the updated candidate passes. A failed foundation/compatibility or APEX integration gate blocks merge; CD uses the accepted merged revision. These are pipeline acceptance requirements, not a workflow implemented in I.1.

## Drift, concurrency and state evidence proposed for E.1

**SM-3:** A stale expected generation or changed live APEX fingerprint blocks installation without changing the running target to failed. Missing/mismatched fingerprint profiles or baseline metadata also block an existing-target deploy. Only explicitly approved first provisioning may start without an installed base.

**IT-7 — Drift and break-glass reconciliation:** Establish a successful baseline; recompute its fingerprint without edits and obtain the same result. Change a page in App Builder without changing its version; detect drift and preserve the changed source before any deployment overwrite. Check page deletion/shared metadata coverage and a separate manual schema change. Reconcile a retained emergency fix through a reviewed branch and controlled deployment. Record exact export options and any target-configuration differences. Do not treat an old artifact checksum or migration ledger alone as the live-content check.

**IT-8 — Concurrent deployment:** Two attempts expect the same target revision. Only the owner passing a fresh guarded check may mutate it; the other is rejected or rechecks and rejects the advanced generation. Cover the full application-import scope and dependency versions. Demonstrate how emergency editing is excluded from the check/write interval; our own mutex does not lock App Builder itself. Prove ownership persists across DDL commits, SQLcl subprocesses and connection failure; after restart inspect durable authority/attempt records before recovery. A transaction row lock released by a commit is insufficient.

**IT-9 — State inheritance and recovery:** An untagged Hello page inherits Hello maintenance. An explicitly ready child cannot bypass a blocked ancestor; a failed Foundation blocks dependent actions. Exercise direct URLs, form submits and existing sessions, not merely hidden navigation. Prove maintenance → ready requires all checks, mutation failure remains blocked with a reason, and an interrupted controller cannot silently restore readiness. Reject invalid/missing root state and preserve target state across imports. Verify controlled diagnostics remain usable. After preliminary installation/integrity checks, a dedicated deployment-scoped verifier must exercise the real greeting/history path while ordinary direct submissions and existing sessions remain blocked. Bypass only the active deployment-maintenance restriction; failed/unknown dependencies and normal authorization still block, and negative state tests must observe them. Cover draining/fencing active mutations, no unrestricted import interval, stale verifier permission and interruption. Revoke permission and reconcile final availability/configuration/fingerprint evidence before publishing readiness. Identify verifier-created synthetic rows without changing retained history. Demonstrate authorized failed → maintenance → ready repair with history retained and consistent state/version/fingerprint receipts.

All cases above are specifications only. No SQL, test harness, drift collector, state registry or deployment lock has been implemented or exercised in I.1.


## Initial adoption and complete developer journey

**IT-10 — Bootstrap the golden source (UC-12):** Capture an identified source application and its required database/static dependencies without committing secrets or runtime business data. Record versions/profile/provenance, reconstruct the candidate Git revision in a controlled target and compare required definitions/behavior before accepting the baseline. Missing dependencies, an inconsistent capture, a populated unverified target or unsafe repository overwrite must block adoption. Prove that subsequent release packaging uses the accepted Git revision, not a fresh developer export.

**IT-11 — Developer onboarding and complete cycle (UC-8/9/10/7/4/11):** Start with a documented workstation/access state, verify supported software and permissions, obtain a private development area on the selected single host, and associate it with a task branch/base. Edit a focused page, capture/review/commit, submit and revise a PR, validate/merge, deploy, verify behavior/version/history/receipts, then refresh safely for the next task. Record the environment variant actually tested; do not claim both variants passed from one run. Missing permissions/tooling and uncaptured work must produce actionable blockers rather than silent data loss.

IT-10/11 are future evidence requirements, not implemented or executed tests. The existing smoke/unit/integration command contract remains proposed; Elaboration refines the bounded prototype cases before construction.


**IT-12 — Core early same-component rejection:** After the A/B/C component delivery cycle, synchronize B and C to request Hello in UC-9 from the same accepted base. Exactly one atomic reservation succeeds; the other returns a conflict identifying the owner/task before creating its managed branch, provisioning its task area or permitting editing. Assert no code/version/runtime-state change from the rejected request. Repeat with the other developer winning. Show that reservations of Hello and World can coexist and that reserving Hello prevents a competing task even on another Hello page. After verified completion or safe cancellation, the loser must obtain fresh ownership against the new accepted baseline. Validate stale-token rejection after authorized reassignment and atomic all-or-none acquisition for a change spanning multiple components.

IT-5 and IT-12 are required proof-of-concept evidence for the multi-developer design. IT-8 separately covers the target deployment race; it cannot substitute for early task rejection. These specifications have not been implemented or executed in I.1.

## Automation interface validation

SRS FR-13 is a foundation requirement. Validate architecture inventory AI-1–10 during Elaboration, at the depth of each approved experiment. For each entry record the exact tool/server versions, executable command or API sequence, target and required grants, inputs/outputs, successful unattended run, relevant rejection/failure case, exit status and redacted evidence. Mark each entry validated, failed or not yet exercised; a proposed API or successful administrator-only run does not establish routine CI readiness. This evidence requirement is part of selecting the tools, not a separate product feature.

Use the established cases rather than duplicating them: SM-1/IT-11 for connection/provisioning; IT-1/5/10 for capture/import; IT-2/3 for migrations; SM-3/IT-7 for drift; IT-8/9/12 and SM-2 for release/state/version/ownership controls; UT-1/2 and automated browser assertions for application behavior; IT-5/11 and scoped lifecycle experiments for orchestration/infrastructure. Recovery after an injected failure must also execute through the supported command/API path after the required human decision. Record any uncovered operation as an architectural gap and refine the plan before claiming the automation requirement satisfied. No interface validation or browser test implementation is claimed in I.1.

## Elaboration order and architecture exit

Refine PBI-011 into bounded children at E.1 setup/design, with approval before construction. First prove control bootstrap, topology/permissions and minimal atomic reservation/reassignment with concurrent clients; ownership feasibility must not wait until the full system exists. Then prove initial assembly, capture/identity and combined reconstruction, immutable archive integration_test, guarded delivery/verification/repair, and the complete A/B/C cycle including the Hello race. Reuse the cases above rather than creating a feature per mechanism.

Lifecycle Architecture requires evidence for these core controls under the selected topology and supported clean/additive-upgrade/repair paths. Complete page layouts, exhaustive input combinations and additional workstation variants may remain for Construction. If critical feasibility remains open, propose further Elaboration instead of declaring the architecture stable. This is an experiment/exit recommendation, not an E.1 activation or child-PBI assignment.

### Bounded initial-release subcase

Run `bash tests/run.sh --integration --new-only tests/manifests/initial_release.manifest` after initial Q/user_acceptance_test publication and explicit post-delivery sentinel preparation. This read-only delivery repeat check compares all retained history/configuration fields, requires matching successful archive receipts and live APEX fingerprints, and checks the fixture remains repeatable. It verifies the existing initial result; it does not perform fresh reconstruction. Full IT-1 upgrade/repeat-import and IT-2 patch criteria remain pending. Browser verification is separate, as documented in the E.1 test evidence.

### Selected Hello patch and protection increment

Run `bash tests/run.sh --integration --new-only tests/manifests/patch_protections.manifest` for IT-2, SM-2 and the focused IT-7 page-drift slice after both patch integration_tests and user_acceptance_test publication. IT-2 verifies identical-byte receipts for fresh/initial-upgrade starts, live fingerprints and field-level preservation of the retained 21-row baselines; its correction fixture rolls back. SM-2 exercises the incompatible proposal gate with before/after target/control comparisons. IT-7 checks real Oracle error propagation versus stored diagnostic text, injects the separately authored native page fixture, rejects drift and explicitly restores the original fingerprint while preserving data.

The fixture sequence replaces user_acceptance_test APEX definitions and may require runtime re-login; stop other user_acceptance_test authoring/deployment first. It does not rebuild/reset retained user_acceptance_test or install business seed. The initial-release manifest applies only while both live targets still contain that initial release; it is historical after upgrading. The full IT-1 candidate/reconstruction gate and broader concurrency, schema drift, maintenance/verifier fencing and repair acceptance remain open; passing the selected manifest is not a full integration/sprint-completion claim.

### Fresh walkthrough lifecycle

Run `bash tests/run.sh --unit --new-only tests/manifests/walkthrough_lifecycle.manifest` for the cleanup ownership boundary: allow only the known lab inventory; reject unrelated consumers of named volumes/network/secret and unexpected mounts/images before mutation. These local policy tests do not substitute for Oracle isolation or concurrency tests. After A–H, run `bash tests/run.sh --integration --new-only tests/manifests/walkthrough_lifecycle.manifest` for the registered IT-2 result/preservation assertions against this fresh cycle; it does not rerun cleanup.

The same focused unit manifest also tests infrastructure exclusion, control-only setup, single-area provisioning/reset and developer password/profile scope. These mocks test responsibility boundaries, not Oracle concurrency.

The destructive fresh-start experiment is a separate explicit operator sequence in [deploy.md](deploy.md#fresh-walkthrough-infrastructure-sequence): prerequisites, named host preparation, complete lab cleanup and fresh database/APEX/ORDS installation. It must first prove **zero project schemas/workspaces immediately after infrastructure installation**. Then explicitly initialize project control, provision each named area, configure each developer with only their assigned password, and run readiness/isolation checks before A–H. Provisioning and private developer setup must not be hidden in infrastructure installation. It is not part of ordinary regression and must never be invoked as a hidden fixture reset. The A–H rehearsal then executes reviewed source installation, new integration_test/promotion receipts, both patch starts, this-cycle field preservation and selected rejections/restoration. CLI runtime examples are explicitly synthetic verification; browser checkpoints remain separate in live mode. Archives/credentials remain on the host; no prior business history is restored. Broader concurrency/maintenance/recovery criteria remain unchanged.

## C browser-verification retry control

Run `bash tests/run.sh --unit --new-only tests/manifests/development_verification.manifest` for the selected C checkpoint loop: retry a missing required snapshot, exit on q, and stop on unexpected SQL failure. These control-flow tests stub Oracle/browser boundaries. The exact saved Hello World by VERIFIER remains required; other text may be valid business data but does not satisfy that walkthrough fixture. See [C verification steps](../progress/E.1/cicd-walkthrough.md#c-deliver-world-and-complete-the-assembly) and [observed results](../progress/E.1/sprint_E.1_tests.md).

## Release browser-verification retry and bounded UAT resume

The same verification manifest now also checks D/E/F's missing-fixture retry, q and unexpected SQL failure paths. E alone adds a restricted initial 1.0.0 continuation after ORA-20619: validate the same archive/epoch/owner and root/native checkpoint, rerun archived integrity and rollback unit checks, repeat the browser assertion and then use archived publication. No migration/import/reset or new attempt is allowed. See [E continuation](../progress/E.1/cicd-walkthrough.md#resume-e-at-its-restricted-verification-checkpoint) and [operator guidance](../progress/E.1/user_manual.md#resume-initial-uat-verification).

## Post-publication upgrade-example preparation

E's announced UAT history fixture must work when active Hello/World entries were explicitly selected in the UI and a default remains unset. It selects active entries explicitly, preserves configuration and old history, and appends only the missing snapshots to reach twenty. A bounded post-publication continuation requires the same ready initial archive/live fingerprint and compares an existing preservation baseline rather than replacing it. See [E continuation](../progress/E.1/cicd-walkthrough.md#resume-e-after-publication-prepare-upgrade-examples) and [operator guidance](../progress/E.1/user_manual.md#resume-uat-upgrade-example-preparation). This is test-data preparation, not failed-deployment repair.

## Manual Page Designer drift demonstration

[H.1](../progress/E.1/cicd-walkthrough.md#h1-change-a-page-in-app-builder) adds an operator-executed variation of the selected IT-7/PBI-011.7 page-drift check, with evidence under PBI-012 and UC-5/FR-10. Start from a matching published patch; save a single reversible page-title edit in E1_UAT without changing versions; require the actual preflight's specific drift rejection and unchanged snapshots. Restore the exact property and require the original published fingerprint. Temporary workspace developer access is removed after the demonstration. [Operator guidance](../progress/E.1/user_manual.md#manual-page-designer-drift-demonstration) links the same procedure. This variation is documented for manual execution; no new browser execution is claimed. Schema drift, general reconciliation and concurrency remain outside this demonstration.

## Drift check outcomes

The [three demonstrations](../progress/E.1/cicd-walkthrough.md#h-reject-deployment-over-unexpected-live-change) use the same operator drift command on unchanged content, a manual Page Designer edit and a scripted fixture edit. The checker classifies only a specific successful preflight as NO DRIFT and only a specific nonzero fingerprint rejection as DETECTED DRIFT; arbitrary errors cannot pass. Both recognized outcomes require unchanged before/after target/control snapshots. Default checker success means the inspection/protection assertion passed; it does not authorize deployment over drift. Optional --expect-clean/--expect-drift asserts an expected phase for automated testing. H requires clean before injection/restoration completion and drift after injection. [The operator manual](../progress/E.1/user_manual.md#one-drift-check-three-demonstrations) describes these same outcomes.

Run `bash tests/run.sh --unit --new-only tests/manifests/protection_outcomes.manifest` for clean, drift, unexpected Oracle failure, silent failure, missing expected drift, unexpected baseline drift and compatibility regression cases. These focused tests classify captured controller output; they do not perform browser editing or deployment.

## Read-only drift source review

The [H.1 review/decision/restoration steps](../progress/E.1/cicd-walkthrough.md#h1-change-a-page-in-app-builder) and [operator explanation](../progress/E.1/user_manual.md#inspect-manual-drift-before-deciding-restoration) separate source comparison from the user's decision to restore edited properties. cicd-drift-diff.py requires the exact successful patch/source/configuration receipt, captures native APEX source and checks stable fingerprint/receipt across capture. It prints page attribute differences and preserves both source trees, review.diff and raw.diff. Only target offset lines and generated Manifest comments are removed in the shorter comparison; behavior, unknown differences and deployment metadata remain visible. No source import, data mutation, Git update or baseline adoption occurs.

Run `bash tests/run.sh --unit --new-only tests/manifests/drift_review.manifest` for five underlying cases: bounded normalization with complete raw diff, added/deleted source, escaped region names, unrelated receipt rejection and unchanged source. The native manual-drift check reports the current Home title/region changes without restoration. This is APEX source review, not a general SQL semantic diff or failed-deployment recovery tool. Restoration acceptance still requires the original published live fingerprint, not merely a clean text diff.

The operator entry point for that source review is `bash scripts/cicd-protection-check.sh drift --show`. After a recognized drift rejection and unchanged-snapshot checks, it invokes the read-only comparison helper; a clean result reports no unexpected differences to display. Review failures propagate as nonzero without restoration. H.2 uses --expect-drift --show together. The protection-outcome manifest also covers --show with expected outcomes, rejection of compatibility --show and conflicting/duplicate flags.


## Review repair and clean-checkout validation

`bash scripts/cicd-walkthrough-I_repair.sh --rehearse` explicitly executes the selected native BUG-7 failure/observation/repair/negative/repeat experiment in disposable integration. It requires a fresh case, known ready 1.0.1 start and at least twenty baseline rows. It does not replace full IT-3/9 concurrency/unknown-state coverage or browser validation. [Recorded proof](../progress/E.1/tests/recovery_proof_20261018.txt) shows 21 preserved rows/settings and retained failure/success history. [Independent checkout procedure](deploy.md#independent-checkout-rehearsal-while-retaining-the-current-lab) validates clean source/inputs in a separate VM while preserving the retained lab intact; its results must be recorded before claiming that gate passed.

## E.3 implemented pipeline checks

The [E.3 specification](../progress/E.3/sprint_E.3_design.md#test-specification)
retains SM-1/IT-1/IT-2. These parent commands perform fixed **reference-run
regression**, not selected-LAB replay acceptance:

```bash
bash tests/run.sh --smoke --new-only progress/E.3/new_tests.manifest
bash tests/run.sh --integration --new-only progress/E.3/new_tests.manifest
bash tests/run.sh --smoke
```

The recorded historical totals are 1/1, 2/2 and 2/2. SM-1 statically checks the
example workflows, configuration boundary and nine PR classification fixtures.
IT-1/IT-2 hard-code rstyczynski/APEX_CICD_E3 and
progress/E.3/tests/github-environment-journey.json: deployment 41679427616,
qualification 41679432928, tag v1.0.4. They read existing public run metadata and
download retained artifacts into disposable directories; they do not dispatch
workflows, create a clone with a missing file or execute native verification.
A new download is not a new workflow result, and artifacts can expire.

IT-1 checks the recorded PR/tag/archive/changelog identities and reported setup,
preservation and cleanup steps. IT-2 checks the recorded qualification receipt,
positive log and the specific missing-file ERROR/count/path using the shared
assertion. Compatibility with its path-less legacy receipt is allowed only for
the pinned original source/run/path; new-format receipts require the selected
path and controller identity. Historical receipts are never rewritten.

Platform smoke makes a current HTTP probe using the **seed** environment's ORDS
and application variables. It requires permission to read that seed environment;
public source access or LAB ownership is insufficient. It checks a login form,
not LAB_USER authentication or the selected LAB's current state. Parent checks
need gh, Git, jq, Node, curl, shasum and awk; SM-1 also needs actionlint. They
need no local database passwords or private snapshots.

For a new LAB replay, use the operator repository and actual source/release PRs,
generated tag/source SHA, deployment receipt/archive identity and native logs,
separate qualification run if performed, and browser title/history observations.
Passing seed readers cannot substitute for those checks or be required of every
LAB operator. Wider drift/fencing/identity and new-host reproduction remain deferred.

The review's focused offline classifier/receipt regression is separate:

```bash
bash tests/unit/test_missing_changeset.sh
```

It exercises the actual assertions against retained and synthetic diagnostic
fixtures, including unrelated errors, wrong paths, incomplete output, ANSI and
wrapped paths, and new/legacy receipt constraints. It does not connect to Oracle,
dispatch qualification or establish a new native runtime success.


## E.4 qualified experiment boundary

The [accepted E.4 design](../progress/E.4/sprint_E.4_design.md) and
[current evidence](../progress/E.4/sprint_E.4_tests.md) qualify three independent
native author processes, a later announced release branch, separate A/C opt-in and
manager admission, B preservation, and supported central DEV synchronization/repeat.
One Codex operator simulated the roles; no three-human study or production fencing
is claimed. The native checksum changed after exact title restoration because the
only remaining full-source difference was p_version_scn; the Product Owner approved
reviewed counter-only recovery. Status API operations also change fingerprints.
The [manual](../progress/E.4/user_manual.md) owns the bounded operating procedure;
[handover](../progress/E.4/sprint_E.4_handover.md) owns review/acceptance. Broader
product obligations remain unchanged. [PLAN](../PLAN.md) owns assignment and status.


E.4 uses the existing runner with `progress/E.4/new_tests.manifest` for A1/A3 and
`progress/E.4/regression_tests.manifest` for the approved native-pipeline B1 slice.
The grouped integration assertions validate current runtime receipts and read-only
GitHub evidence; they do not replay target writes. The actual native/browser cases,
controlled-restoration correction and exact outcome boundaries are in the linked
test report. Unit tests and broader E.1 runtime regression are not selected here.

## E.5 qualified backend experiment

The [E.5 walkthrough](../progress/E.5/sprint_E.5_increment_demo.md) explains the complete manual journey and the [test report](../progress/E.5/sprint_E.5_tests.md) records passing A1/A2/A3/B1 gates. Use the existing runner with `--new-only progress/E.5/new_tests.manifest` for smoke, unit and integration; ordinary `--smoke` is the selected regression suite. Five real utPLSQL cases, repeat/reorder preservation, controlled timestamp/locale, explicit DDL cleanup, native release exclusion and separate live browser comparison qualify the bounded CREATE experiment. Coverage counts describe the retained measured run; condition-line attribution can vary. This is not broad application/security/concurrency or fresh-host qualification.

## E.6 selected verification

The [E.6 test report](../progress/E.6/sprint_E.6_tests.md) records A1/A2/A3 and B1/B2 results. Use `progress/E.6/new_tests.manifest` with the existing smoke/unit/integration runner. The activation explicitly selects `--component secure_backend` for smoke/unit regression: all current pipeline/platform smoke, prior backend unit and new contract cases, with new evidence redirected into E.6. Native session setup is tested separately from actual browser password authentication/page submission. [The walkthrough](../progress/E.6/sprint_E.6_increment_demo.md) gives full SQL, commands, prerequisites and expected outcomes before invocation.

## E.7 qualified experiment

[The E.7 walkthrough and deck](../progress/E.7/sprint_E.7_increment_demo.md) explain the bounded fresh-target upgrade/state/identity experiment; [its test report](../progress/E.7/sprint_E.7_tests.md) records passing A1/A2/A3 and full smoke/unit regression, HTTP stage checks and native Chrome visibility. [Implementation boundaries](../progress/E.7/sprint_E.7_implementation.md#finalization-and-qualified-boundaries) and [handover](../progress/E.7/sprint_E.7_handover.md) distinguish completed Elaboration criteria from production obligations. This experiment uses verified explicit SQL bundles; native SQLcl PROJECT production deployment requirements remain unchanged.

## E.8 candidate experiment

[The E.8 design](../progress/E.8/sprint_E.8_design.md) selects A1/A2/A3 with `progress/E.8/new_tests.manifest` and full B1/B2 smoke/unit regression. [Walkthrough](../progress/E.8/sprint_E.8_increment_demo.md) and [test report](../progress/E.8/sprint_E.8_tests.md) distinguish synthetic aggregation tests from fresh Oracle candidate execution. Each cadence tests a locally merged proposed candidate, not a published remote PR status. Trusted policy selects the complete single-behavior inventory; missing or unsuccessful mandatory evidence rejects success.

## E.9 review and merge verification

The [E.9 implementation](../progress/E.9/sprint_E.9_implementation.md) and [verification](../progress/E.9/sprint_E.9_tests.md) record the bounded local capability service, report freshness and protected integration experiment. This document retains its existing requirements/design/test authority; the experiment does not assert GitHub or production identity/isolation qualification. See the [walkthrough](../progress/E.9/sprint_E.9_increment_demo.md) for reproducible operation.

## E.10 isolated execution experiment

The [E.10 design](../progress/E.10/sprint_E.10_design.md), [verification](../progress/E.10/sprint_E.10_tests.md) and [walkthrough](../progress/E.10/sprint_E.10_increment_demo.md) describe the local rootless-container experiment for PBI-072/073/074. Requirements remain owned by the SRS/backlog, architecture by this project's architecture document and operating steps by the walkthrough. This bounded result does not qualify production credentials, Oracle area isolation or hosted GitHub controls.


## E.11 reproducibility experiment

The [E.11 walkthrough](../progress/E.11/sprint_E.11_increment_demo.md) describes the selected clean-source container execution slice and pinned-tool cache measurements. [Verification](../progress/E.11/sprint_E.11_tests.md) distinguishes real container observations from synthetic integrity checks. [Handover](../progress/E.11/sprint_E.11_handover.md) records successful technical second-operator execution and its explicit nested-runtime limits. This experiment does not change the SRS product acceptance requirements, qualify fresh-host APEX/SQLcl delivery or establish hosted pipeline controls. PLAN owns assignment/status; the E.11 design owns this bounded experiment.

E.11 is closed after verified technical second-operator reproduction; see [closure](../progress/E.11/sprint_E.11_handover.md#sprint-closure). This accepts the bounded experiment, including its explicit nested-runtime limits, rather than full product deployment readiness.


## E.12 compatible Foundation experiment

The [E.12 walkthrough](../progress/E.12/sprint_E.12_increment_demo.md) owns operating steps for the isolated compatible-language and interrupted catch-up experiment. Its [design](../progress/E.12/sprint_E.12_design.md) records mechanism choices and requirement evidence; its [tests](../progress/E.12/sprint_E.12_tests.md) distinguishes real Oracle results from unverified production behavior. BACKLOG and PLAN retain requirement and lifecycle authority. This prototype does not replace the application-wide maintenance policy or qualify a production toolchain upgrade.

### E.12 full-regression isolation

The unscoped integration runner selects the E.1 development/release/control cases through [the isolated fixture wrapper](../tests/legacy_regression.py). Its separate database container with its own FREEPDB1 preserves the current retained native UAT lineage while replaying the historical custom-controller profile on real Oracle/APEX/ORDS. Native profiles and fresh private inputs are temporary; the runtime binding and logical configuration hash are separately recorded. [The E.12 operator reference](../progress/E.12/user_manual.md#full-historical-regression-environment) owns prerequisites and scope; [the test record](../progress/E.12/sprint_E.12_tests.md) owns measured results and any unverified requirement. The corrected runner includes the final manifest record even without a trailing newline. This change neither reduces selected regression levels nor treats an archived candidate as a newly created hosted PR.


## E.13 Foundation bridge experiment

The [E.13 walkthrough](../progress/E.13/sprint_E.13_increment_demo.md) owns operating steps and the [design](../progress/E.13/sprint_E.13_design.md) owns the transactional bridge mechanism. [Verification](../progress/E.13/sprint_E.13_tests.md) and the [requirement checklist](../progress/E.13/sprint_E.13_remaining_work.md) record real Oracle outcomes, six passing gates and the lifecycle evidence. BACKLOG and PLAN retain acceptance and lifecycle authority. This isolated prototype does not qualify production rollout, caller discovery or E.14 component maintenance windows.


## E.14 component windows and architecture assessment

The [E.14 walkthrough](../progress/E.14/sprint_E.14_increment_demo.md) owns the separate-window laboratory journey; the [assessment](../progress/E.14/architecture_assessment.md) links accumulated risk evidence and proposes conditional Construction planning. The [checklist](../progress/E.14/sprint_E.14_remaining_work.md) distinguishes mandatory experiment criteria from implementation choices and unverified production behavior. Lifecycle Architecture acceptance remains a separate Product Owner decision.

## E.15 hosted validation

The [E.15 checklist](../progress/E.15/sprint_E.15_checklist.md) tracks PBI-083 acceptance, and the [draft walkthrough](../progress/E.15/sprint_E.15_increment_demo.md) explains the current hosted Oracle experiment and its limits. The corrected companion boundary verified real Oracle Testing, exact Review, ordinary protected merge and the assigned negative authority/freshness/cleanup cases. Lifecycle status is owned by PLAN and the closure record. This work does not change production requirements or qualify native SQLcl release delivery.

For E.15, new-code gates use `bash tests/run.sh --smoke --new-only progress/E.15/new_tests.manifest`, the corresponding `--unit` command and the corresponding `--integration` command. Regression uses unfiltered `bash tests/run.sh --smoke`, `--unit` and `--integration`. The [verification report](../progress/E.15/sprint_E.15_tests.md) records 1/2/1 new-code entries, 14/16/24 full-regression entries and the current timestamped logs. Additional actual companion GitHub/Oracle acceptance cases are linked from the checklist; the automatic Oracle preflight alone is not claimed to cover all controls. The full historical runner's source-stability and qualified-client checks remain enforced.
## E.16 verification entry points

The [E.16 test specification](../progress/E.16/sprint_E.16_design.md#test-specification)
selects new smoke/unit/integration checks with
`--new-only progress/E.16/new_tests.manifest`. Full regression retains all three
unfiltered suite levels. The new integration reader requires `E16_RUN_ID` to
identify the actual completed sprint workflow; it refuses a pending or failed
run. [Verification](../progress/E.16/sprint_E.16_tests.md) owns observed outcomes,
and [the checklist](../progress/E.16/sprint_E.16_checklist.md) owns acceptance coverage.

The [named-Actions correction](../progress/E.16/sprint_E.16_actions_refactor.md) reruns all six gates. Its integration reader additionally requires each named lifecycle/refusal/cleanup step to succeed and verifies the reviewed-input manifest digest. The source smoke check rejects restoration of lifecycle.py; unit checks exercise qualified build/metadata and native error-output refusal.

## E.17 independent-host reproduction

The [E.17 checklist](../progress/E.17/sprint_E.17_checklist.md) owns current acceptance observations; its [walkthrough](../progress/E.17/sprint_E.17_increment_demo.md) and [manual](../progress/E.17/user_manual.md) describe the clean-host experiment. Platform qualification passes in runs 45828709006 and 45831994665; final full regression passes 26/26 and is traced by the ledger. The hosted experiment consumes no prepared laboratory settings or credentials. The historical full integration suite retains its already approved separate owned regression fixture and prepared-host prerequisites; its use does not establish clean-host reproduction.

The test runner selects the new E.17 manifest for Phase A and the complete aggregate for Phase B. The hosted Oracle regression now accepts HOSTED_ORACLE_REPO; E.17 sets it to its own repository while retaining the same fresh-run, greeting, isolation and denied-publication assertions. Native provenance regression reads qualified immutable E.16 evidence. E.17's new integration reader requires real successful platform receipts and rechecks its actual reviewed-candidate/merge/refusal observations. Synthetic unit inputs establish reader rejection contracts only. See the [implementation record](../progress/E.17/sprint_E.17_implementation.md) for exact trial identities and [bug record](../progress/E.17/sprint_E.17_bugs.md) for observed native failures. [E.17 test results](../progress/E.17/sprint_E.17_tests.md) record exact commands, gate outcomes, terminal run identities and verification limits.

## E.18 pipeline capacity experiment

The [E.18 design](../progress/E.18/sprint_E.18_design.md) defines the measurement cells and test contracts; the [checklist](../progress/E.18/sprint_E.18_checklist.md) records acceptance. New tests use `progress/E.18/new_tests.manifest` with the existing smoke/unit/integration runner. Integration requires `E18_RUN_IDS` containing four qualified workflow run IDs and actual downloaded artifacts. Cold/warm receipts and all native validation must pass before a performance result is admitted. All six gates pass: new smoke/unit/integration 1/1 each; full smoke 17/17, unit 19/19 and integration 27/27. [Execution records](../progress/E.18/sprint_E.18_tests.md) distinguish fresh hosted/local tests, immutable receipt revalidation and synthetic contracts. Historical regression fixtures are separate from measured hosted jobs.

## E.19 JavaScript support checks

The [E.19 design](../progress/E.19/sprint_E.19_design.md) selects A1/A2/A3 through `progress/E.19/new_tests.manifest`. New smoke checks Node/Bash/workflow syntax and no Python references in native/acceptance qualification. Unit contracts exercise five guards with valid and refusing file evidence. Integration reads real successful action-matrix/native/timing runs using `E19_MATRIX_RUN`, `E19_NATIVE_RUN` and `E19_TIMING_RUN`; native receipts bind workflow/source/archive and target observations. This evidence reader is a development tool and does not add Python to guard runtimes. Full unfiltered smoke/unit/integration regression remains mandatory. The [test record](../progress/E.19/sprint_E.19_tests.md) owns actual run identities and outcomes; the [inventory](../progress/E.19/sprint_E.19_inventory.md) owns explicit application-test, telemetry and historical-controller dispositions.

## E.20 multiple feature staging

The [E.20 test specification](../progress/E.20/sprint_E.20_design.md#test-specification) selects smoke/unit/integration through `progress/E.20/new_tests.manifest`, then all three full unfiltered regression levels. `tests/multiple_staging.py` separates synthetic declaration/evidence contracts from live GitHub/Oracle source/run verification, native archive/stage byte checks and actual APEX browser receipts. The hosted per-feature tests execute exact native table migrations and matching UI-source checks; local actual browser observations independently establish APEX behavior. [Verification](../progress/E.20/sprint_E.20_tests.md) owns results and exact scope. The historical regression uses its separately qualified SQLcl 25.3 state; E.20 native project work uses metadata 25.4.1.0 and qualified build 25.4.1.022.0618.

## E.21 verification entry points

The [apxTest SRS](apx_test_SRS.md#delivery-checks-and-adoption) identifies planned native-result/coverage, module, option and evidence acceptance obligations. Their implementation must use this profile's deliberate validation design; roadmap scope is not a new executed gate or an automatic requirement to replay the historical aggregate.

The [E.21 test specification](../progress/E.21/sprint_E.21_design.md#test-specification) selects new smoke/unit/integration through progress/E.21/new_tests.manifest, then all three full unfiltered regression levels. [Verification](../progress/E.21/sprint_E.21_tests.md) owns actual outcomes and limits; [checklist](../progress/E.21/sprint_E.21_checklist.md) owns acceptance coverage.

The [E.21 correction specification](../progress/E.21/sprint_E.21_corrections.md#testing-strategy) adds hidden Git-index-edit contracts and real independent-source Oracle DDL challenges to the existing apxTest entry points. The existing integration entry invokes both the direct-install definition challenges and the actual selective/bulk/refusal matrix. Native packaged fresh/upgrade/repeat qualification runs in visible GitHub Actions steps and is recorded separately from local direct-install evidence. All six ordered gates remain mandatory.

The [E.21 recovery record](../progress/E.21/sprint_E.21_corrections.md#bounded-legacy-download-recovery-design) documents the measured slow Alpine CDN and finite transport-budget adjustment for the unchanged PBI-075 regression slice. Its archive pin, checksum, cold/warm sample counts, isolated workload and integrity assertions remain required. New timing receipts report the actual environment; historical E.11 measurements are preserved.

## Deliberate validation design

[PBI-092](../BACKLOG.md#pbi-092-shorten-sprint-validation-while-preserving-required-coverage)
and [local P15](../RUP_patch.md#p15-design-validation-for-coverage-and-feedback-cost)
require each sprint to audit groups, requirements/risks, source/shared-tool
dependencies, prerequisites, costs and overlap before construction. The design
justifies Test/Regression/scope and exact checks, then reconciles PLAN through
the sprint procedure. Historical full-suite selections remain historical;
they do not automatically bind every later sprint.

Use fast source/trust refusal before expensive setup, focused development
checks, and fresh affected final qualification. Partition new and existing
checks only when their complete required union is preserved and explicit.
Retain ordered mandatory gates and timestamped logs. Reuse verified pinned
inputs and owned/reset isolated environments; source, tool, trust, policy,
mapping or relevant environment changes repeat affected tests. Immutable
historical receipt readers do not establish new candidate behavior.

The [E.22 audit](../progress/E.22/sprint_E.22_regression_audit.md),
[design](../progress/E.22/sprint_E.22_design.md) and
[measurements](../progress/E.22/sprint_E.22_tests.md) distinguish source-derived
cost estimates from measured equal-workload savings. tests/run.sh validates
the entire manifest before fixtures or test shell code. Use --list with the
normal suite/manifest/component flags to inspect selection without execution.
No test result cache or pipeline orchestrator is introduced.

## E.24 native and source-evidence qualification

The complete executable apexlang component contains nine concrete shell functions. Its disjoint A/B partitions preserve the full union without repeating identical contract assertions: new_tests.manifest selects A2/A3, and existing_tests.manifest selects B1/B2/B3 through the runner's supported --new-only manifest filter. PLAN's Regression scope remains apexlang. [Design](../progress/E.24/sprint_E.24_design.md#accepted-narrow-prepared-source-qualification-and-complete-validation-scope) owns the dependency/cost/overlap audit and repeat triggers; [quality receipt](../progress/E.24/tests/quality-gates.json) owns exact ordered logs.

A2 runs six output-guard contracts, eight native-input contracts and nine prepared-context/refusal contracts. Five inherited guard cases stay with their new refusal boundary and are excluded from B2. B2 separately runs 43 existing active shared core/definition/version contracts. Contract-provider mocks and synthetic reports remain explicitly local unit evidence. B1 validates exact frozen controller/source/bundle bytes, workflow syntax, dependencies and actual SQLcl release/build. The retained bundle reconstructs the disposable approved controller, with committed npm lockfile; scratch is not a settings authority.

A3 invokes the existing CLI with genuine native GitHub/Sigstore enforcement against actual failed/corrected Oracle results and checks real workflow/PR Testing statuses. It also executes seven relevant native-source mutation refusals and README-only local reuse against the unchanged actual corrected report, preserving original run/time/bytes. The fresh corrected candidate passes sixteen actual native cases. Existing prepared-target ABI qualification adds no general installer, recorder, reuse-before-run mode or second verification authority.

B3 separately verifies every file in the exact native archive against its direct descendant native Git commit, all 23 native application files, independent committed-source definition/capture baselines, tool/target identity, cleanup and native upgrade/repeat preservation. A read-only post-repeat Oracle observation compares every expected retained key and request/audit field in twenty exact pairs and native DBMS_METADATA. The stronger exact-row assertion repeats B3 after final audit. Hosted/local receipts are bound to the named candidate and archive, not treated as a cache that can approve changed source.

Actual HTTP/native Chrome observations and twelve application captures have independent Oracle checks. The inherited destructive fixtures run only on fresh owned disposable targets before retention seed, never the retained demonstration target. Source, runner, policy, trust, dependency mapping or relevant environment changes repeat affected tests. E.25 owns broader story replay/mixed staging. No full historical aggregate, duplicate Oracle setup for overlapping assertions, synthetic provider acceptance or speedup claim is introduced. See the [walkthrough](../progress/E.24/sprint_E.24_increment_demo.md), [checklist](../progress/E.24/requirements-evidence.md) and [handover](../progress/E.24/sprint_E.24_handover.md).

## E.25 bounded replay and mixed-staging checks

[Accepted design](../progress/E.25/sprint_E.25_design.md#testing-strategy) owns the P15 cost/dependency/overlap audit and exact scope. The concrete apexlang_replay component has seven shell functions. Four new A3 integration consumers inspect genuine hosted cleanup fault/clean evidence, exact native mixed limitation, real selected stories/freshness, and usable handover/comparison. Existing B1 checks exact controller/workflow/shared-source and actual SQLcl compatibility, B2 runs all active core/definition/version/prepared/output contracts, and B3 independently checks actual final-candidate native archive/source/capture/definitions/retention/repeat. New and existing manifests are disjoint and their complete union equals the component.

The root runner executes A3 with progress/E.25/new_tests.manifest, then B1/B2/B3 with progress/E.25/existing_tests.manifest through --new-only. That supported option is exact manifest selection, including the named existing partition. PLAN declares Regression scope apexlang_replay. No new pure support function or unit acceptance layer is introduced for a native workflow condition or test-only evidence readers. Existing algorithm contracts run freshly; unchanged E.24 native-input observations retain their exact-source applicability.

[Execution record](../progress/E.25/sprint_E.25_tests.md), [comparison](../progress/E.25/comparison.md) and [handover](../progress/E.25/sprint_E.25_handover.md) identify actual outcomes. Passing native compilation or historical tests never attests the new candidate. Both required cleanup runs perform real fresh Oracle/APEX setup; an automatically triggered PR run is counted separately, not omitted to claim savings. Ordinary merge requires Testing and the integrated revision receives another complete native bulk run. Final upgrade/repeat compares the exact integrated archive and every expected field/key of twenty request/audit pairs plus the browser pair. Mixed-mode native failures satisfy only PBI-099/100's explicit limitation branch, with no accepted mixed release/protection claim. Source/trust/policy/mapping/environment changes rerun affected checks.

## E.27 partner transfer validation

The [E.27 team guide](foundation-partner-transfer-guide.md) documents independent SQL fixture baselines/releases and native Git transfers on main. The [accepted design](../progress/E.27/sprint_E.27_design.md) owns scope and the disjoint foundation_partner gate selection; [verification](../progress/E.27/sprint_E.27_tests.md) owns actual source-bound GitHub/Oracle evidence. This retains native technology responsibilities and laboratory proof boundaries. APEX migration and branch/PR promotion are later sprint work. E.27 handover/manual acceptance and [closure](../progress/E.27/sprint_E.27_closure.md) were explicitly authorized on 2026-12-07.

## E.28 receiving PR qualification

The [E.28 accepted design](../progress/E.28/sprint_E.28_design.md#testing-strategy) partitions component foundation_partner_pr into disjoint new and existing selectors. The [test record](../progress/E.28/sprint_E.28_tests.md) supplies executed A2/A3/B2/B3 commands, current candidate identities, Oracle cleanup and explicit synthetic-versus-live scope. Its [requirements checklist](../progress/E.28/sprint_E.28_requirements_evidence.md) keeps GUI, publication, gallery/archive and slide inspection separate from shell gate passes. No broader production deployment qualification follows from this SQL fixture experiment.

## E.29 bounded replay evidence

The local [E.29 plan](../PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app) selects none/none automated-suite fields for this experiment. [Design and explicit validation specification](../progress/E.29/sprint_E.29_design.md) retain mandatory native verification, receiving checks and real application/migration behavior; [test evidence](../progress/E.29/sprint_E.29_tests.md) distinguishes live Oracle/native observations, source regressions and unverified browser behavior. Fresh target829003 qualifies the corrected actual Foundation API/schema transition; earlier target829002 is characterization only. Finite overlap counts are observations rather than production availability guarantees. No automatic-suite pass or PBI completion is inferred from the profile.

## E.30 operational branch and release validation

PLAN E.30 selects none/none for stock generated shell suites. Its mandatory real experiments are defined in the [accepted test specification](../progress/E.30/sprint_E.30_design.md#test-specification) and mapped in the [requirement checklist](../progress/E.30/sprint_E.30_requirements_evidence.md). Hosted receiving fixture/native jobs qualify each promotion candidate; local `python3 sprint-work/E.30/run_fixture.py .local-apex/e30/foundation1 --line 1` and its foundation2/line2 counterpart run real Oracle assertions and owned-schema cleanup. Native SQLcl operations and prepared-target preservation use the complete explained SQL in the [operating reference](../progress/E.30/sprint_E.30_user_manual.md). Retained completed targets use read-only checks, never repeated one-time seeds.

`python3 progress/E.30/verify_documents.py` checks local artifact/image/evidence/navigation links and displayed SQL synchronization. `python3 progress/E.30/verify_publication.py` compares live reviewed resources byte for byte; native Chrome additionally verifies mode switching and navigation. The presentation finalizer checks package, geometry, font policy and editable bullets, while individual render/native-viewer inspection checks readability. [Tests](../progress/E.30/sprint_E.30_tests.md) states what each proves and what remains outside scope.

## Foundation Podman stack installer (E.31)

[FR-26](srs.md#fr-26--select-and-replace-local-oracleapex-stacks) / PBI-136 uses the focused `apex_lab` component and the exact sprint manifest. E.31 explicitly selects unit and integration testing with no regression runs. The [design](../progress/E.31/sprint_E.31_design.md) audits affected groups, source/pin/trust dependencies, costs, native target ownership and repeat triggers. Fast unit doubles establish selection, private-state handling, early refusal and routing; they never replace the real native acceptance scenario.

From the Git checkout root, select the unit gate before integration:

```bash
bash tests/run.sh --unit --new-only progress/E.31/new_tests.manifest
bash tests/run.sh --integration --new-only progress/E.31/new_tests.manifest
```

The integration scenario requires the disposable e31lab namespace in the explicit apex-cicd engine, private home state and available loopback ports. It installs actual Oracle/APEX/ORDS stacks, verifies native versions and passwords, exercises retained sentinels, selected/default/all cleanup, unrelated workload preservation and refusal/recovery. The document selector checks the local delivery set; actual UI/slide inspection is separately recorded and cannot be inferred from link/file checks. Timestamped final-candidate logs and verification limits belong to [E.31 test results](../progress/E.31/sprint_E.31_tests.md). Never run this destructive qualification against a retained teaching lab or treat a development checkpoint as final acceptance.

## Foundation macOS tool setup and readiness (E.32)

The [design](../progress/E.32/sprint_E.32_design.md#testing-strategy) selects only focused new unit/integration acceptance through the foundation_readiness component and [new manifest](../progress/E.32/new_tests.manifest). PLAN explicitly excludes regression; no historical installer/lesson replay is added. A2 validates selection/trust/build/report contracts using doubles. A3 separately runs actual native macOS setup, GitHub/Git permissions and transport, selected-source clients, Oracle/APEX/ORDS, refusal/recovery and unchanged workload observations; its delivery selector also requires real visual/print/gallery/archive receipts. Static links or a receipt file alone never prove UI behavior. [Results](../progress/E.32/sprint_E.32_tests.md) owns actual source identities and verification limits.

```bash
bash tests/run.sh --unit --new-only progress/E.32/new_tests.manifest
bash tests/run.sh --integration --new-only progress/E.32/new_tests.manifest
```

Native acceptance uses private per-run home configuration, an existing identified owned Foundation stack and the explicit E.32 companion repository. Native source/tool/target/authority changes repeat affected qualification. Browser access is a separate dependency; unavailable visual checks remain pending rather than silently passing.
