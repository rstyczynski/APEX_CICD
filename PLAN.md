# Sprint Plan

## Completed preliminary work

The Product Owner confirmed on 2026-10-16 that the existing local Oracle APEX
setup is completed initial work. The baseline includes the Podman environment,
Oracle Database/APEX/ORDS installation, lifecycle and verification scripts,
and the [deployment runbook](docs/deploy.md). Its verification record documents
database and HTTP access, administrator login, and a full VM stop/restart.
This work predates Sprint 0; it is not a retrospectively executed RUP sprint.

Treat this as completed preliminary work available for potential reuse.
Future work will assess suitability for the chosen CI/CD approach and
validate current runtime behavior as needed. Historical checks remain
historical evidence; this entry does not claim a fresh execution or completion
of the Hello World application or its CI/CD pipeline.

The supplied [Oracle APEX lifecycle PDF](refs/apex-lifecycle-management-v3.pdf)
is preserved as an external reference for the research.

## Planning decisions

The Product Owner accepted the vision, roadmap, and next-sprint proposal on
2026-10-16 and explicitly requested Sprint 0 closure. The mapping is now
Sprint 1 → I.1 and Sprint 2 → E.1, following the local phase-based ID policy.
Sprint 0 keeps its original identifier. I.1 was activated and later explicitly closed with all material accepted by the Product Owner on 2026-10-16. E.1 activation is authorized following I.1 closure.
See the [Sprint 0 handover](progress/sprint_0/sprint_0_handover.md) for outcomes,
review evidence, and the next-session prompt.

## Laboratory validation planning — 2026-11-25

By Product Owner direction, E.x remains RUP Elaboration: experiments validate
or disprove architectural ideas, while production completion belongs to later
C.n Construction iterations. Following the Product Owner’s refinement, related
experiments are grouped into ten capability-focused sprints, E.5–E.14. The
previous 24-entry proposal was unstarted and is replaced, with all 28 PBI
assignments and their acceptance criteria retained. Backlog granularity does
not determine sprint granularity: each sprint delivers one coherent capability
demonstration with its related positive and failure scenarios.

The [validation programme](docs/validation-programme.md) owns questions, traceability
and dependencies. This plan owns assignments and lifecycle states; the
[backlog](BACKLOG.md) owns criteria and the [board](PROGRESS_BOARD.md) owns
execution tracking. E.4 was accepted and closed on 2026-11-25.
At that planning decision, future sprints were Planned and managed; subsequent
mode and lifecycle decisions are recorded in the individual sprint entries.

PBI-048 now belongs to E.12, PBI-049 to E.13 and PBI-050 to E.14. Catch-up and
bridge experiments are grouped with the compatible and breaking transitions
respectively. The original Foundation scope remains retained as input; its old
combined E.5 assignment is historical. No existing criterion is weakened.

Refine exact scenarios and test/regression commands at activation, keeping
experiments bounded around the shared greeting journey. Reproducible negative
findings inform design decisions; failed mandatory checks do not become passes.
The order can change when evidence justifies it, and the final planned sprint
does not guarantee Construction readiness. No calendar duration is assumed.

## Integrated validation planning — 2026-11-26

By explicit Product Owner direction, E.15–E.18 are scheduled as Planned in
YOLO mode, assigning PBI-083–PBI-086 respectively. These Elaboration iterations
validate the combined hosted Oracle journey, native release provenance,
complete clean-host reproduction and measured pipeline capacity, reusing the
completed experiments. E.16 builds on E.15, E.17 reproduces their combined
path, and E.18 measures that reproducible baseline. Both new-code tests and
regression require smoke, unit and integration levels; exact scenarios and
commands are refined during sprint preparation.

