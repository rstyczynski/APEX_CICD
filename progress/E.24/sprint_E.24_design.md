# E.24 qualification design

Status: Accepted for feasibility investigation in YOLO mode; product implementation remains conditional on verified native compatibility and the scoped prerequisite disposition.

[Setup](sprint_E.24_setup.md) establishes scope and actors. [Checklist](requirements-evidence.md) owns requirement coverage; [test record](sprint_E.24_tests.md) owns observed results. Existing native technology responsibilities remain binding.

## Native processing and fidelity

First establish pinned SQLcl/APEX availability, exact versions and compiler interface. Preserve the current production metadata and historical tags. Inspect native PROJECT init/config output in a separate Git repository using the new selected version, never edit an old state's version to bypass its compatibility check. A compatible native lifecycle with attributable artifacts must precede claims of APEXlang support. Use a disposable separate database/PDB if available; do not upgrade retained APEX 24.2 merely to get a new compiler. Pin downloaded bytes/checksums; installation does not itself qualify them.

Select the existing laboratory application source and business assertions. Inventory real definitions/assets/dependencies before accepting its baseline. Capture baseline and changes natively, inspect .apex metadata, source and archive contents, reconstruct with independent private target mapping, compare IDs/assets and behavior, then test deletion and clean repeat capture. Where source uses translations/plugins/subscriptions include them; absence must be observed and recorded. Preserve negative dependency/mapping/version evidence before repair.

## Test selection and evidence

Reuse E.22 core selection, snapshot and verifier. First inspect whether the Proposed exported-source/reuse prerequisites actually exist (they currently do not). Ask only for the PLAN-required scope disposition. Do not silently assign whole PBIs. If authorized, minimally extend reviewed policy/input loading while keeping the same shared verifier, independent database-definition check and native utPLSQL execution. No new test or evidence authority. Native source format must drive actual tests; adding unused .apx files to a fixture is insufficient.

### Testing Strategy

The existing Test: unit, integration and Regression: smoke, unit, integration remain the intended qualification levels. Exact executable scope is deferred until native feasibility and changed files are known; no invented manifest, no default historical aggregate and no false green gate. Before construction reconcile PLAN with exact scope via rup-sprint and complete the P15 audit. The preliminary dependency/cost audit follows.

Unit: affected source selection, content/path/mode freshness, policy trust, independent definitions and existing shared verifier contracts. These are fast local Node contracts (estimated seconds), not Oracle behavior. New cases cover native relevant edit/add/delete/shared selection, stale input and unrelated evidence reuse. They require the actual representation/policy and are not skeletonized against invented source syntax.

Integration: real compatible native capture-to-deploy and fidelity mutations; real failing/corrected native utPLSQL via CLI and authenticated current PR verifier. Estimate minutes per Oracle suite and tens of minutes for fresh database/APEX setup; no measurement/savings claim yet. Share native lifecycle observations across R97/R98 and Oracle executions across R101 assertions when exact candidate/inputs match. Different candidate, tools, policy, trust, dependency or mapping requires fresh affected evidence.

Smoke regression: existing source/syntax plus actual tool/project match before any lifecycle mutation. Unit regression: unchanged E.22 selection/verifier trust and definitions contracts. Integration regression: native archive provenance, installed identity, retained data and complete candidate gates on the new accepted source. Exclude unchanged historical migration/platform/domain replays only after confirming shared dependency impact; historical passes never attest a new candidate. Reuse immutable inputs only after hash checks; own/reset/clean each disposable target.

## Test Specification

UT-1: native source policy selection for edit/add/delete/shared and unrelated changes; fresh snapshots compare paths/modes/contents and reject hidden dirty inputs. UT-2: shared verifier rejects stale/forged/partial/unauthenticated evidence and permits only existing scoped reuse semantics. Target existing core test domain after prerequisite decision; not yet implemented.

IT-1: complete native lifecycle and round trip with real app, assets, mappings, mutations/repeat and refusal cases, tracing R97-1/2 and R98-1/2. IT-2: failing/corrected actual Oracle, CLI and existing PR verifier with fresh complete candidate evidence and cleanup, tracing R101-1/2. Native compiler pass alone never satisfies IT-2.

No product test skeletons, new_tests.manifest or component are claimed created during feasibility investigation. Unavailable native functionality will be reported under P1.4 before implementing any substitute; independent work and evidence preparation continue.

## Feasibility refinements — native observations

The generated setting is apex.apexlang=true. Native stage stores .apx/MMD/assets in dist/releases/apex and a generated runApexScript invokes `apex import` during deployment; the archive therefore requires the compatible target-time SQLcl/APEX compiler path. It does not contain a precompiled classic app as a substitute. Stage/verify on a simple branch succeeds; the slash-branch verification defect is retained. The native output adapter now reuses the E.19 output guard rather than maintain another error authority.

The baseline is the actual E.6 application imported into E24_OWNER/E24_APP with intended app ID 812103, alias E24-QUALIFY and pages 0/1/9999, alongside E.5/E.6 packages. Native inventory finds five binary icons, no translations and seven THEME$ template components supplied by subscribed/base Universal Theme 24.2. The earlier query label CUSTOM_PLUGINS was imprecise: the returned names establish theme components, not seven independently authored custom plug-ins. Preserve their applicable definitions and report unsupported cases separately. Intended deployment identities are the explicit application/page/item names and target workspace/schema/alias mappings required by SRS; numeric internal component IDs are additionally recorded to expose churn, without inventing a requirement that every internal generated ID remain unchanged across intentionally remapped workspaces.

