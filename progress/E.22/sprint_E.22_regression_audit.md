# E.22 pre-implementation regression audit

Authority: [PBI-092](../../BACKLOG.md#pbi-092-shorten-sprint-validation-while-preserving-required-coverage), [PLAN](../../PLAN.md#sprint-e22---validate-efficient-traceable-sprint-testing) and [test profile](../../docs/test-profile.md). This audit precedes implementation. [Design](sprint_E.22_design.md) owns the selected component and repeat rules. [Complete registered-entry inventory](tests/regression-inventory.json) retains each registry, source digest, requirement/risk, prerequisite, relative cost and disposition.

## Existing groups and dependencies

### platform

PBI-051/053 runtime readiness and NFR-5; E.12 isolation. Dependencies/prerequisites: GitHub variables, ORDS; source subcheck offline. Cost class: seconds/network. Disposition: Only e12 source parser is affected by runner glue; live platform unchanged.

### greeting

PBI-051 composition/history. Dependencies/prerequisites: prepared dedicated Oracle lab-dev-c, SQLcl 25.3. Cost class: seconds/native. Disposition: Unchanged legacy application assertions; exclude.

### pipeline

PBI-053/058 native lifecycle; PBI-088 staging. Dependencies/prerequisites: offline actionlint/jq plus retained E.3/E.4/E.20 and GitHub native receipts. Cost class: seconds to minutes. Disposition: No pipeline/lifecycle source changes; exclude historical qualification readers.

### backend

PBI-063 backend CRUD/API. Dependencies/prerequisites: Oracle, utPLSQL, APEX; new disposable fixtures. Cost class: seconds/unit to minutes/native. Disposition: E.5 assertions are retained through current apxTest native fixtures; historical backend harness unchanged.

### contracts

PBI-065/077 secure backend contracts, transactions/context. Dependencies/prerequisites: Oracle/APEX, session fixtures. Cost class: seconds/unit to minutes/native. Disposition: Current E.6 nine-test inventory and refusal matrix retained; historical harness unchanged.

### candidate

PBI-066 candidate source identity and trust. Dependencies/prerequisites: offline contracts or owned Oracle candidate area. Cost class: seconds/unit to minutes/native. Disposition: Legacy custom controller unchanged; current apxTest own identity/trust contracts retained.

### review

PBI-067 exact-review freshness/merge. Dependencies/prerequisites: local service/Git fixtures, Oracle for candidate. Cost class: seconds to minutes. Disposition: Legacy review service/controller unchanged; exclude.

### execution

PBI-072/073/074 isolated execution. Dependencies/prerequisites: Podman, digest-pinned images; rootless runtime. Cost class: seconds to minutes. Disposition: Execution engine unchanged; exclude.

### reproducibility

PBI-075/076 reproducible cold/warm delivery. Dependencies/prerequisites: Podman, pinned Alpine download, isolated runtime. Cost class: seconds to minutes/network. Disposition: No runtime/cache implementation change; do not infer savings here.

### foundation

PBI-079/080 compatible/bridge/windows. Dependencies/prerequisites: Oracle isolated schemas, PL/SQL. Cost class: seconds/unit to minutes/native. Disposition: No Foundation algorithm/source change; exclude.

### runner

PBI-092 runner final-line/stdin and private SQL binding. Dependencies/prerequisites: offline Python/Bash and installed qualified path. Cost class: seconds. Disposition: Retain existing edge contracts; add whole-manifest refusal tests.

### regression_boundary

PBI-092 historical fixture ownership/private input isolation. Dependencies/prerequisites: offline Python. Cost class: seconds. Disposition: Retain private-boundary contracts; fixture execution source unchanged.

### hosted

PBI-083 hosted identity/cleanup. Dependencies/prerequisites: offline fixtures or retained GitHub/Oracle run and gh. Cost class: seconds/network. Disposition: Historical custom controller unchanged; exclude immutable old receipt reread.

### native_provenance

PBI-084 native SQLcl provenance. Dependencies/prerequisites: actionlint; offline or actual retained GitHub receipts. Cost class: seconds/network. Disposition: Current shared emitter qualifies native fresh/upgrade/repeat in E.22 instead.

### clean_host

PBI-085 fresh-host reproduction. Dependencies/prerequisites: retained E.17 artifacts/GitHub. Cost class: seconds/network. Disposition: No host provisioning changes; exclude immutable old evidence reader.

### pipeline_capacity

PBI-086 capacity/cold-warm measurements. Dependencies/prerequisites: retained E.18 four hosted run IDs/artifacts. Cost class: seconds/network. Disposition: No capacity/cache behavior change; historical metrics are not current performance proof.

### javascript_actions

PBI-087 JS native support guards. Dependencies/prerequisites: Node/actionlint/retained E.19 run IDs. Cost class: seconds/network. Disposition: No shared E.19 guard changes; current action/verifier contracts retained.

### apxtest

PBI-089/090 committed identity, selection, inventory, trust, DDL, cleanup. Dependencies/prerequisites: Node dependencies; actual Oracle/APEX/utPLSQL; hosted receipts for old reader. Cost class: seconds/contracts to minutes/native. Disposition: Retain all current core/definitions and actual Oracle matrix; E.21 hosted reader stays historical; fresh E.22 hosted native qualification.

## Overlap and cost evidence

The aggregate registers 72 checks. Multiple component manifests reference the same check; those are alternate selection views, not redundant executions by themselves. Do not remove those memberships. The actual redundancy targeted here is repeating the same full current contract suite in new-code and regression phases. The three-pair benchmark will compare the repeated baseline against disjoint new/existing partitions with the same unique test IDs. It measures actual process startup/test time, not an assumed historical integration speedup.

tests/run.sh currently reads and executes a manifest line by line. Invalid later records can be found after earlier test/fixture side effects. Integration selecting development/release/controls enters legacy_regression.py before whole-manifest validation. That wrapper already batches one isolated setup for its selected cases: no claim is made that it presently sets up once per case. Its ownership lock, qualified 25.3 build check, temporary private credentials, cleanup and before/after source hashes remain required and unchanged. A whole-manifest preflight is the narrow gap; no new fixture cache is justified.

Shared dependencies: test-runner grammar/dispatch affect all test entry points; validate every manifest plus runner edge/fake-fixture forwarding contracts. apxTest core/CLI/evidence affect current E.5/E.6 selection, action verification and prepared/native runs: retain all current source/trust/definition contracts, actual direct Oracle matrix and fresh packaged qualification. Historical Python controllers, Foundation bridges, host provisioning and capacity algorithms are unchanged; their full live suites are not acceptance requirements for this bounded change. Re-reading immutable successful runs from E.15–E.20 would not establish new E.22 behavior. Unknown future shared dependency changes require revisiting this disposition.

Costs above are qualitative estimates from source operations and prior [E.21 actual gate logs](../E.21/sprint_E.21_tests.md), not newly measured per-case times. The benchmark supplies current quantitative measurements. Selection savings and duplicate-removal savings must be reported separately: only the latter compares equal workloads.

## Evidence and environment reuse

No prior result becomes evidence for a new candidate. Reuse verified dependencies/downloads and unchanged native framework installation only. Fresh random isolated schema names and cleanup/source stability checks apply to every Oracle run. Full historical aggregate remains available through the unscoped runner; no accepted historical criterion is rewritten or deleted. New policy requires a deliberate audit each sprint rather than a blanket exemption.

## Optional and legacy registry refinement

The initial inventory already retained every entry and source digest. These annotations refine optional manifest groups without changing their original identities.

### apex_identity

PBI-051/053 APEX import identity and unchanged-target refusal. Prerequisites: real disposable Oracle/APEX, qualified SQLcl, native export. Cost class: minutes. Disposition: No identity/import helper change; current packaged qualification covers affected tool emitter only.

### controls

PBI-051 compatibility/drift rejection. Prerequisites: owned legacy Oracle fixture, native SQLcl 25.3 and synthetic release archives. Cost class: minutes. Disposition: Unchanged legacy controller; full replay remains available.

### development

PBI-051 single-author ownership and assembly. Prerequisites: owned legacy Oracle/APEX/ORDS fixture, private ephemeral inputs. Cost class: minutes plus fixture preparation. Disposition: Unchanged application/controller; no claimed fixture reuse.

### release

PBI-051/053 complete release, additive upgrade and patch. Prerequisites: owned Oracle/APEX/ORDS fixture, qualified 25.3 legacy Git state. Cost class: minutes plus fixture preparation. Disposition: Unchanged legacy release code; affected current native tool qualified in E.22.

### release_validation

PBI-064 release qualification and failure/staleness integrity. Prerequisites: offline contracts or disposable Oracle release lab. Cost class: seconds/contracts to minutes/native. Disposition: No release-validation engine change; exclude.

### drift_review

PBI-057/079 read-only drift classification. Prerequisites: offline captured source/review fixtures. Cost class: seconds. Disposition: Unchanged drift engine; exclude.

### lifecycle

PBI-051 isolated inventory, onboarding, environment/cleanup boundaries. Prerequisites: offline Python fixture contracts. Cost class: seconds. Disposition: No lifecycle policy or credential store change; private-regression boundary retained separately.

### protection_outcome

PBI-051/058 compatible/drift-specific diagnosis. Prerequisites: offline captured output, no Oracle calls. Cost class: seconds. Disposition: No protection diagnostics change; exclude.

### recovery_artifact

PBI-052/064 immutable repair artifact integrity. Prerequisites: offline archive fixtures. Cost class: seconds. Disposition: No repair artifact implementation change; exclude.

### review_fixes

E.1 review BUG2–7 provenance/release/config protections. Prerequisites: offline fixture contracts. Cost class: seconds. Disposition: No legacy controller/config changes; exclude.

### verification_loop

PBI-060 explicit expected drift and repeat validation loop. Prerequisites: offline shell or environment-specific loop prerequisites in linked source. Cost class: seconds to minutes. Disposition: No verification-loop code change; exclude.