The [backlog](BACKLOG.md#pbi-083-validate-integrated-github-and-oracle-execution)
owns acceptance criteria and the explicit temporary-repository authorization;
the [progress board](PROGRESS_BOARD.md) records Planned rows for these
assignments. The authorized repository names resolve to APEX_CICD_E.15,
APEX_CICD_E.16, APEX_CICD_E.17 and APEX_CICD_E.18 respectively. Scheduling
does not activate a sprint or accept the Lifecycle Architecture milestone.
Merge queues remain a conditional, unselected option.

## Sprint 0 - Vision and initial plan

Status: Done
Mode: managed
Test: none
Regression: none

Backlog Items:

* PBI-001. Establish the product vision
* PBI-002. Derive the initial project plan from the vision

## Sprint I.1 - APEX CI/CD research and Inception baseline

Status: Done
Mode: managed
Test: none
Regression: none

Research credible APEX and database CI/CD alternatives against the accepted
vision and supplied external reference. Assess the preliminary Podman setup
for potential reuse. Define the Hello/World behavior, system boundary,
stakeholders, use cases, requirements, priorities, release scope and risks;
then materialize the SRS, candidate architecture and exact test-profile
commands. Review this coherent baseline before proposing executable work.
This iteration changes documents and decisions, not application code.

The Product Owner accepted the revised baseline with the presentation wording
correction and explicitly closed I.1 with all material accepted on 2026-10-16.
See its handover and review results for actual evidence and remaining limits.

Backlog Items:

* PBI-003. Define system view and stakeholders
* PBI-004. Define actors, use cases, and success criteria
* PBI-005. Materialize the Software Requirements Specification
* PBI-006. Establish and prioritize the Product Backlog
* PBI-007. Define the initial release scope
* PBI-008. Identify constraints, assumptions, and major risks
* PBI-009. Materialize the candidate architecture
* PBI-010. Review the Inception baseline for consistency and viability

## Sprint E.1 - Validate the local APEX delivery path

Status: Done
Mode: managed
Test: smoke, unit, integration
Regression: smoke, unit, integration

Activated on 2026-10-16 under the Product Owner's explicit authorization
after I.1 closure. The Product Owner explicitly closed E.1 on 2026-10-18.
The delivered A–I prototype, correction evidence and handover conclude this
iteration; remaining proofs and deferred concerns are tracked in PBI-018–035.
Closure does not assert that the original full validation contract passed or
that Lifecycle Architecture/production readiness is accepted. No next sprint
is activated. See the [closure handover](progress/E.1/sprint_E.1_handover.md#sprint-closure).

This provisional Elaboration iteration uses a minimal Hello/World architectural
prototype to validate the highest-risk technical assumptions and use cases,
refine requirements, stabilize the architecture baseline, assess the
Lifecycle Architecture milestone, and create the Construction plan. I.1 may retain, refine, split, reorder, or replace it; before
prototype construction, iteration setup/design refines the prototype PBI into
independently reviewable `PBI-XX.YY` sub-PBIs from the accepted candidate
architecture without inventing work during Inception.

Backlog Items:

* PBI-011. Build an executable architectural prototype
* PBI-012. Validate critical technical assumptions and use cases
* PBI-013. Refine use cases and supplementary requirements
* PBI-014. Stabilize the architecture baseline
* PBI-015. Assess the Lifecycle Architecture milestone
* PBI-016. Create the Construction plan

## Sprint E.2 - Assess E.1 against Oracle lifecycle guidance

Status: Done
Mode: managed
Test: none
Regression: none

On 2026-10-19 the Product Owner refined E.2 to gap analysis of the existing
E.1 technology against the supplied Oracle APEX lifecycle paper, with focused
exercises where needed and a reproducible walkthrough. Establish evidenced
gaps, blockers, proposed backlog items and a roadmap toward Oracle-recommended
delivery; assess policy conflicts without assuming they are product limitations.
The [E.2 scope record](progress/E.2/sprint_E.2_proposedchanges.md) defines the
analysis and handover contract. Complex Foundation upgrades move to E.5 after
the technology/toolchain is stabilized. The earlier renumbering of the native
and Git-based exercises to E.3/E.4 remains in effect. Activated on 2026-10-19
by explicit Product Owner request in managed mode. The
[setup](progress/E.2/sprint_E.2_setup.md) records the execution contract. The
separate [analysis](progress/E.2/sprint_E.2_analysis.md) establishes the findings
and evidence questions before exercise selection. The Product Owner approved
analysis on 2026-10-19 after external review. The revised
[exercise design](progress/E.2/sprint_E.2_design.md) and verification plan are
Accepted by the Product Owner on 2026-10-19; construction is authorized.
By Product Owner direction, E.2 uses experiment-based verification without
separate automated/regression suites for disposable helpers. Expected/actual
exercise outcomes and the reproducible live handover remain required.

The Product Owner accepted the assessment and handover and authorized closure on
2026-11-03. PBI-051 and its four sprint-scoped children are complete as assessment
outcomes. Native verification, identity, protection and reviewed-repair limits
remain explicit follow-up, not production-readiness claims. E.3 remains Planned.
See the [final assessment](progress/E.2/sprint_E.2_assessment.md) and
[accepted handover](progress/E.2/sprint_E.2_handover.md).

Backlog Items:

* PBI-051. Assess the E.1 delivery approach against Oracle lifecycle guidance

## Sprint E.3 - Prototype the Git-based development pipeline

Status: Done
Mode: managed
Test: smoke, integration
Regression: smoke

Reopened on 2026-11-05 by explicit Product Owner direction for PBI-058.
The supplied Oracle APEX lifecycle paper is the authoritative E.3 lifecycle
reference. Correct native release preparation, revalidate the resulting
artifacts, revise the final gap assessment and add the supplied draw.io model
to the handover presentation. The Product Owner directed implementation through
completion without further approval pauses. Earlier acceptance below is
historical and does not accept this correction.
The PBI-058 correction is implemented and locally tested for the supported
upgrade/repeat path; fresh-host limitations are explicit. The Product Owner accepted and closed E.3 on 2026-11-09. See the [correction record](progress/E.3/sprint_E.3_release_correction.md).

On 2026-11-05 the Product Owner previously accepted LC-1, the mapping of the delivered
native APEX/SQLcl and GitHub journey to the Oracle APEX lifecycle paper.
The [accepted mapping and gap dispositions](progress/E.3/sprint_E.3_pipeline_scope.md#lc-1--oracle-apex-lifecycle-alignment-validation-historical)
replace the earlier separate-report acceptance requirement. Remaining
capabilities are tracked in the backlog, including new PBI-056 and PBI-057;
these items are not assigned to E.3.

On 2026-11-03 the Product Owner narrowed E.3 to a simple Elaboration
architecture prototype. Demonstrate one Working Copy change captured in Git,
a developer manually opening a PR, accepted integration and a deployer
manually triggering the release workflow. Keep PR validation separate from
deployment. Analysis/design considers selective future release automation
without implementing automatic deployment for every PR. The
[E.3 preparation](progress/E.3/sprint_E.3_pipeline_scope.md) owns the bounded
journey, design questions, evidence and deferrals. Exact focused checks are
selected during analysis/design; comprehensive delivery suites are deferred.
Activated on 2026-11-03 by explicit Product Owner request to prepare the design.
The Product Owner approved implementation through technical handover on
2026-11-03 without further questions. Prototype implementation, required gates
and browser verification are complete. The Product Owner's subsequent native-only
correction is implemented and freshly verified; see the
[native correction record](progress/E.3/sprint_E.3_native_correction.md).
The later [GitHub configuration correction](progress/E.3/sprint_E.3_github_configuration.md)
removes retained local settings and provides the requested versioned local lab
runner launcher; its release/qualification and required gates passed.
The Product Owner accepted the delivered prototype and explicitly authorized
E.3 closure on 2026-11-05. PBI-053 and its three children are Done. See the
[setup and analysis](progress/E.3/sprint_E.3_setup.md) and
[accepted design and test specification](progress/E.3/sprint_E.3_design.md),
[executed walkthrough](progress/E.3/sprint_E.3_increment_demo.md) and
[handover](progress/E.3/sprint_E.3_handover.md).

The former 15 assigned items return to the unscheduled backlog with their
acceptance criteria unchanged. PBI-053 owns the independently reviewable
prototype; partial reuse of broader capabilities does not complete their PBIs.
Complete those items in Construction or schedule focused later Elaboration
proofs when an identified risk warrants them. No Construction sprint is
created by this refinement. E.2 was accepted and closed on 2026-11-03; E.3 activation was explicitly requested separately.

Backlog Items:

* PBI-053. Prove a simple Git-based development-to-release journey
* PBI-058. Fix E.3 omission of native SQLcl project release


On 2026-11-09 the Product Owner explicitly accepted and closed the reopened
E.3 correction and authorized E.4 activation. Acceptance preserves the
recorded fresh-install, remote-execution and production-readiness limits.

## Sprint E.4 - Validate multi-developer native release integration

Status: Done
Mode: managed
Test: smoke, integration
Regression: smoke

Activated by the Product Owner on 2026-11-09 following explicit E.3 acceptance
and closure. Validate three independently staged developer contributions, select
A/C for one native SQLcl release while preserving B, and safely synchronize central
APEX development with accepted Git source. Remain within APEX/SQLcl and GitHub native capabilities, with bounded
Elaboration experiments rather than completion of the delivery product.
The Product Owner approved the parallel design and authorized implementation through
handover preparation, followed by a new dedicated Astra handover review. The Product Owner accepted the delivered experiment and documentation and
explicitly directed closure on 2026-11-25. See the
[closure decision](progress/E.4/sprint_E.4_handover.md#sprint-closure--2026-11-25).
No subsequent sprint is activated.

This selection supersedes the earlier five-item E.4 scope. PBI-019, PBI-020,
PBI-017 and PBI-046 return to the unscheduled backlog with unchanged criteria.
PBI-056 is excluded. Other proposed capabilities remain unscheduled.
See the [current setup](progress/E.4/sprint_E.4_setup.md) and
[accepted design and test specification](progress/E.4/sprint_E.4_design.md).

Backlog Items:

* PBI-042. Synchronize central development after accepted merges
* PBI-060. Present multi-developer SQLcl changes in one release

## Sprint E.5 - Validate a testable backend behind APEX pages

Status: Done
Mode: YOLO
Test: smoke, unit, integration
Regression: smoke

Activated on 2026-11-25 by the Product Owner’s explicit implementation request and subsequent “go”; YOLO mode is authorized.

Completed in the authorized YOLO mode on 2026-11-25 after passing A1/A2/A3/B1 gates, the developer-operated live page comparison and documentation/presentation review. See the [handover](progress/E.5/sprint_E.5_handover.md) for the bounded results and limits. No later sprint is activated.

Demonstrate one greeting rule from its APEX page through a package operation to repeatable utPLSQL tests and useful coverage. Show preserved page feedback, direct invalid-input rejection, a detected regression and independent fixtures, including one cleanup boundary beyond rollback.

Backlog Items:

* PBI-061. Validate extraction of one page rule into a package API
* PBI-040. Measure PL/SQL regression coverage with utPLSQL
* PBI-062. Validate independent and repeatable backend fixtures

## Sprint E.6 - Validate secure component contracts and transaction behavior

Status: Done
Mode: YOLO
Test: smoke, unit, integration
Regression: smoke, unit
Regression scope: secure_backend

Activated on 2026-11-25 by the Product Owner’s explicit YOLO implementation instruction. The bounded regression scope includes existing pipeline smoke and E.5 backend unit checks; retired E.1 controller fixtures are outside this experiment.

Completed on 2026-11-25 in the explicitly delegated YOLO mode after passing A1/A2/A3/B1/B2, live password/page checks and documentation/presentation review. [The handover](progress/E.6/sprint_E.6_handover.md) records outcomes and limits. No later sprint is activated.

Demonstrate a documented component contract used under allowed and denied identity/country contexts, compatible and breaking changes, and competing requests. Establish version classifications and transaction responsibility through observable consumer behavior while retaining whole-application deployment.

Backlog Items:

* PBI-063. Validate APEX session and country authorization test boundaries
* PBI-052. Define semantic versioning rules for component contracts
* PBI-064. Validate executable compatibility of component contracts
* PBI-079. Validate transaction and competing-request behavior

## Sprint E.7 - Validate upgrades and traceable application releases

Status: Done
Mode: YOLO
Test: smoke, unit, integration
Regression: smoke, unit

Activated on 2026-11-25 by explicit Product Owner authorization to edit the activation fields and execute through closure in YOLO mode.

Demonstrate one supported previous-release upgrade with preserved synthetic data, verified database state and a traceable release visible in APEX. Show wrong deployed state and substituted artifacts being rejected; connect source, component contracts, migrations and test evidence to the installed result.

Completed through delegated YOLO finalization after passing all selected gates, live release/source inspection and presentation/audit review. See [handover](progress/E.7/sprint_E.7_handover.md). No later sprint is activated.

Backlog Items:

* PBI-065. Validate deployed database state after a representative upgrade
* PBI-077. Validate release identity across artifacts and evidence
* PBI-057. Show the deployed release identity in APEX

## Sprint E.8 - Validate complete PR candidate testing

Status: Done
Mode: YOLO
Test: smoke, unit, integration
Regression: smoke, unit

Activated and completed on 2026-11-25 under explicit Product Owner YOLO delegation. All selected gates, real merged-candidate cadence/fault experiments, demonstration, presentation and documentation audit passed. See [handover and closure](progress/E.8/sprint_E.8_handover.md). No later sprint is activated.

Demonstrate one integrated PR candidate from trusted suite selection through deployment, tests and reporting, with PR, scheduled and prerelease applicability. Show cheap failure stopping dependent work and missing, empty, skipped or failed mandatory validation preventing Testing success.

Backlog Items:

* PBI-066. Prototype testing of the integrated pull-request candidate
* PBI-067. Validate fail-closed test-plan and result aggregation
* PBI-076. Validate test selection and execution cadence

## Sprint E.9 - Validate AI review and ordinary merge decisions

Status: Done
Mode: YOLO
Test: smoke, unit, integration
Regression: smoke, unit

Demonstrate a developer journey from an accurate PR summary and real agent review to a current Review result and a controlled merge alongside Testing. Exercise report changes and revision races, rejected blockers and stale evidence, expected publishers and selected repository controls in a disposable repository.

Backlog Items:

* PBI-068. Validate agent-generated pull-request context against the diff
* PBI-069. Prototype validation of developer-supplied AI review evidence
* PBI-070. Validate review freshness through source and report changes
* PBI-071. Validate combined merge controls and their trust boundaries

## Sprint E.10 - Validate secure isolated execution and interrupted cleanup

Status: Done
Mode: YOLO
Test: smoke, unit, integration
Regression: smoke, unit

Demonstrate two candidate streams with separated data, credentials and validator authority, then supersede or interrupt one without harming the other. Challenge the trust boundaries, retry/time limits and scoped cleanup, including one forced-termination orphan; mandatory failures remain visible.

Backlog Items:

* PBI-072. Validate separation of proposed code and privileged validation
* PBI-073. Validate concurrent PR isolation and superseded-run cancellation
* PBI-074. Validate bounded waits and cleanup after interrupted testing

## Sprint E.11 - Validate reproducible delivery and measured feedback

Status: Done
Mode: YOLO
Test: smoke, unit, integration
Regression: smoke, unit

Have a second operator reproduce the selected supported delivery journey with fresh private inputs and pinned tools. Compare cold and warm feedback for that same workload, challenge tool/cache integrity and expose hidden host dependencies before recommending setup or concurrency changes.

Backlog Items:

* PBI-075. Compare reproducible runner setup and feedback latency
* PBI-078. Reproduce one validated delivery slice without retained host state

## Sprint E.12 - Validate a compatible Foundation upgrade with live data

Status: Done
Mode: YOLO
Test: smoke, unit, integration
Regression: smoke, unit, integration

Demonstrate the compatible language extension with unchanged consumers, retained data and interrupted-upgrade recovery. In the same bounded evolution journey, validate live backfill/catch-up and concurrent change preservation as the prerequisite for the later compatibility bridge.

Backlog Items:

* PBI-048. Prove an available compatible Foundation extension
* PBI-081. Validate migration catch-up while legacy writes continue

## Sprint E.13 - Validate the breaking Foundation transition and recovery

Status: Done
Mode: YOLO
Test: smoke, unit, integration
Regression: smoke, unit, integration

Demonstrate the compatibility bridge and one consumer moving to Foundation 2.0 while the other remains on 1.x. Challenge partial dual writes, shared-data visibility and return to legacy operation before demonstrating supported retirement; a failed bridge hypothesis must be resolved before dependent migration.

Backlog Items:

* PBI-082. Validate dual-write failure and mixed-version data visibility
* PBI-049. Prove an available breaking Foundation transition

## Sprint E.14 - Validate component windows and assess the architecture

Status: Done
Mode: YOLO
Test: smoke, unit, integration
Regression: smoke, unit, integration

Demonstrate separate Hello and World migration windows and interrupted-component recovery using the qualified mixed-version fixtures. Review the accumulated evidence and remaining risks in the same handover to propose Construction or further Elaboration; Lifecycle Architecture acceptance remains a separate Product Owner decision.

Backlog Items:

* PBI-050. Prove an in-place Foundation upgrade with component windows
* PBI-080. Assess validation evidence and the Construction entry decision

E.14 was finalized on 2026-11-26 by explicit Product Owner direction after six passing gates and delegated technical/documentation review. The [closure record](progress/E.14/sprint_E.14_closure.md) records evidence and remaining boundaries. Lifecycle Architecture acceptance remains a separate decision.

## Sprint E.15 - Validate integrated GitHub and Oracle execution

Status: Done
Mode: YOLO
Test: smoke, unit, integration
Regression: smoke, unit, integration

Demonstrate one real GitHub pull-request journey combining Oracle Testing, Review and ordinary merge controls. Challenge stale evidence, unauthorized publication, concurrent candidate isolation and interrupted cleanup within the combined hosted trust boundary.

Backlog Items:

* PBI-083. Validate integrated GitHub and Oracle execution

## Sprint E.16 - Validate provenance through native Oracle release delivery

Status: Done
Mode: YOLO
Test: smoke, unit, integration
Regression: smoke, unit, integration

Demonstrate one qualified native SQLcl PROJECT release traced from reviewed source through installation, upgrade and safe repeat deployment on the E.15 execution boundary. Preserve existing data and reject substituted artifacts, mismatched evidence and incompatible tool versions before target mutation.

Backlog Items:

* PBI-084. Validate provenance through native Oracle release delivery

## Sprint E.17 - Reproduce complete native delivery on a clean host

Status: Done
Mode: YOLO
Test: smoke, unit, integration
Regression: smoke, unit, integration

Reproduce the combined E.15/E.16 journey on an independent clean host with declared prerequisites and newly supplied private inputs. By explicit Product Owner amendment on 2026-11-26, Codex-driven automated reproduction satisfies this sprint without another external operator; the [acceptance decision](progress/E.17/sprint_E.17_acceptance_amendment.md) records the limited change. Demonstrate the complete Database, APEX, ORDS and native delivery path with preserved test data and no dependency on retained laboratory state.

Backlog Items:

* PBI-085. Reproduce complete native delivery on a clean host

## Sprint E.18 - Measure complete pipeline feedback and runner capacity

Status: Done
Mode: YOLO
Test: smoke, unit, integration
Regression: smoke, unit, integration

Measure cold and warm feedback, queue delay and resource demand for the complete JDK, SQLcl, utPLSQL and Oracle workload on the reproducible E.17 baseline. Compare serial and concurrent execution to recommend runner capacity and caching with declared sample counts, measurement limits and unchanged mandatory validation.

Backlog Items:

* PBI-086. Measure complete pipeline feedback and runner capacity

## Sprint E.19 - Validate catalogued JavaScript support actions

Status: Done
Mode: YOLO
Test: smoke, unit, integration
Regression: smoke, unit, integration

By Product Owner correction on 2026-11-26, retain this validation in
Elaboration as E.19, at the end of the current queue after E.18, rather than
opening a Construction sprint. The improvement targets production and is not
critical to Elaboration; earlier scheduling remains delegated to the
implementor when justified, with the reason and revised assignment recorded
in this plan. Scheduling does not activate the sprint or accept the Lifecycle
Architecture milestone.

By Product Owner direction on 2026-11-26, compare the JavaScript actions with
the existing Python solution on equivalent workloads and runner conditions.
Record tool versions, sample counts and cold/warm timings, separating runtime
setup, check execution and overall workflow time. Assess simplicity through
required installation/setup steps, dependencies and maintenance effort, and
verify that the migrated actions require no Python installation or execution;
distinguish preinstalled Python from an actual installation cost rather than
assuming a timing improvement.

For any OCI interactions needed by these actions, including secrets and
Object Storage buckets, use Oracle's official OCI SDK for JavaScript/TypeScript.
This technology choice does not add OCI features to the sprint scope; qualify
the actual interactions used and retain GitHub Actions and SQLcl PROJECT
ownership of their native responsibilities.

Backlog Items:

* PBI-087. Provide JavaScript support checks as catalogued GitHub Actions

## Sprint E.20 - Verify multiple feature staging with UI and database changes

Status: Done
Mode: YOLO
Test: smoke, unit, integration
Regression: smoke, unit, integration

Extend the E.4 experiment with three independently staged and pipeline-tested UI and database features, each changing an explicit non-overlapping set of tables. Verify A/C are delivered together in one numbered native SQLcl release while B remains deferred and preserved; conflict detection and resolution are outside this experiment's scope.

Backlog Items:

* PBI-088. Verify multiple feature staging with UI and database changes

## Sprint E.21 - Deliver apxTest CLI and PR evidence validation

Status: Done
Mode: YOLO
Test: smoke, unit, integration
Regression: smoke, unit, integration

By explicit Product Owner direction on 2026-12-01, assign PBI-089 to this next Elaboration sprint in YOLO mode, retaining its backlog status Proposed. This supersedes the item's initial unscheduled state and authorizes planning/publication only; do not activate the sprint, implement the CLI/action/workflows or claim any test execution as part of this change. Preserve the existing lifecycle decision boundary: delivering and validating this capability in the E.x sequence does not accept broader production readiness or the Lifecycle Architecture milestone.

Deliver the [PBI-089 single-change and bulk testing contract](BACKLOG.md#pbi-089-provide-apxtest-for-single-change-and-bulk-test-verification), using both the [E.5 API example](progress/E.5/sprint_E.5_increment_demo.md) and [E.6 multi-table database API example](progress/E.6/sprint_E.6_increment_demo.md) in isolated fixtures. Demonstrate selective and combined full-suite test execution and evidence verification from the developer CLI and in real GitHub PR pipelines, preserving the existing native release and integration boundaries. A reusable JavaScript GitHub Actions wrapper must invoke the same verifier used by the CLI and be used by the actual workflow; developers can also request validation through a documented manually dispatched workflow. Current proposed merges into develop and release PR targets require fresh bulk evidence for all required suites; individual developer passes and selective PR feedback do not substitute for the combined run.

Require the complete acceptance criteria and both exact bulk commands recorded in PBI-089, including dependency-scoped freshness, approved exclusions/policy, authenticated evidence, test-inventory completeness, cleanup and positive/negative outcomes for both API examples. Smoke, unit and integration gates apply to new work and full regression; exact execution commands, supported tool versions, runner setup and evidence-authentication mechanism are refined when the sprint is explicitly activated. The [progress board](PROGRESS_BOARD.md) records the assignment as Planned; no execution artifacts or historical E.5/E.6 records are changed by scheduling.

Backlog Items:

* PBI-089. Provide apxTest for single-change and bulk test verification

Activated on 2026-12-01 by explicit Product Owner end-to-end execution authorization, including agent-applied Planned → Progress and YOLO fields. This supersedes the earlier planning-only restriction; all acceptance criteria and lifecycle boundaries remain. [E.21 evidence checklist](progress/E.21/sprint_E.21_checklist.md) owns execution coverage.

Closed on 2026-12-01 after all six passing gates, verified PBI-089 outcomes and delegated YOLO handover/documentation acceptance. [Closure](progress/E.21/sprint_E.21_closure.md) records evidence and preserved lifecycle boundaries.

Resumed by explicit Product Owner instruction on 2026-12-01 for two independently reported apxTest gaps. The earlier closure is historical and superseded pending direct committed-input and independent database-baseline validation. [Correction record](progress/E.21/sprint_E.21_corrections.md) owns the new evidence.

Reclosed at 2026-12-01T22:40:53.225098+00:00 after direct final-source verification of both resumed gaps and the reproduced directory-boundary extension. All required gates, real Oracle/native checks, current protected merges, live demonstration,43-slide handover,30-capture offline gallery and documentation audit pass. [Renewed closure](progress/E.21/sprint_E.21_closure.md) and [current tests](progress/E.21/sprint_E.21_tests.md) supersede earlier completion claims. Root PBI-089 remains Proposed by Product Owner instruction; no later sprint starts.

## Sprint E.22 - Validate efficient, traceable sprint testing

Status: Done
Mode: YOLO
Test: unit, integration
Regression: smoke, unit, integration
Regression scope: e22_validation

By Product Owner direction on 2026-12-02, assign PBI-090 and PBI-092 together to the next Elaboration sprint: demonstrate attributable apxTest versions and shorter validation with preserved required coverage. PBI-091 is already completed outside a sprint and is not assigned here; this scheduling does not activate execution or accept production readiness or the Lifecycle Architecture milestone.

New unit checks are selected for executing-tool version attribution and validation-selection/trust rules; new integration checks must demonstrate evidence from two actual tool versions, early defect detection and comparable validation workloads with coverage preserved. Existing smoke and unit regression are selected to protect source/runtime readiness and shared validation contracts at low cost, rather than automatically selecting every test level and the entire historical integration aggregate.

Before implementation, the RUP design phase must first audit existing regression groups, requirements, dependencies, environment prerequisites, cost and overlap, then justify the exact new and existing checks, setup reuse and repeat triggers. Reconcile this sprint's Test and Regression levels and any executable component scope with that specification before construction, adding affected existing integration coverage where the audit requires it; the current fields are an initial planning selection, not permission to omit required coverage. Deliver local RUP policy changes through `RUP_patch.md` and applicable local skill adapters, leaving the canonical submodule unchanged, with the [backlog criteria](BACKLOG.md#pbi-092-shorten-sprint-validation-while-preserving-required-coverage) and [project test profile](docs/test-profile.md) retaining their respective authority.

Design reconciliation: the [audit and specification](progress/E.22/sprint_E.22_design.md#testing-strategy) add affected native integration and select the audited e22_validation component. Existing current apxTest source/trust/definition/native checks are retained; unchanged historical domains are not automatically replayed. New and existing contract partitions preserve their full union while avoiding duplicate assertions.

Backlog Items:

* PBI-090. Record the apxTest version in test evidence
* PBI-092. Shorten sprint validation while preserving required coverage

Closed on 2026-12-02 after all selected gates, verified PBI-090/PBI-092 outcomes, restored actual gallery navigation and delegated YOLO handover/documentation acceptance. [Closure](progress/E.22/sprint_E.22_closure.md) records evidence and preserved lifecycle boundaries.

## Sprint E.23 - Investigate APEXlang CI/CD against SQLcl PROJECT use cases

Status: Done
Mode: YOLO
Test: none
Regression: none

By Product Owner direction on 2026-12-02, assign PBI-096 to this research-only Elaboration sprint in YOLO mode, using the [initial desk research](docs/cicd-research.md#apexlang-cicd-investigation--2026-12-02) as input and retaining the [backlog acceptance criterion](BACKLOG.md#pbi-096-investigate-apexlang-cicd-against-current-sqlcl-project-use-cases). Deliver a dated Oracle-source investigation, with relevant expert blogs, mapping UC-1 through UC-12 and the native PROJECT lifecycle to documented capabilities, version prerequisites, limitations, unresolved questions and a justified next-step recommendation; do not implement, upgrade tools, change pipelines or deploy anything.

Under local policy P1, construction and automated test/regression gates are not applicable because the sprint changes research documentation only; validation is source/claim review, complete use-case and lifecycle mapping, consistency with accepted requirements and native responsibilities, and document/link checks. The original scheduling decision assigned the research without activating execution or accepting toolchain adoption. The explicit execution request subsequently authorized activation and end-to-end YOLO closure; the research does not change the Lifecycle Architecture milestone.

Backlog Items:

* PBI-096. Investigate APEXlang CI/CD against current SQLcl PROJECT use cases

Activated on 2026-12-02 under the Product Owner’s explicit end-to-end execution authorization. Research-only scope and Test/Regression: none remain in force.

Closed on 2026-12-02 after PBI-096 source/claim and full use-case/lifecycle review, actual document demonstration, gallery/archive navigation and presentation verification under delegated YOLO authority. [Closure](progress/E.23/sprint_E.23_closure.md) records outcomes and preserved adoption boundaries.

## Sprint E.24 - Qualify native APEXlang processing and test evidence

Status: Done
Mode: YOLO
Test: unit, integration
Regression: smoke, unit, integration
Regression scope: apexlang

By Product Owner direction on 2026-12-02, group PBI-097, PBI-098 and PBI-101 into one executable APEXlang qualification increment: establish native PROJECT processing, faithful application reconstruction and trustworthy representation-aware test evidence on one pinned compatible toolchain. This is the first of two practical Elaboration sprints; resolving native configuration, compiler/artifact behavior and source fidelity before the broader replay bounds the highest-risk dependency. The [qualification and reuse rationale](docs/apexlang-investigation.md#sprint-grouping-and-evidence-reuse) explains the grouping; [BACKLOG](BACKLOG.md#pbi-097-qualify-apexlang-sources-in-the-existing-native-project-pipeline) retains all acceptance criteria. By subsequent explicit Product Owner direction on 2026-12-02, E.24 and E.25 use YOLO mode and this backlog/planning increment is authorized for commit and push. That planning publication did not activate execution or accept toolchain adoption. On 2026-12-02 the Product Owner explicitly authorized E.24 activation and end-to-end YOLO execution; E.25 remains Planned.

New unit checks target changed source-to-suite mapping and evidence-freshness rules before expensive setup; integration checks demonstrate actual native APEXlang capture-to-deploy behavior, round-trip fidelity and real passing/failing Oracle results through the CLI and existing PR verifier. Regression selects current toolchain/source smoke checks, affected shared verifier unit contracts and affected native artifact, identity, retained-data and candidate-trust integration boundaries. This is an initial risk-based level selection, not the historical full aggregate: before construction, audit requirements, changed dependencies, prerequisites, overlap and cost under [P15](RUP_patch.md#p15-design-validation-for-coverage-and-feedback-cost), specify exact checks and reconcile these fields with the design. Do not invent a component manifest or treat unavailable native behavior as a passing substitute.

Reuse the actual E.21/E.22 verifier and test assets and historical classic records; verify their executable state first, especially PBI-101's interfaces to PBI-093 through PBI-095, whose Proposed status is not implementation evidence. Missing broader prerequisite behavior is an explicit dependency for a Product Owner disposition, not implicit assignment of those PBIs or permission to weaken PBI-101. Share the selected fixture, qualified tool pins and nonsecret preparation specification with E.25. Map executions to each assigned criterion so one qualifying native lifecycle or Oracle run can support multiple assertions without duplicate execution; changed candidates still require their fresh affected gates. A native technology mismatch is recorded under the existing policy before dependent work or substitution.

The retry design separates independently executable native-format selection/freshness contracts from the missing execution-adapter prerequisite. Test and Regression levels remain unchanged; the design specifies the exact local contract subset and preserves all pending full-sprint integration/authenticated criteria. This adds no broader PBI assignment or completion.

Backlog Items:

* PBI-097. Qualify APEXlang sources in the existing native PROJECT pipeline
* PBI-098. Verify APEXlang application capture and reconstruction fidelity
* PBI-101. Validate APEXlang-aware test selection and evidence freshness

Design reconciliation: verified existing prepared-target ABI and existing scoped verification permit the assigned PBI-101 qualification without broader PBI-093–095 features. The [accepted narrow-path specification](progress/E.24/sprint_E.24_design.md#accepted-narrow-prepared-source-qualification-and-complete-validation-scope) defines real apexlang domain checks, exact new/existing partitions and current native CLI/Oracle/authenticated PR evidence. The earlier scope blocker is withdrawn only for this existing-ABI compatibility path; the broader prerequisite disposition rule above is preserved.

Closure: all assigned acceptance outcomes, required ordered quality gates and YOLO handover/documentation audit pass. The [closure record](progress/E.24/sprint_E.24_closure.md) and [handover](progress/E.24/sprint_E.24_handover.md) identify exact source/evidence, preserved limits and publication. E.25 remains Planned.

## Sprint E.25 - Replay APEXlang stories and qualify mixed-format staging

Status: Done
Mode: YOLO
Test: integration
Regression: smoke, unit, integration
Regression scope: apexlang_replay

Use the qualified E.24 native source/tool/evidence path to replay the nonduplicated completed actor stories in APEXlang, exercise one same-application release with independently staged classic and APEXlang contributions and its conflict/stale-state cases, and compare the results with historical classic E.x evidence. PBI-102, PBI-099, PBI-100 and PBI-103 form one integrated journey and decision-ready comparison; comparison consumes the same observations rather than adding a third sprint or benchmark campaign. E.24 must establish the native capabilities required by each dependent case; independently useful historical-evidence analysis remains possible if a native limitation prevents a later case. Unsupported mixed staging may produce the evidenced limitation outcome expressly allowed by PBI-099/PBI-100, while unmet mandatory success criteria elsewhere remain unmet. [BACKLOG](BACKLOG.md#pbi-099-assemble-classic-and-apexlang-staging-in-one-native-release) owns acceptance and the [reuse rationale](docs/apexlang-investigation.md#sprint-grouping-and-evidence-reuse) owns the planning explanation; PLAN owns assignments and activation.

The [accepted E.25 P15 design](progress/E.25/sprint_E.25_design.md#testing-strategy) partitions four new integration functions from three existing regression functions in `component_apexlang_replay`; their exact disjoint union is the executable scope. B gates use the existing-tests manifest through the runner’s exact selection interface, retaining smoke/unit/integration order without duplicate assertions. New integration checks cover selected real user stories, native mixed-release composition and safe repeat, actual combined application behavior, and refusal of stale or conflicting cross-format definitions. Existing smoke checks establish source/runtime readiness; affected unit regression protects the shared selection/verifier contracts; affected integration regression protects current-candidate evidence, native provenance and application upgrade behavior. No new unit layer is presumed for unchanged tooling: if design introduces or changes support logic, add its appropriate new unit checks and reconcile Test before implementation. Apply the same P15 audit and exact-check reconciliation as E.24 rather than inheriting the entire historical integration aggregate.

Reuse E.24's immutable fixture inputs, pinned tools and applicable observations, with ownership, reset and isolation checked before reusing a prepared environment. Cite E.24 executions for overlapping PBI-102 assertions only when they prove the exact story and remain applicable; run fresh full required validation for each new integrated/release candidate. PBI-100 extends the PBI-099 fixture with negative cases, and PBI-103 consumes both the replay and mixed-staging records without another positive replay. Historical classic evidence is a comparison baseline, never a new candidate pass; record missing measurements and changed versions, hosts and workloads. Fresh classic work is limited to the requested mixed-staging contribution or an evidenced affected compatibility gap. Do not replace the same-application mixed-staging proof with two applications or common-format staging, and do not build a custom PROJECT replacement. The initial planning direction kept the sprint Planned in YOLO mode. The subsequent explicit E.25 execution request authorized activation and end-to-end execution; no production-readiness or Lifecycle Architecture acceptance is implied.

By Product Owner direction, E.25 will fix [BUG-1](BUGS.md#bug-1--platform-cleanup-failure-can-leave-pr-testing-green) before relying on the reused PR verifier. Hosted integration validation must show that a cleanup failure preserves the passing test report and publishes `Testing: failure`, and that a fresh run with successful cleanup publishes `Testing: success`.

Backlog Items:

* PBI-099. Assemble classic and APEXlang staging in one native release
* PBI-100. Verify conflicts and stale-state handling in mixed staging
* PBI-102. Replay representative completed user stories using APEXlang
* PBI-103. Compare APEXlang replay with historical classic evidence

Closure: all four assigned criteria (including the expressly permitted mixed native limitation), BUG-1, fresh integrated-source native behavior, ordered A3/B1/B2/B3 gates and autonomous documentation/demonstration review pass. [Closure](progress/E.25/sprint_E.25_closure.md), [handover](progress/E.25/sprint_E.25_handover.md) and [quality receipt](progress/E.25/tests/quality-gates.json) retain exact evidence and limits. Origin publication is recorded by the finalization receipt.

## Sprint E.26 - Resolve combined Classic/APEXlang delivery for the same app

Status: Done
Mode: YOLO
Test: none
Regression: none

By Product Owner direction on 2026-12-03, assign [PBI-104](BACKLOG.md#pbi-104-resolve-combined-classicapexlang-delivery-for-the-same-app) to this Elaboration sprint in YOLO mode. The [combined-delivery follow-up](docs/apexlang-investigation.md#combined-delivery-resolution--2026-12-03) provides context; BACKLOG owns the unchanged acceptance criteria. Activated on 2026-12-03 by explicit Product Owner end-to-end execution authorization, superseding the earlier planning-only restriction. At activation PBI-104 was Proposed; the closure decision below records its final disposition. No production-readiness or Lifecycle Architecture acceptance is implied.

New integration validation must cover one native release for the same application containing independently staged Classic and APEXlang contributions, combined deployment and safe repeat, preservation of both intended changes and existing data, and stale/conflicting-input rejection followed by corrected revalidation. Only regular Oracle-documented paths on a compatible pinned toolchain are allowed. The sole technical-impossibility outcome requires an explicit applicable Oracle documentation claim plus reproducible native evidence and must report the capability as unavailable. Failed local verification or documentation silence alone does not satisfy acceptance.

The initial regression levels protect source/toolchain readiness, affected shared test/evidence contracts and native delivery/data-preservation behavior. Before execution, apply the P15 dependency, coverage and cost audit to select the affected checks, partition new and existing assertions and reconcile these levels and executable scope with the test design; do not inherit the entire historical aggregate. Add new unit coverage if supporting logic changes. Reuse historical E.24/E.25 evidence only with stated applicability; it cannot attest a new combined candidate.

Backlog Items:

* PBI-104. Resolve combined Classic/APEXlang delivery for the same app

Closed on 2026-12-03 by explicit Product Owner decision: PBI-104 is completed with the answer that the request is not supported by Oracle. The [closure record](progress/E.26/sprint_E.26_closure.md) and [accepted handover](progress/E.26/sprint_E.26_handover.md) own the current disposition. The paragraphs above retain the original investigation criterion. The later decision accepts the unsupported outcome without claiming successful delivery or a newly found explicit Oracle impossibility passage.

Originally Test was integration and Regression was smoke, unit, integration. Their functional success remains unqualified in the [native record](progress/E.26/sprint_E.26_tests.md). Current none/none fields apply to the accepted non-code decision outcome, validated through evidence, documentation, archive/gallery and presentation review under local P1. No failing native gate is relabeled pass, no production readiness is inferred and no subsequent sprint is activated.

## Sprint E.27 - Produce the Foundation partner transfer guide

Status: Done
Mode: managed
Test: unit, integration
Regression: unit, integration
Regression scope: foundation_partner

Produce a team guide showing how to transfer selected SQL fixture changes directly between the main branches of the Foundation 1.x and 2.x simulation repositories. Reproduce each fixture baseline and validate independent releases. First transfer exactly one SQL fix commit from 1.x main to 2.x main. Then transfer at least two dependent SQL commits from 2.x main to 1.x main in prerequisite order, leaving an unrelated 2.x commit behind. Show the commit selection and passing receiving fixture checks for each case.

Backlog Items:

* PBI-127. Establish separate Foundation 1.x and 2.x simulation repositories
* PBI-128. Exercise selective change transfers between Foundation partners

Closed on 2026-12-07 after explicit Product Owner acceptance of the E.27 handover and user manual. The [closure record](progress/E.27/sprint_E.27_closure.md) records accepted scope, passing evidence and the remaining laboratory boundaries.

## Sprint E.27.1 - Replicate the E.27 walkthrough in VS Code

Status: Done
Mode: YOLO
Test: none
Regression: none

By explicit Product Owner direction, reproduce the maintained E.27 user manual as a companion graphical walkthrough with the same story, SQL content, sequence, commit/tag selections and outcomes in both transfer directions, using VS Code's graphical interface instead of CLI operations and real window-only screenshots containing synthetic training data only. The two documents must give developers equivalent workflow experiences; reuse E.27's accepted analysis and design without new analysis or design phases, and run no test or regression gates for this documentation replica as explicitly requested on 2026-12-07.

Backlog Items:

* PBI-132. Replay E.27 graphically in VS Code with an illustrated walkthrough

Closed on 2026-12-07 by explicit Product Owner instruction. The [closure record](progress/E.27.1/sprint_E.27.1_closure.md) records accepted scope and the historical privacy deviation.


## Sprint E.28 - Review partner SQL transfers through receiving pull requests

Status: Done
Mode: YOLO
Test: unit, integration
Regression: unit, integration
Regression scope: foundation_partner_pr

Extend the E.27 guide with a receiving pull request for each SQL transfer. Start a short-lived branch from the receiver’s main, fetch the partner’s main and cherry-pick the selected commits onto that branch. Open a PR targeting the receiver’s main and identify the source SHAs and their corresponding changes. Demonstrate exactly one fix commit forward and multiple dependent commits in order back, leaving the unrelated change behind. Show the PR diff, receiving fixture checks and resulting merge on main.

Apply the test-and-review loop from the [Foundation PR model](docs/training/foundation-pr-model.png) to each receiving PR into `main`. The contributing developer runs the relevant tests and records the scenarios, results, environment and tested commit or artifact. The receiving maintainer reviews that evidence, and GitHub requires passing checks for the current merge candidate. Demonstrate one blocked merge and recovery on the same PR. When the contributor or the base branch changes the candidate, rerun the relevant checks and refresh review of the affected evidence before merging.

For the E.28 handover, continue the [E.27 and E.27.1 Foundation walkthrough](https://rstyczynski.github.io/APEX_CICD/repo_interchange/) with the same whitespace fix, three dependent name-length changes and excluded diagnostics. Produce one HTML manual with switchable CLI and VS Code instructions, shared checkpoints and evidence from the receiving PRs. Record the reviewed commits and resulting `main` revisions as the handoff to E.29. When the sprint’s walkthrough is ready, publish its own page on the existing GitHub Pages site and verify both mode links and any illustrated steps.

Backlog Items:

* PBI-131. Validate partner SQL transfers through receiving pull requests

## Sprint E.29 - Transfer an APEX page update and demonstrate the running app

Status: Done
Mode: YOLO
Test: none
Regression: none

Use the public [Foundation 1.x repository](https://github.com/rstyczynski/APEX_CICD_E.29) and [Foundation 2.x repository](https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x) for this sprint.

Extend the E.28 guide using the project’s actual [Hello/World APEX application](apex/f810001/install.sql). Transfer a visible Home page change from 2.x through a receiving PR into 1.x main, deploy the receiving release and demonstrate the page before and after the update. Submit a greeting with the updated control and refresh Greeting history to verify its exact text.

Replay the [E.14 migration](progress/E.14/sprint_E.14_increment_demo.md) with the independently produced releases. Demonstrate separate Hello and World maintenance windows, unaffected consumer reads and writes, mixed-version operation and interrupted-migration recovery. Present the running app, installed component versions, preserved configuration and original history, and verify that each successful new greeting appears exactly once.

For the E.29 handover, carry the [E.28 receiving PR review](#sprint-e28---review-partner-sql-transfers-through-receiving-pull-requests) into the Hello/World page transfer. Follow the E.27/E.27.1 manual format with one switchable CLI and VS Code HTML walkthrough and shared checkpoints for the deployed change, persisted greeting and migration. Link back to E.28, and record the receiving PR, deployed tag and artifact, and observed app and migration results for E.30. When the sprint’s walkthrough is ready, publish its own page on the existing GitHub Pages site and verify both mode links and any illustrated steps.

Backlog Items:

* PBI-129. Replay the Foundation migration across partner repositories

## Sprint E.30 - Introduce branches for partner transfers and releases

Status: Done
Mode: YOLO
Test: none
Regression: none

Use the public [Foundation 1.x repository](https://github.com/rstyczynski/APEX_CICD_E.30) and [Foundation 2.x repository](https://github.com/rstyczynski/APEX_CICD_E.30_Foundation_2x) for this sprint.

Extend the E.29 guide with the [E.30 PR workflow](progress/E.30/pr-workflow.png) in each version repository. Start `develop` at the tagged `main` baseline and seed `release` from that same revision. Start feature branches from `develop` and integrate them through PRs into `develop`. Show the original and linked receiving PRs for transfers in both directions. Demonstrate the `v1.0.0` baseline, `v1.0.1` patch and `v1.1.0` minor release from the [branching overview](progress/E.30/branching-model.png).

Demonstrate the E.28 test-and-review loop on a feature PR into `develop`, including a blocked merge and revalidation on the same PR. The `develop` maintainer reviews the feature evidence and verifies the integrated revision’s tests before promotion. Use separate checked PRs from `develop` into `release` and from `release` into `main`. Validate any release changes before promotion. Tag the validated resulting commit on `main`, trace it to the deployed artifact and running app, and bring the released history back into `develop` for the next increment.

Validate selective commit order, receiving fixture results, candidate-to-release identity and subsequent development ancestry. Regress the E.28 receiving PR path and E.29 application and migration journey once their baselines are available. Git owns history, GitHub owns PR review and checks, and SQLcl PROJECT owns native release and deployment on the approved toolchain.

The completed [Partner branches and releases](https://rstyczynski.github.io/APEX_CICD/training/foundation/branch-and-release-workflow/) manual is available on GitHub Pages in CLI and VS Code modes.

For the E.30 handover, complete the manual in the E.27/E.27.1 format with one switchable CLI and VS Code HTML walkthrough and shared checkpoints. Use the E.28 SQL selections and E.29 Hello/World deployment story to show how the linked source and receiving PRs lead through `develop` and `release` to tagged `main` and the running app. Link E.28, E.29 and E.30 in reading order so readers can follow the same story across the three manuals. When the sprint’s walkthrough is ready, update the existing GitHub Pages edition and verify both mode links and any illustrated steps.

The PBI-130 walkthrough must satisfy [FR-14](docs/srs.md#fr-14--beginner-vs-code-partner-walkthroughs) at handover. [E.30 documentation](progress/E.30/sprint_E.30_documentation.md#beginner-vs-code-walkthrough-requirement).

[FR-15](docs/srs.md#fr-15--publish-foundation-manuals-to-github-pages) applies to the completed E.30 manual at handover. [FR-16](docs/srs.md#fr-16--foundation-training-table-of-contents) requires a training index entry for **Partner branches and releases**.

[FR-17](docs/srs.md#fr-17--introduce-git-and-github-concepts-in-foundation-manuals) applies to the branch and release walkthrough at handover. [BUG-75](BUGS.md#bug-75--e30-preparation-guide-only-partly-introduces-the-branching-workflow) tracks the gap in the current preparation guide.

[FR-18](docs/srs.md#fr-18--copy-a-chapter-link-in-the-current-manual-mode) applies to the completed E.30 manual at handover. Include a **Copy link** button at each chapter heading and verify that the copied link preserves the chapter anchor and the active mode on GitHub Pages.

Backlog Items:

* PBI-130. Demonstrate the partner repository branch and release workflow

Closed on 2026-12-08 under the Product Owner's explicit YOLO completion authorization after the real hosted/native/application/migration experiments and completed manual handover pass. The preparation edition is superseded by the completed CLI/VS Code execution edition. [Closure](progress/E.30/sprint_E.30_closure.md), [handover](progress/E.30/sprint_E.30_handover.md), [requirement evidence](progress/E.30/sprint_E.30_requirements_evidence.md) and [publication](progress/E.30/sprint_E.30_manual_publication.md) record outcomes, limits and finalization.

## Sprint E.31 - Install and replace Foundation Oracle/APEX stacks on Podman

Status: Done
Mode: YOLO
Review: gpt-6.2-astra high
Test: unit, integration
Regression: none

Deliver and verify PBI-136, including the requested stack versions, selective and all-stack cleanup, the explicit two-stack preservation option, and the private password cache. By Product Owner direction, skip regression runs and use focused tests to verify the new behavior on disposable Podman lab targets.

Backlog Items:

* PBI-136. Install selected Oracle Database and APEX versions on Podman

Closed on2026-12-13 under the Product Owner's explicit end-to-end YOLO authorization after the complete real native acceptance, actual two-target browser demonstration, independent phase reviews, final audit and live prerequisites1.3.0 verification. [Closure](progress/E.31/sprint_E.31_closure.md), [handover](progress/E.31/sprint_E.31_handover.md) and [requirement evidence](progress/E.31/sprint_E.31_requirements_evidence.md) record outcomes and limits. This closes the installer increment, not a broader Lifecycle Architecture or clean-desktop acceptance.

## Sprint E.32 - Prepare macOS Foundation tools and verify lesson readiness

Status: Done
Mode: YOLO
Review: gpt-6.2-astra high
Test: unit, integration
Regression: none

By Product Owner direction on 13 December 2026, remove the separate clean macOS desktop qualification requirement. Existing explicitly configured macOS hosts are acceptable. Fresh Bash entry, no hidden dependency assumptions, actual standard/compatible/refusal/recovery checks, documentation, live release verification and all other acceptance criteria remain required. [Scope decision](progress/E.32/sprint_E.32_scope_change_clean_macos.md) supersedes the former clean-desktop blocker and the related tutorial-guide wording.

Deliver user-friendly macOS installation and version selection for the Foundation CLI tools, and lesson-specific read-only readiness checks using the existing setup and native checks. By Product Owner direction on 2026-12-13, omit regression runs; focused new-code unit and integration acceptance must still cover both assigned PBIs, including standard and compatible learner-provided tools and the specified wrong-build, insufficient-permission and wrong-target refusals before any push, app reset or deployment. The excluded regression suite is not an outstanding completion gate; do not add full E.31 or E.27–E.30 replays as regression under another label.

Use native macOS techniques such as Homebrew and supported vendor installers rather than a custom package manager; explain how a learner gets started when Homebrew or a required tool is absent. Default new tool selections to the latest stable releases from the native/vendor source and let the learner explicitly select or retain versions. Show requested, resolved and selected versions/builds and executable paths; report an unavailable version or compatibility conflict with a useful next action instead of silently choosing another release. Installing the latest stable SQLcl is permitted, but native PROJECT processing must still select the exact release and qualified build required by the chosen Git state; explain how to choose that compatible version and never rewrite project metadata to bypass its check.

Keep the shared requirements, configuration, version controls and report contract usable for future platforms, but implement only macOS in E.32. Windows and Linux setup/readiness execution remain deferred to PBI-140 and PBI-141 respectively; unsupported platforms must be identified clearly without attempting macOS installation steps. These proposals remain unscheduled, as does PBI-139.

The learner must be able to begin in a fresh Bash session without an assumed working directory, prepared tool cache, inherited PATH or hidden configuration. Explain supported host prerequisites and tool installation separately from creating a database stack; report the actual selected executable paths, required/observed versions and exact qualified SQLcl build. Honor learner-managed home configuration and compatible tool overrides, keep credentials private and authoritative settings outside checkout scratch, and do not alter project metadata to accommodate an incompatible tool. These requirements carry forward [BUG-105](BUGS.md#bug-105--e29-and-e30-assume-a-preprovisioned-learner-desktop), [BUG-186](progress/E.32/sprint_E.32_legacy_input_provenance.md#bug-186--e30-assumes-the-default-tool-cache-exists-in-the-bash-terminal), [BUG-187](progress/E.32/sprint_E.32_legacy_input_provenance.md#bug-187--e30-local-setup-assumes-bash-starts-in-the-source-checkout), [SQLcl compatibility policy](docs/architecture.md#sqlcl-project-toolchain-compatibility) and the existing PBI-137 criterion.

Readiness checks must inspect what the selected lesson actually needs and report independently detectable prerequisite failures together, with the failing stage/resource type, observed cause or explicit uncertainty, and a concrete corrective action; dependency-blocked checks must be identified rather than reported as passes. Check the relevant repository permissions, tool builds and actual database/PDB/APEX/ORDS target before the operation that depends on them. Explain the selected Podman connection/VM and the existing create/start/inspection instructions when needed, without creating or starting it from a read-only readiness check; reuse existing native capacity admission before any delegated database installation instead of discovering capacity failure after mutation. Do not treat cached metadata, image-download success, a running container, an HTTP request to an Oracle Net listener or a screenshot as proof of readiness. Sources: [BUG-174](BUGS.md#bug-174--e29-displays-the-entire-startup-tool-check), [BUG-193](BUGS.md#bug-193--installer-starts-database-work-without-checking-vm-capacity), [BUG-194](BUGS.md#bug-194--native-installation-failure-hides-the-failed-stage-and-confirmed-oom-cause), [BUG-196](BUGS.md#bug-196--existing-volume-refusal-does-not-identify-the-resource-type) and the Product Owner’s E.31 feedback.

Readiness must not install tools, reset apps, rotate passwords, clean containers/data or silently change the target. Preserve unrelated workloads and the latest [E.31 selected-stack contract](progress/E.31/replace-contract-20261213.md) and [HTML/deletion additions](progress/E.31/html-delete-update-20261213.md): an existing stack is reported unchanged; --replace explicitly recreates only the selected stack; --delete/--destroy explicitly remove only that stack; partial native resources and prior external deletions are explained using their real resource kinds and native ownership/identity evidence. Keep browser HTTP and Oracle Net addresses distinct, identify each instance’s private password file/record and account retrieval commands without values, and retain the keepable/printable HTML guide with disable/regenerate behavior. [BUG-195](BUGS.md#bug-195--default-overwrite-refuses-the-legacy-shared-network-instead-of-replacing-owned-apex-data), [BUG-197](BUGS.md#bug-197--partial-external-deletion-blocks-preserved-installation-and-default-overwrite) and [BUG-198](BUGS.md#bug-198--cleanup-stops-at-a-container-whose-referenced-network-was-deleted) are recurrence-prevention inputs; their older CLI wording does not override the later Product Owner decisions.

Every completed setup/readiness run must give the learner a clear final terminal summary and a standalone keepable/printable HTML page, following the E.31 presentation style. Show the selected platform and tools, requested/resolved versions and actual paths, configuration location, readiness results including blocked or unchecked items, and concrete next steps; include database URLs and private password-file/record retrieval guidance only when applicable, never password values. Generate HTML by default with a documented disable option and regeneration without reinstalling or mutating the lab. Keep the report a timestamped snapshot and distinguish cached hints from live checks. Demonstrate and inspect both user-facing outputs and the HTML disable/regenerate/print behavior as focused acceptance for the assigned feature.

Keep the learner instructions self-contained, runnable from their stated starting directory, and consistent with the actual CLI and VS Code Bash route. Keep the main learner journey concise and action-oriented; put internal RUP records, implementation detail and troubleshooting research behind clearly labeled supporting explanations, rather than making learners read them before setup. The demonstration must cover the selected standard and compatible-tool journeys and meaningful refusal/recovery outcomes on the identified source, with real native checks for claimed behavior. Record exactly what each check proves and what remains unrun; distinguish an implemented update from runtime qualification and do not infer bug closure from old E.31 passes or unexecuted assertions. Astra reviews each executed phase under the existing YOLO review policy. Scheduling does not activate this sprint, assign PBI-139, or automatically reassign/close E.31 defects.

Backlog Items:

* PBI-137. Install Foundation CLI tools on macOS with version control
* PBI-138. Verify Foundation lab readiness before running a lesson

Closed on13 December2026 after the Product Owner removed separate clean macOS access, unchanged-source functional/native/hosted/UI acceptance passed, prerequisites2.1.0 was published and verified live, and independent Phase5 review11 accepted handover with no material findings. [Closure](progress/E.32/sprint_E.32_closure.md), [handover](progress/E.32/sprint_E.32_handover.md) and [requirement evidence](progress/E.32/sprint_E.32_requirements_evidence.md) record outcomes and limits. Only PBI-137/138 close; PBI-139/140/141 remain unscheduled.