The target fixture is E24_TARGET/E24_TARGET_APP in the same isolated E24PDB. Application IDs are instance-wide, so the baseline author application is removed only after its source, identity and actual browser/database baseline are frozen. Source business rows remain intact. A deliberate conflicting-workspace deployment precedes that removal and is rejected by the existing output guard; native ledger erroneously reports the app changeset EXECUTED. Reset only this disposable target workspace through APEX_INSTANCE_ADMIN, then perform a fresh unambiguous native deployment. No custom ledger repair or failed-release recovery pass is permitted. If a retained-target recovery requirement depends on this behavior, report it as unqualified rather than substitute reset for recovery.

The original app's baseline browser run submitted PL / E24-BASELINE-UI / APEXlang baseline and visibly succeeded; duplicate submission visibly refused ORA-20403. Independent SQL assertions prove exactly one matching request/audit pair with Hello APEXlang baseline and E24_USER. Five real viewport crops support that baseline, not a reconstruction claim. [Gallery](screenshots/index.html) and [capture index](screenshots/index.md) preserve chronology and limits.

## P15 native workflow pre-execution audit

The independent PBI-097 native workflow qualifies the same pinned SQLcl/APEX on an actual GitHub-hosted Linux/AMD64 database. Each download, native install, version check, PROJECT verify/package/deploy/repeat and native behavioral test appears in its own Actions step. No helper wraps the pipeline. The E.19 output guard is reused with the UT-3 native APEXlang diagnostic additions described below; SQLcl release/build checks are explicit before processing. Credentials/profiles/mappings are transient in RUNNER_TEMP and removed in always cleanup. The disposable database uses the exact E.22 image digest, fresh ownership and reset; no local-host state/credential file enters jobs.

Coverage is native current-candidate package provenance, compatible compiler/import, explicit target mapping, fifteen real native utPLSQL assertions, complete inventory, retained request/audit fields, cleanup and identical archive repeat. The workflow consumes the already frozen native release; local records establish actual export/stage/release, and hosted execution repeats verify/package/deploy with the same build. It does not claim an authenticated apxTest PR gate, source-reuse execution, a full classic replay, or E.25 mixed staging. Those are not replaced by this native test workflow. R101's broader prerequisite disposition remains pending.

Estimated cost is 10–20 minutes for a fresh hosted Oracle/APEX setup plus native tests; no savings or controlled paired benchmark is claimed. Reuse only checksum-pinned downloads/action/image revisions and committed source. Each new workflow/product/tool candidate gets a fresh run, actual source SHA, logs, native artifact hash, target identity, native test counts and cleanup. Source or mapping changes repeat affected native checks; documentation-only edits may cite a named earlier candidate without claiming a fresh run. The job deliberately excludes unchanged historical domain/platform migration replays and fixture-based apxTest matrices, which cannot attest the new .apx candidate. Existing shared output/trust/selection unit contracts remain useful focused regression; full sprint gate reconciliation and PBI-101 qualification cannot be declared complete while its exact prerequisite scope is unresolved.

Before execution, syntax-check this workflow, preserve setup/design/test records and run the existing native-output contract tests. These are development/preflight checks, not a claim that the sprint's pending A2/A3/B1/B2/B3 gates pass. This is a bounded native experiment under P1, with no production adoption or broader PBI assignment implied.

## Native-output Test Architect fold-in

UT-3 is a newly discovered PBI-097 native-refusal boundary: actual dirty-source/partial APEXlang export, generic failed APEXlang export, APEXlang Import Errors, and native config-print failure must produce nonzero refusal even when SQLcl returns zero. The test is added to the reused guard's contract suite and run red first (Missing expected exception), then green after narrowly extending its existing output branch. All five inherited guard contracts also run, for six passing contract tests. Target: support/checks.test.cjs in the companion repo; root runner function tests/unit/test_apexlang.sh:test_apexlang_output_contracts. The current native-output helper and Actions workflow both call this same updated guard. Other guard modes retain their historical 25.4.1 test fixtures and are not used to approve the 26.3.2 toolchain; actual 26.3.2 metadata/build checks remain explicit in workflow and invocation preflight.

The native-source smoke checks Node/Python syntax and actionlint. These exact new increment tests are registered in new_tests.manifest; it is explicitly not a claim that the pending PBI-101 test specification is implemented or covered. Native hosted and local lifecycle experiments are listed separately in the test record. Full sprint A/B qualification remains contingent on all accepted criteria, including actual CLI/PR propagation and UI handover, irrespective of individual increment test passes.

## Sprint-scoped native increments

PBI-097.1 (parent PBI-097): preserve one native-output authority and reject actual APEXlang partial-export/import failure diagnostics that return zero. Acceptance: original native failures retained, one new red/green refusal contract plus five inherited guard contracts pass, syntax checks pass, and the same guard is used by local and hosted invocations. No dependency. This bounded supporting-check increment does not complete the parent toolchain qualification.

PBI-097.2 (parent PBI-097): qualify native capture/stage/verify/release/package/deploy and actual toolchain pins on local and GitHub-hosted environments, with source/archive attribution and refused incompatible/ambiguous inputs. Acceptance is R97-1/2 and applicable current-candidate native workflow evidence. Depends on PBI-097.1; hosted current guard/controller qualification remains pending until its actual run succeeds.
