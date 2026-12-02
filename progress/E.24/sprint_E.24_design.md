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
