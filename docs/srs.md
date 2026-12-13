# Software Requirements Specification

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



**Delivery principle:** The engineered CI/CD system uses accepted revisions in the Git repository as the golden source of truth for application definitions and database migrations. Native Oracle APEX Working Copies are available as a break-glass procedure under UC-5. Any retained emergency change must be captured into Git, reviewed and validated before controlled deployment; it does not bypass repository authority.

## Decision status and system boundary

The Product Owner accepted the [E.2 gap assessment](../progress/E.2/sprint_E.2_assessment.md)
and closed E.2 on 2026-11-03. This accepts the assessment and its stated gaps;
it does not waive compatibility, drift protection or reviewed recovery requirements.


The [E.2 analysis scope](../progress/E.2/sprint_E.2_proposedchanges.md) assesses
the current E.1 approach against Oracle lifecycle guidance, including policy
conflicts such as Working Copies and Git authority. It requires source-backed
findings, focused exercises, a walkthrough and proposed backlog/roadmap changes;
requirements are not silently relaxed by the analysis. Its
[accepted exercise design](../progress/E.2/sprint_E.2_design.md) authorizes
bounded ordinary Working Copy authoring in owned disposable resources. The
[gap-analysis draft](../progress/E.2/oracle-gap-analysis.md) proposes future
policy/technology dispositions; it does not itself change the requirements below.

The [original Foundation upgrade scope](../progress/E.5/sprint_E.5_proposedchanges.md) records
the planned compatible and breaking Foundation transitions, initial data
migration, legacy-write propagation and separate consumer maintenance windows.
Its managed refinement must reconcile the availability requirement with the
existing maintenance baseline before implementation on the stabilized toolchain;
no upgrade is proved here.



I.1 analysis baseline accepted by the Product Owner on 2026-10-16, with the presentation wording correction. Derived from the accepted [vision](../README.md). PBI-003 through PBI-008 own this specification; [research](cicd-research.md) and the [candidate architecture](architecture.md) explain its technical direction. This acceptance establishes requirements; executable proof remains due in Elaboration.

The product is a reproducible local APEX/database delivery laboratory, including a minimal example application, reviewable sources, release artifacts, automated checks, controlled DEV-to-user_acceptance_test promotion, and operator guidance. Oracle Database, APEX, ORDS, Podman, Git, and the selected runner are dependencies. Cloud deployment, production service levels, high availability, a business application, and changes to unrelated host resources are outside its boundary.

## Actors

An actor is an external role interacting with the laboratory's application or delivery system. One person may perform several roles. The CI/CD pipeline, capture tool, state registry and managed APEX/database infrastructure are inside the system boundary; they are not external actors in this model.

1. **A-01 — Developer.** Obtains access and a usable workstation/development area; establishes an initial source baseline when needed; starts tasks from accepted Git revisions; edits application/database behavior; captures, commits and submits changes; resolves feedback and verifies delivery. Primary participant in UC-7 through UC-12.
2. **A-02 — Reviewer / integration maintainer (Packager).** Reviews initial baselines and task changes, examines validation evidence, requests corrections and authorizes integration. The development team performs the Packager responsibility: smoke-check the assembled development application and release a reviewed package built from accepted Git source. Supports UC-4, UC-5, UC-7, UC-10 and UC-12.
3. **A-03 — Delivery operator (Deployer).** Provides environment/access, executes the infrastructure lifecycle procedure, establishes or upgrades Foundation, promotes accepted releases, handles drift/state/recovery, and supports developer setup. Primary participant in UC-1, UC-4, UC-5 and UC-6; supports UC-8, UC-9, UC-11 and UC-12.
4. **A-04 — Laboratory application user.** Maintains Hello/World data and configuration, creates greetings and inspects preserved history. Primary participant in UC-2 and UC-3; supports release verification in UC-11.
5. **A-05 — Git hosting service (supporting system actor).** Hosts the shared repository, exposes revisions and PRs, supplies change events and records review/check outcomes. Supports UC-4, UC-7, UC-8, UC-10 and UC-12. Local Git and the project-owned pipeline remain implementation components.

## Stakeholders

The Product Owner defines product intent/priorities and accepts sprint outcomes. That project responsibility is distinct from an operational actor; when reviewing a PR or deploying a release, the person performs A-02 or A-03. A second operator reproducing the example is another participant in A-03, not a different actor type. Actor identification does not imply a production role-management subsystem.

## Complete developer journey

The [E.1 repository and pipeline draft](../progress/E.1/repo_layout.md) maps this journey to the current source layout, private areas and implemented versus planned pipeline paths. The requirements below remain the acceptance authority.

Multi-developer delivery is a core system property. The following journey is its required proof-of-concept acceptance scenario, covering successful parallel work and early rejection of competing changes. Developers A, B and C are three people performing actor A-01. A authors Database Foundation, B authors Hello, and C authors World. A-02 reviews their changes and A-03 operates controlled delivery; a person may perform more than one role, but the responsibilities remain explicit.

The initial supported proof runs on one host with separate A/B/C developer identities, private APEX application/schema areas, independent checkouts/browser sessions and concurrent clients using one ownership authority. Services remain on loopback. It proves logical concurrency and ordinary privilege separation; remote workstation connectivity and isolation from the host/platform administrator are outside this proof. Areas may be allocated sequentially where the experiment permits, while B/C concurrency is exercised genuinely.

### Establish the three components

1. **Onboard A, B and C (UC-8).** Verify the selected host toolset, each developer identity and repository/APEX access, and each private development application/schema.
2. **Establish Git authority when adopting a source application (UC-12).** Capture and verify the initial application/database baseline. Subsequent work starts from its accepted Git revision. For a new system, use a reviewed greenfield seed: source layout, empty migration root, target/ownership mappings and initial-assembly policy, with no prebuilt Hello/World behavior. The delivery-control authority and infrastructure must be bootstrapped before A requests Foundation; UC-12 applies to adoption of an actual source application.
3. **A develops Foundation (UC-9/10).** A requests exclusive change ownership of Foundation, creates a task branch from the accepted base and prepares the corresponding developer area. A authors shared tables/contracts and version metadata, captures/reviews the change and submits a PR.
4. **Review, deliver and verify Foundation (UC-7/4/1/11).** CI validates the candidate; the reviewer accepts it; controlled assembly establishes Foundation and records its verified version/state. Hello/World are explicitly not installed, the application root remains maintenance, and dependent behavior is unavailable. Foundation-specific checks complete A's task without claiming a complete ready release. Release the task's ownership after verified assembly delivery or explicit safe cancellation.
5. **B develops Hello (UC-9/10).** From the accepted Foundation baseline, B reserves Hello, creates its task branch/development area and implements the Hello pages, owned tables/configuration and declared Foundation/interface compatibility. B captures and submits the change.
6. **C develops World (UC-9/10).** C independently reserves World and follows the same cycle. B and C may work in parallel because their reserved components differ. Each validates against current accepted dependencies; neither silently modifies Foundation or the other's component.
7. **Integrate, deliver and verify Hello and World (UC-7/4/11).** Revalidate each PR against current integration sources and compatible component versions, then deploy under exclusive target ownership. Approved intermediate assembly may include Hello or World while the other is explicitly not installed. After both are present, require the approved complete version triple and greeting/history checks (UC-2/3) before the first operational user_acceptance_test release; then release the completed task reservations. Different component tasks may run concurrently; deployments of the full application are serialized.

### B and C concurrently request a Hello change

1. **B and C enter UC-9 against the same accepted Hello revision.** Each names Hello as the intended change scope before branch creation, target preparation or browser editing.
2. **The system atomically grants one reservation.** For this example B wins and receives change ownership tied to Hello, the task and its base revision.
3. **C is rejected immediately.** C sees that Hello is owned by B and cannot start a managed Hello edit. No Hello branch/development target is prepared for C by the tool, no target code is changed, and the running Hello component is not marked failed. If C wins the race, the same rule rejects B.
4. **B completes the normal cycle.** B edits, captures, submits a PR and delivers a validated release. Ownership is rechecked during capture/integration; missing or lost ownership blocks the task. Deployment also checks actual target revision, fingerprints, state and compatibility.
5. **C retries after ownership is safely released.** C starts from the newly accepted Hello revision and obtains a fresh reservation. A stale expectation is rejected; C does not continue from an outdated private snapshot without reconciliation.

**Success criterion:** exactly one simultaneous UC-9 request for Hello succeeds. The losing request fails before managed editing begins and receives the owner/task reason. Hello and World reservations can coexist. A component reservation is an authoring coordination control, not an assertion that arbitrary Git commands or direct App Builder edits are impossible.

### Completion and alternative paths

- **UC-11:** verify the delivered behavior and refresh or retire each task area before the next task.
- **UC-5:** handle drift, stale revisions, failed deployment, lost ownership or abandoned tasks without silently overwriting work or unlocking an active owner.
- **UC-6:** independently reproduce the developer cycle and the same-component rejection case.

```mermaid
flowchart LR
  A[Developer A: Foundation] --> F[Accepted Foundation baseline]
  F --> B[Developer B: reserve Hello]
  F --> C[Developer C: reserve World]
  B --> R[PR validation and controlled delivery]
  C --> R
  R --> H[Later Hello change requests from B and C]
  H --> W[One atomic reservation succeeds]
  H --> X[Other request rejected before editing]
```

## Use cases and success criteria

Identifiers UC-1–7 retain their earlier meanings. UC-8–12 complete the developer journey and bootstrap; their numbers do not prescribe execution order. FR-13 applies across the operational steps of UC-1 through UC-12. The following are Inception specifications of observable behavior. Exact commands, interfaces and implementation mechanisms belong in the architecture/test profile and are validated in Elaboration.

### UC-1 — Establish or upgrade the database foundation

**Primary actor:** A-03 Delivery operator.

**Trigger and preconditions:** The operator identifies a provisioned target, its starting revision and the intended compatible component set.

**Main flow:** The system verifies target identity/state and starting definitions, validates the upgrade path, applies Foundation before dependent changes, and verifies the result.

**Alternative/failure flows:** An unknown/incompatible/stale target blocks installation. A mutation failure enters UC-5 with partial-state evidence.

**Postcondition and success criterion:** The target has the verified installed Foundation/component versions, retained data and a consistent receipt. A declared initial-assembly stage may complete with explicit not-installed components and root maintenance; a complete operational release meets the full compatibility/greeting contract.

**Requirements:** FR-5, FR-6, FR-7, FR-9, FR-10.

### UC-2 — Configure a component

**Primary actor:** A-04 Laboratory application user.

**Trigger and preconditions:** An authenticated user opens an available Hello or World configuration/data area.

**Main flow:** The user selects entries/defaults/prefixes and submits changes. The system validates component ownership and values, saves the valid change and shows the resulting settings.

**Alternative/failure flows:** Invalid/empty required values or an unavailable component reject the operation without a partial save.

**Postcondition and success criterion:** Subsequent greetings use the saved settings; changes to Hello leave World settings/data unchanged.

**Requirements:** FR-1, FR-2, FR-9.

### UC-3 — Record and inspect a greeting

**Primary actor:** A-04 Laboratory application user.

**Trigger and preconditions:** An authenticated user has available, compatible Hello/World components and active entries.

**Main flow:** The user accepts defaults or selects entries, submits a greeting and opens history. The system composes the greeting and saves/displays its immutable snapshot.

**Alternative/failure flows:** Invalid/inactive selections, denied access or blocked component state reject submission without a history row.

**Postcondition and success criterion:** One accepted submission records the exact rendered greeting and required metadata; the row survives refresh, later settings changes and the demonstrated upgrade.

**Requirements:** FR-1, FR-2, FR-3, FR-4, FR-9.

### UC-4 — Deliver a reviewed change

**Primary actor:** A-03 Delivery operator.

**Supporting actors:** A-02 Reviewer and A-05 Git hosting service.

**Trigger and preconditions:** An accepted merged revision, validation evidence and an identified target are available.

**Main flow:** The development team, performing A-02 Packager, supplies one traceable archive built from the accepted revision with development smoke-check and candidate evidence. A-03 Deployer selects that package; the system qualifies those exact bytes in a disposable validation role and promotes the same archive. Candidate PR checks do not replace release integration_test. It obtains target deployment ownership, checks live content/versions/state and the supported starting baseline, applies ordered changes and verifies the result before publishing success.

**Alternative/failure flows:** Failed checks block promotion; unexpected target changes stop before overwrite. A partial mutation invokes UC-5 rather than reporting success.

**Postcondition and success criterion:** user_acceptance_test shows the intended change, compatible versions and ready state, preserved history and the exact source/artifact identity. No re-export from a developer application changes the release.

**Requirements:** FR-4, FR-5, FR-6, FR-7, FR-9, FR-10.

### UC-5 — Reconcile drift or repair a failed delivery

**Primary actor:** A-03 Delivery operator.

**Supporting actors:** A-01 Developer and A-02 Reviewer.

**Trigger and preconditions:** A drift/stale-target check blocks an attempt, or a delivery leaves incomplete/failed state.

**Main flow:** The operator preserves definitions, evidence and retained data, inspects the cause and chooses a reviewed reconciliation or repair. Retained emergency edits enter Git through a PR; an accepted repair is executed through the controlled path and verified. Recovery identifies the failed attempt, current generation, inspected partial definitions and approved repair artifact; under ownership the system rechecks that starting state. Incomplete observation, unsupported repair or later unexplained changes leave recovery blocked. An unchanged archive may be retried only when safe repetition is established; corrected code/migrations require a new reviewed artifact qualified for that partial starting state. Preserve the old successful receipt and failure evidence.

**Alternative/failure flows:** Native Working Copies may support break-glass investigation/repair but do not bypass reconciliation. No suitable safe repair leaves the target blocked with the reason and committed steps recorded.

**Postcondition and success criterion:** Drift is explicitly resolved or the target remains safely blocked. Successful repair preserves history and reconciles source, versions, fingerprints and operational state; retries do not duplicate migrations/seeds.

**Requirements:** FR-4, FR-6, FR-7, FR-9, FR-10.

### UC-6 — Reproduce the laboratory cycle

**Primary actor:** A-03 Delivery operator, performed by a second operator.

**Trigger and preconditions:** The documented source baseline, prerequisites, scoped fixtures and release/failure examples are available.

**Main flow:** The second operator follows onboarding, infrastructure preparation, application delivery and failure/recovery guidance, inspecting results rather than relying only on earlier logs.

**Alternative/failure flows:** Missing prerequisites or unreproducible behavior are recorded as blockers; no success is inferred from a sign-in page alone.

**Postcondition and success criterion:** The operator reaches the documented release, explains its source identity and demonstrates the failure/repair case with retained history and recorded feedback.

**Requirements:** FR-5, FR-6, FR-11, FR-12; NFR-2, NFR-3.

### UC-7 — Review and integrate developer changes

**Primary actor:** A-01 Developer.

**Supporting actors:** A-02 Reviewer and A-05 Git hosting service.

**Trigger and preconditions:** A task branch/PR contains captured application changes, needed migrations and version metadata from an identified baseline.

**Main flow:** The developer submits the change. The system verifies task ownership and declared scope, then validates the combined candidate against current integration sources; the reviewer examines the diff/results and requests corrections or approves merge. The accepted revision becomes available for UC-4.

**Alternative/failure flows:** A changed PR/base requires renewed validation. Different-component changes must retain both developers' intent. Independent tasks modifying different pages of the same component still conflict under the initial component reservation policy; undeclared scope or missing ownership blocks integration. Conflicts from legacy/break-glass work, shared metadata or migrations require explicit resolution and revalidation.

**Postcondition and success criterion:** An approved merged revision contains the intended changes, passes required combined validation and has no unresolved conflicts. Rejected work leaves the accepted baseline unchanged.

**Requirements:** FR-5, FR-7, FR-8, FR-10, FR-11.

### UC-8 — Onboard a developer

**Primary actor:** A-01 Developer.

**Supporting actors:** A-03 Delivery operator and A-05 Git hosting service.

**Trigger and preconditions:** A developer has a workstation and requests participation; project software, credentials or repository access may still be missing.

**Main flow:** The developer obtains the documented repository/APEX permissions, provisions the supported browser/Git/database-client toolset and verifies access. The operator supplies a private development application/schema on the selected single-host platform, prepared through the owned lifecycle procedure. Remote shared-platform and independent developer-local instances remain alternatives requiring a revised topology decision and their own evidence. The system records versions, endpoints, source/development-area identity and access checks; before Foundation assembly, a prepared source/schema area need not contain an application.

**Alternative/failure flows:** A shared platform must still state which application/schema state is private. Missing access, unsupported versions or insufficient local resources stop setup with a clear remedy; no administrative secrets enter Git.

**Postcondition and success criterion:** The developer can authenticate, access project sources and identify a usable authorized development area. Adoption of a source application proceeds to UC-12; a new system starts UC-9 from the reviewed greenfield seed, and ordinary tasks use the accepted application baseline.

**Requirements:** FR-6, FR-11; NFR-1, NFR-2.

### UC-9 — Prepare a task from the accepted baseline

**Primary actor:** A-01 Developer.

**Supporting actors:** A-03 Delivery operator.

**Trigger and preconditions:** Onboarding is complete, the ownership authority is available, and Git contains the reviewed greenfield seed or an accepted application source revision.

**Main flow:** The developer selects the task, complete component change scope and accepted base revision (the reviewed seed for the first Foundation task). The system atomically reserves that scope for the task before creating the local task branch or preparing its developer area. After reservation succeeds, it creates the branch, prepares the private source/schema area and application when that revision contains one, and records owner/task/base/branch/target identity with expected versions and fingerprints.

**Alternative/failure flows:** A reserved component immediately rejects the competing task with its owner/task identity; it does not create a branch/target or mark the running component failed. Multi-component changes reserve their complete scope atomically or obtain none. Wrong target, stale base, drift or failed preparation blocks progression; preserve uncaptured work and release only the rejected task's safe reservation.

**Postcondition and success criterion:** The developer has exclusive task ownership of the declared component scope, and its branch/development area represent the same identified base, including declared absence of an application at the seed stage. Exactly one conflicting reservation succeeds; a different component may be reserved by another developer.

**Requirements:** FR-6, FR-7, FR-8, FR-10, FR-11.

### UC-10 — Capture and submit an application change

**Primary actor:** A-01 Developer.

**Supporting actors:** A-02 Reviewer and A-05 Git hosting service.

**Trigger and preconditions:** UC-9 has established exclusive component task ownership, a known base and a developer area; the developer is ready to change a page or module.

**Main flow:** The developer edits and checks behavior in App Builder when an application exists and authors needed database migrations. The first Foundation-only task authors/captures its schema/migration sources without requiring an APEX export from a nonexistent application. When present, the system captures application definitions into the local task checkout and presents a diff including deletions. The developer updates version/compatibility metadata, reviews the files, commits the intended change and submits a PR for UC-7.

**Alternative/failure flows:** Missing/lost ownership, undeclared component changes, wrong source identity, unsafe overwrite, secrets or unexplained export differences block capture/submission. Git updates do not automatically change the developer database; browser saves do not automatically change Git.

**Postcondition and success criterion:** The task commit reproducibly contains the intended application change and required migration/version metadata, with an identifiable base and reviewable PR. No uncommitted developer snapshot becomes a release source.

**Requirements:** FR-5, FR-7, FR-8, FR-11.

### UC-11 — Verify delivery and prepare the next task

**Primary actor:** A-01 Developer.

**Supporting actors:** A-03 Delivery operator and A-04 Laboratory application user.

**Trigger and preconditions:** A delivery receipt identifies the accepted revision/artifact and target outcome.

**Main flow:** The developer inspects the target, exercises the intended behavior and checks retained history/component versions. The system provides results and the accepted revision. The developer then refreshes the task environment from that revision or retires its disposable resources before starting another task.

**Alternative/failure flows:** Failed/missing behavior or inconsistent receipts enter UC-5. Preserve uncaptured work and retained data before refreshing or destroying a developer area.

**Postcondition and success criterion:** The developer can relate observed behavior to the accepted Git/artifact identity, and the next task starts from a known baseline without losing work or retained data.

**Requirements:** FR-4, FR-5, FR-6, FR-9, FR-11.

### UC-12 — Establish the initial Git source baseline from an application

**Primary actor:** A-01 Developer.

**Supporting actors:** A-02 Reviewer, A-03 Delivery operator and A-05 Git hosting service.

**Trigger and preconditions:** A source APEX application is available for authorized read/export, but it has no accepted project source baseline. The intended repository/source location and capture scope are identified.

**Main flow:** The developer identifies the application, workspace/schema, versions and required dependencies and obtains a consistent capture window. The system exports application definitions and captures required schema/package/static-resource definitions separately, keeping credentials and runtime business data out of source. The developer initializes an approved repository or uses its approved source area, reviews the captured definitions and initial component/dependency metadata, and records a candidate baseline commit. The candidate is reconstructed and verified in a controlled target; the reviewer accepts the initial baseline. Its accepted Git revision becomes the golden source for subsequent development and releases.

**Alternative/failure flows:** A repository containing project work is not reinitialized or overwritten. Source changes during capture require a consistent recapture. Missing database dependencies, secrets or a failed reconstruction prevent baseline acceptance. Adoption of a populated target requires explicit baseline verification; it must not rerun destructive creation scripts or silently assert migration history.

**Postcondition and success criterion:** A reviewed initial revision, provenance and reconstruction evidence establish a reproducible application baseline. Thereafter accepted Git revisions define application code; developer databases are workspaces, and live targets are verified installations. Export alone is not proof of a complete baseline.

**Requirements:** FR-5, FR-6, FR-7, FR-10, FR-12; NFR-1, NFR-2.

## Functional requirements

The three logical components are **Database Foundation**, **Hello** and **World**. Foundation owns shared tables, including greeting history and component-version records. Hello and World each own their behavior, configuration and optional tables, and both depend on Foundation. Each has its own patch/minor/major version. Version compatibility applies to the complete three-component combination, including Hello/World compatibility, not just each component's relationship with Foundation. Separate version identities do not require three applications or independently deployed packages.

**FR-1 — Component data.** Hello and World each own a list of entries with a stable ID, required text of 1–100 characters after trimming, and active flag. Each has a data page to add/edit/deactivate entries. Entries referenced by history are not physically deleted in the initial release. Text is plain text, including Unicode; markup is escaped on display.

**FR-2 — Component configuration.** Each component has its own configuration page with an optional plain-text prefix of 0–30 characters and a default active entry. A default must belong to that component and be active. Deactivating the current default is rejected until another active default is saved. Initial seed entries are `Hello` and `World`; both prefixes are empty. There is no cross-component configuration editing through the other component's page.

**FR-3 — Composition.** An authenticated user may accept the defaults or select other active entries. Render each component as its prefix immediately followed by its trimmed entry text, then join Hello and World with one ASCII space. Thus the seed greeting is exactly `Hello World`. Missing/inactive selections, oversized values, and unauthorized requests fail before history insertion. The server validates the current values within the submission transaction.

**FR-4 — History.** Save an immutable snapshot of both selected texts, both prefixes, final greeting, stable source entry IDs, creation timestamp with time zone, and authenticated actor. Show newest first with an ID tie-breaker and pagination. History has no edit/delete UI. A new successful explicit submission creates one row; preventing repeat submissions across separate user actions is outside the initial contract. APEX duplicate-submit protection should cover an accidental resubmission of the same page request.

**FR-5 — Release flow.** Track APEX definitions, database migrations, nonsecret target mappings and environment configuration defaults in Git. Record the full source commit, tool versions, artifact checksum, target, applied migrations, and check outcomes. Deploy database changes before dependent application definitions, then apply target settings and verify behavior. Release defaults must not overwrite user-maintained component data/configuration on upgrade. integration_test and promotion receipts identify the same archive hash, accepted revision, permitted starting baseline and controlled nonsecret inputs; changed bytes or missing integration_test block promotion. In the E.30 branch workflow, build the release archive on `release`. Submit the generated release files and archive checksum through a PR to update `main`. Deploy the exact archive from the approved release.

**FR-6 — Isolation and recovery.** Developer areas, disposable candidate/integration_test areas and retained user_acceptance_test have separate application data, credentials, workspaces and application identities. Candidate and integration_test roles may reuse a disposable area after verified reset; unaccepted candidates must not use retained user_acceptance_test. Check the connected schema, workspace and application mapping before writes. Serialize deployments per target. On failure, retain diagnostics, stop promotion, and follow a reviewed repair path that explicitly accounts for committed DDL and retained history.

**FR-7 — Component versions and compatibility.** Label Foundation, Hello and World with their own explicit versions, include them and declared compatibility in release metadata, and expose the installed versions to the operator. Maintain durable database records for all three components. The deployment pipeline reads installed versions and validates the intended final combination against an explicit compatibility declaration before applying changes. Unknown, missing, inconsistent or incompatible metadata fails closed. Check actual post-deployment identities against the release; record partial failures without claiming the intended versions were installed successfully. Patch means a compatible correction, minor a compatible extension, and major a breaking contract change; version numbering alone does not prove compatibility. Initial assembly is an explicit restricted mode: a reviewed stage declares installed component versions and components deliberately not installed. This permits Foundation-only verification and later Hello/World assembly, with the root in maintenance and incomplete dependent behavior blocked. Unknown or unexpectedly missing metadata remains an error. A previously complete target cannot enter initial assembly to excuse missing components; an operational user_acceptance_test release requires all three versions and an approved complete triple.

**FR-8 — Collaboration and merge safety.** Define how a task's Git branch maps to its APEX application and database state, how exports are scoped/reconciled, and how an integrated revision returns to the development environment. Support parallel tasks on different components and focused single-page fixes. Before managed editing, atomically reserve the complete component change scope for one owner/task; competing requests for that component fail in UC-9, even when they name different pages. Verify ownership/scope during capture, integration and deployment; release it only after verified completion or explicit safe cancellation. Coordinate page IDs, shared components, migration order and version metadata. Record the baseline, author/task changes, conflict decisions and merged artifact. Shared assets require explicit semantic ownership; generated export bookkeeping may be reconciled only under declared rules and validation. Newly discovered scope pauses work until the complete expanded reservation succeeds or reports a conflict; preserve work and avoid indefinite hold-and-wait. Distinguish task-authored changes from incorporated accepted changes, and preserve provenance through integration. Full-application deployment requires target ownership and accepted source provenance, not active authoring reservations for every unchanged component. No release is accepted solely because Git merged the text: import the combined sources and verify both intended changes and retained history. Document shared DEV limits separately from private schema/instance isolation; native Working Copies are retained for break-glass use and do not bypass Git/PR integration.

**FR-9 — Component/page state.** Treat operational state as metadata alongside versions and compatibility. Support explicit ready/maintenance/failed states with untagged children inheriting their parent's state. Record and expose state origin, reason and revision per target. Enforce permitted transitions and access on the server; readiness requires verification. The architecture proposes ancestor/dependency blocking and recovery rules. Ordinary artifact imports must not erase live failure/maintenance state. After preliminary installation/integrity checks, a narrowly authorized verifier may exercise the intended behavior while ordinary work remains blocked; its exception covers only the active deployment-maintenance restriction, never unknown state or unrelated failed dependencies. Stop new work and drain/fence active mutations before installation. Interruption must not expose the app or leave reusable verification permission. Publish readiness only with consistent final availability/fingerprint evidence. Component states are distinct from RUP sprint statuses and deployment-attempt outcomes.

**FR-10 — Live drift and stale-target protection.** Before installation, recompute the target APEX fingerprint and scoped schema-definition differences against the last accepted deployed baseline. Validate the expected component versions and exact deployment revision while holding exclusive ownership. Reject stale, unknown or drifted targets without overwrite; two deployments must not both pass a check against the same superseded revision. Restrict out-of-tool edits on controlled targets and coordinate emergency access. Preserve evidence and reconcile through a reviewed Git change or restoration; never silently adopt drift or infer actual content from version labels alone.

**FR-11 — Developer onboarding and task cycle.** Provide a documented path from workstation/access setup to a usable developer application/schema, a recorded Git base/task association, captured source changes, PR feedback, delivery verification and preparation for the next task. Initially support the single-host private-area proof described in the developer journey; verify its prerequisites and shared ownership authority. Additional workstation/topology variants require explicit selection and validation. Preserve uncaptured work and retained data during refresh/teardown.

**FR-12 — Initial source-baseline adoption.** Support establishing the application repository/source area from an authorized initial APEX export plus separately captured database definitions and required dependencies. Record source identity, versions, capture scope and initial component metadata; review for secrets and reconstruct/verify the candidate before accepting it. Once accepted, Git is authoritative for application definitions and migrations; later changes and retained break-glass fixes enter through reviewed branches. Do not overwrite a populated repository, silently adopt target drift, or treat runtime data/state as application source.

**FR-13 — Automated operations through supported interfaces.** All system operations in the delivery lifecycle must be executable by automation using available Oracle tools and supported interfaces for APEX/database access: environment and developer-area preparation, initial capture, task reservation, source export, validation, installation/upgrade, version/compatibility and state handling, drift detection, verification, and controlled recovery/teardown. Given authorized inputs and credentials, execution must not require interactive App Builder administration, manual file transfer or manual SQL steps. Human authoring, review and approval remain explicit actor decisions; after a decision, the operational steps must be automated. Project orchestration may compose Oracle capabilities but must not depend on undocumented APEX internals or direct writes to APEX repository tables. The [automation interface inventory](architecture.md#automation-tools-and-interfaces) identifies the selected tools, purposes, interfaces, permissions and Elaboration proof for this requirement. An operation without a demonstrated supported path remains an architectural gap; do not silently replace it with a manual procedure or claim it validated.

### FR-14 — Beginner VS Code partner walkthroughs

A developer following the VS Code mode of a Foundation partner walkthrough for the first time must be able to set up an empty training profile, select the Dark Modern theme, install and verify any extension used by the exercise, and follow the workflow from repository acquisition through cleanup. Present each VS Code operation in order with a real, legible dark-theme screenshot beside the instruction. Use an isolated VS Code window containing only synthetic training data for captures. Setup may link directly to the shared illustrated guide, with any sprint-specific extension or step illustrated in the sprint manual.

Verify every operation and its screenshot against both the local HTML manual and its published VS Code mode. A missing, broken or mismatched screenshot fails acceptance for that edition.

Assigned to [E.27 and its E.27.1 graphical companion](../PLAN.md#sprint-e27---produce-the-foundation-partner-transfer-guide), [E.28](../PLAN.md#sprint-e28---review-partner-sql-transfers-through-receiving-pull-requests), [E.29](../PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app), and [E.30](../PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases). [Shared illustrated setup](../progress/E.28/sprint_E.28_user_manual.html?mode=vscode#prepare-vs-code-for-the-exercises).

### FR-15 — Publish Foundation manuals to GitHub Pages

Publish each completed Foundation training manual on the project's GitHub Pages site by handover. E.27 and E.27.1 share one manual with CLI and VS Code modes. Each subsequent sprint has its own manual. Link the published manuals in sprint order so readers can follow the same training sequence.

For acceptance, open the live CLI and VS Code URLs, confirm that both show the current handover edition, and verify that the mode switch, cross-manual links, and screenshots work. Record the live URLs and the verified publication revision in the handover evidence. Any later correction to a published manual must be republished and verified against the live edition.

Assigned to [E.27](../PLAN.md#sprint-e27---produce-the-foundation-partner-transfer-guide), [E.27.1](../PLAN.md#sprint-e271---replicate-the-e27-walkthrough-in-vs-code), [E.28](../PLAN.md#sprint-e28---review-partner-sql-transfers-through-receiving-pull-requests), [E.29](../PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app), and [E.30](../PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases).

### FR-16 — Foundation training table of contents

Publish a master table of contents for the Foundation training series on the project's GitHub Pages site. List the manuals in sprint order with their sprint IDs, titles, short descriptions, and direct links to the CLI and VS Code modes. Use one entry for the shared E.27 and E.27.1 manual. Label any published preparation guide as such until the completed manual is available.

Every manual must link back to the master table of contents. Update the index whenever a manual is published or its URL changes. For acceptance, open the live index, verify that it covers all published manuals, follow both mode links for every entry, and verify that each manual links back to the index.

Assigned to [E.27](../PLAN.md#sprint-e27---produce-the-foundation-partner-transfer-guide), [E.27.1](../PLAN.md#sprint-e271---replicate-the-e27-walkthrough-in-vs-code), [E.28](../PLAN.md#sprint-e28---review-partner-sql-transfers-through-receiving-pull-requests), [E.29](../PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app), and [E.30](../PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases).

### FR-17 — Introduce Git and GitHub concepts in Foundation manuals

Each Foundation training manual must open with a dedicated section, shared by CLI and VS Code modes, that introduces the Git and GitHub features the lesson teaches. Before the first exercise or setup step, explain what each feature does, why it is used in this lesson, and how it relates to the learner's task. Use the lesson's own scenario to explain new terms and link to earlier introductions for concepts the learner has already covered.

For acceptance, read the introduction in both modes of the local manual and the published edition, where available. Confirm that it prepares a first-time reader to explain the purpose of the featured operations and recognize their roles in the exercise. Use the [E.27 Git introduction](../progress/E.27/sprint_E.27_user_manual.md#the-few-git-terms-you-need) as the reference.

Assigned to [E.27 and its E.27.1 graphical companion](../PLAN.md#sprint-e27---produce-the-foundation-partner-transfer-guide), [E.28](../PLAN.md#sprint-e28---review-partner-sql-transfers-through-receiving-pull-requests), [E.29](../PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app), and [E.30](../PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases).

### FR-18 — Copy a chapter link in the current manual mode

The E.27 and E.27.1 shared manual and the completed E.28, E.29 and E.30 manuals must provide a **Copy link** button next to every chapter heading. The button copies the URL for that chapter using its published anchor and the active CLI or VS Code mode. The manual confirms a successful copy or displays the URL for manual copying when clipboard access is unavailable.

For acceptance, test every chapter button on GitHub Pages in both modes. After switching modes, copy a chapter link and open it in a fresh tab. Confirm that it opens the selected chapter with the copied mode active. Use the [Foundation training table of contents](https://rstyczynski.github.io/APEX_CICD/training/foundation/) to reach the published manuals. For [E.30](../PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases), verify the completed walkthrough at handover.

### FR-20 — Preserve tag identity during cross-repository fetches

When two repositories synchronize through Git fetch, the workflow must preserve the identity of each repository's tags. When the same tag name points to different commits, operators must be able to list each repository's tags and fetch a selected tag into a distinct local ref that identifies its source repository. Fetching must preserve existing local tags and both repositories' published tag names and targets. The workflow documentation must show how to discover, fetch and distinguish those tags. [NFR-6](#quality-requirements-and-initial-release) governs the use of tags to select fixed revisions.

For acceptance, start with a fresh clone of one repository and configure the other as a remote. Use two tags with the same published name and different commit targets. Follow the documented fetch and verify that both local refs resolve to their respective source commits and that both published tags retain their original names and targets. E.30 demonstrates this with `v1.0.0` and `partner/v1.0.0`. [E.30 walkthrough](../progress/E.30/sprint_E.30_user_manual.md#map-partner-tags)

### FR-22 — Use a trainee-provided Oracle database for Foundation exercises

Offer a shared setup route for E.27–E.30 that uses an existing disposable Oracle PDB supplied by the trainee or lab operator. E.27 and E.28 must support their optional Oracle SQL fixtures on that target. E.29 and E.30 must support native SQLcl PROJECT work, the Hello/World browser exercises and the migration checks on an APEX and ORDS training target. The same setup serves CLI and VS Code. Git-only steps and hosted receiving checks retain their existing prerequisites. The trainee-provided route requires no local Podman installation.

The operator supplies explicit loopback endpoints, using private forwarding for a separately hosted PDB, and identifies the expected database and PDB. The readiness check confirms the pinned SQLcl release and build, the selected database and workspace, and ORDS reachability before fresh APEX target provisioning. Native operations verify the selected revision's SQLcl metadata and connect as an exercise schema. Provisioning and cleanup verify the target and use administrator access only for platform changes. Keep credentials outside Git and remove only the run's disposable schemas and applications. Retain the qualified local Podman route.

For acceptance, replay the optional E.27 and E.28 checks in both directions and the E.29 and E.30 native routes on a separately hosted disposable PDB with empty targets. Verify the E.29 page and persisted greeting, E.30 authoring and both releases, and migration preservation and interrupted-transaction recovery. Exercise wrong-target, occupied-target and incompatible SQLcl refusal. Verify cleanup preserves a peer target and allows a second run. Record the Oracle, APEX, ORDS and SQLcl versions, commands, results, and CLI and VS Code links. [Foundation prerequisites](training/prerequisites.html#existing-oracle-database) · [Tutorial quality guide](tutorial-quality-guide.md#qualify-both-database-routes)

### FR-23 — Select the Oracle service for the E.29 APEX lab

In both E.29 modes, Chapter 1 must show a copyable Bash block setting `E29_DB_CONNECT` to `//127.0.0.1:1521/FREEPDB1` and `E29_ORDS_URL` to `http://127.0.0.1:8080/ords/` for the local Podman lab. Learners can substitute endpoints for their own training PDB under [FR-22](#fr-22--use-a-trainee-provided-oracle-database-for-foundation-exercises). Both values are required before the tool check, setup, or cleanup. Both routes use SQLcl against the selected Oracle service. One setup command reads the database and PDB identity, creates the training workspace and ordinary browser account on an empty training PDB, prepares the exercise schema, and records the database identity for cleanup. It reuses an existing prepared workspace. The administrator authenticates only for provisioning and cleanup. Setup prints the app URL derived from the selected ORDS endpoint and saves the exercise connection for both deployments.

For acceptance, provision the training schema and install the baseline and update over the default service, then repeat with a separately configured service and ORDS base. Verify the app page, the saved connection, and cleanup. Prove setup refuses a root or seed container and cleanup refuses changed endpoints or a mismatched recorded database or PDB before writes. [E.29 requirement evidence](../progress/E.29/sprint_E.29_requirements_evidence.md#fr-23--select-the-oracle-service-for-the-e29-apex-lab) · [E.29 lab setup](../progress/E.29/sprint_E.29_user_manual.html#check-the-local-lab)

### FR-25 — Start each Foundation lesson in a new terminal

Each Foundation lesson must start in a new instance of its documented shell, in every supported mode. A lesson that continues an earlier exercise may require its documented files, saved connections and running services. It must show how to open or select that exercise and initialize the current terminal from that saved state. Learners can close the earlier terminal without losing the ability to start the next lesson. When multiple exercises are available, the learner selects the intended one before any writes.

For acceptance, close the previous terminal and start with no exercise variables or shell functions. Follow only the published startup instructions and verify that the first repository or lab operation uses the correct exercise and target. Where a previous exercise is required, check the missing-state and multiple-exercise paths as well. [Tutorial quality guide](tutorial-quality-guide.md#design-the-learners-starting-state) · [E.30 acceptance evidence](../progress/E.30/tests/standalone-start.md)

### FR-26 — Select and replace local Oracle/APEX stacks

The Foundation Podman lab provides a standalone command to remove all owned Oracle/APEX stacks or selected stacks, including each removed stack’s persisted data. Under the Product Owner’s revised instruction of 13 December 2026, initialization creates only an absent selected stack. If any selected native resources already exist, it reports their native properties and available cached connection/password summary, identifies unverified/historical hints, and explains that explicit `--replace` is required. That informative path changes no stack resources. `--replace` recreates only the selected stack and its data, retaining other stacks; `--preserve-existing` and `--overwrite` are removed. A new named stack needs no preservation flag. All-stack deletion remains a separate explicit cleanup command.

The native installer installs requested supported Oracle Database and APEX releases with compatible ORDS. Native post-install verification precedes readiness claims. Generated defaults remain private in a mode0600 home cache. Each instance summary labels browser HTTP, Oracle Net database address, selected cache path/record and private account-retrieval commands without printing password values. Cached existing-stack hints alone do not prove installed versions, authentication or readiness. Users can update the cache after changing passwords manually.

Current acceptance distinguishes non-destructive existing/partial-stack reporting, absent-stack creation, explicit selected replacement, separate selective/all cleanup and retention of untargeted stacks/unrelated workloads. Historical [PBI-136](../BACKLOG.md#pbi-136-install-selected-oracle-database-and-apex-versions-on-podman) / [E.31](../PLAN.md#sprint-e31---install-and-replace-foundation-oracleapex-stacks-on-podman) qualification and closure retain their original contract; this later PO instruction supersedes its implicit all-stack replacement/preservation-option semantics. The [E.31 current operating decision](../progress/E.31/replace-contract-20261213.md) records the change and explicitly unrun checks. No independent-desktop tool installation or broader NFR-4 product acceptance is claimed.

## Quality requirements and initial release

**NFR-1 — Safety and access.** Keep services on loopback and secrets outside Git, artifacts and logs. Routine deployment uses dedicated schema credentials; SYSDBA is restricted to explicit platform provisioning/assessment. Use APEX authentication for the shared lab user role, authorization on page processes, server validation and escaped output. Fine-grained administrator/user roles, public registration and production authentication are excluded.

**NFR-2 — Reproducibility.** Pin tools and dependency checksums; state resource prerequisites and all operational steps. A post-merge archive is built once, qualified as exact bytes and promoted unchanged. PR candidate evidence is a separate gate. Initially support fresh installation and one explicitly declared additive upgrade path; an approved final version triple alone does not establish a supported starting baseline. Repeat deployment preserves existing row contents and migration identity. Export twice without edits and explain any nonsemantic differences.

**NFR-3 — Observable correctness.** Required checks fail with nonzero status and retained, redacted logs. Automate browser behavior checks separately from SQL and platform availability; manual review may supplement those checks. The concrete cases and commands are in the [test profile](test-profile.md); no throughput or production availability claim is required. The initial synthetic dataset is 20 history rows; pagination is checked with 21. Report observed runtime and resource use without inventing a performance service level.

**NFR-4 — Reproducible setup without hidden local state.** By Product Owner direction on 2026-11-03, an operator with repository access and documented infrastructure prerequisites must be able to run the supported workflows without copying another operator's files, machine paths, credentials or retained business data. Tools and required generated files must be prepared by declared setup steps; environment settings and credentials must come from the supported configuration platform and the new operator's authorized inputs. For GitHub workflows, use variables and encrypted secrets, generate private connection material in job temporary storage and remove it after execution. The checkout's ignored scratch directory is temporary only and must never be the source of persistent environment settings or runner registration; no machine-specific environment file is required. Acceptance requires an independent operator/clean-checkout run, including the wider lab/infrastructure prerequisites; [PBI-054](../BACKLOG.md#pbi-054-generate-the-complete-local-environment-from-a-fresh-checkout) retains that broader proof. The [current E.3 configuration](../progress/E.3/sprint_E.3_github_configuration.md) establishes the workflow boundary, not completion of all independent laboratory provisioning.

The Product Owner selected a temporary prepared-host credential accommodation
on 2026-11-04 in [R1-L1](../progress/E.3/sprint_E.3_handover_review-1-decisions.md#r1-l1--product-owner-policy-choice-required).
It permits only read-only interactive lookup of the existing E.1/E.2 record;
it does not satisfy NFR-4 or authorize new authoritative scratch state. GitHub
job configuration remains independent. Reconsider before new-host reproduction,
scratch cleanup or expansion; end it when a compliant source remedy is selected.

**NFR-5 — SQLcl PROJECT toolchain compatibility.** For each accepted Git state,
all SQLcl PROJECT processing—developer export/stage, verification, packaging and
deployment—must use the agreed SQLcl release recorded as `.sqlcl.version` in
`.dbtools/project.config.json` and the qualified full build declared by the
toolchain setup. Check the actual executable before processing; reject a
mismatch before source/distribution or target writes, with a nonzero result and
a clear diagnostic. Automated setup must pin the approved build and download
checksum. Retain actual release/build identity with execution evidence.

A newer client requires a reviewed toolchain upgrade: update project metadata
and developer/workflow setup together and validate export, stage, verify,
package, deployment, repeat deployment and retained data. Do not silently edit
the project version to suppress a mismatch. Resolve requirements from the Git
state being processed, including historical release tags. Several installed
SQLcl versions are allowed; arbitrary selection of the newest is insufficient.
The SQLcl tool version is distinct from the application's semantic version.

Native behavior observed in E.3: SQLcl 26.3 rejected export for a project
recording 25.4.1; matching SQLcl completed export. The native release check and
our production policy for qualified builds are distinct. See
[compatibility evidence](../progress/E.3/tests/native-sqlcl-version-compatibility.md),
[architecture](architecture.md#sqlcl-project-toolchain-compatibility) and
[acceptance checks](test-profile.md#sqlcl-project-toolchain-compatibility-nfr-5).
This requirement does not claim that the prototype implements every production
gate or has completed upgrade qualification.

**NFR-6 — Prefer Git tags for fixed revisions.** In operator-facing commands and walkthroughs, prefer a Git tag over a literal commit hash when the intended revision is fixed. Use an existing tag only when it resolves to the exact intended commit. A dedicated training tag can name a fixed point in the lesson history. Use branch refs for steps that intentionally follow a moving tip. Commit hashes may appear in provenance, diagnostic output and verification evidence. When fetching from multiple repositories, keep their tags separate if the same name can identify different commits.

For E.30, the receiving-range example uses the primary repository's `training/e30/receive-name-limit-base` tag for the pre-transfer base and `origin/receive-name-limit` for the fetched branch tip. The partner fetch maps its published `v1.0.0` to local `partner/v1.0.0` under FR-20. The primary `v1.0.0` and the partner tag identify different commits. Verify the training tag and the three receiving SQL commits from a fresh clone, and verify the tag-based command in both published modes. [E.30 walkthrough](../progress/E.30/sprint_E.30_user_manual.md#follow-both-linked-transfers-and-their-selected-order).

The initial release must satisfy UC-1 through UC-12 and FR-1 through FR-13, including the A/B/C multi-developer journey and exactly-one-winner Hello reservation race. These are core acceptance criteria, not optional enhancements. Priority is: version-compatible isolated deployment and history preservation; component behavior; repeatable reviewed release; failure/repair; independent reproduction. E.1 validates a thin architectural slice, and does not promise the full release. Exclude independent component deployments, multiple APEX apps per target, real personal data, destructive migrations, data export/import between targets, cloud targets, production backups, extra CI platforms, and optional analysis services. Deferred enhancements require a backlog decision.

## Assumptions and risks

**R-1 — Target collision or privilege leakage.** Schema/workspace separation shares one database and administrative boundary. E.1 must verify identity guards, application ID/alias mapping and absence of cross-schema access before promotion. The delivery operator owns the evidence; no physical isolation is claimed.

**R-2 — Partial deployment/data loss.** DDL and APEX imports may leave committed work. E.1 must retain a history sentinel across additive migration, repeat import, intentional failure and forward repair. The developer owns the repair design; destructive migration stays excluded.

**R-3 — Version and tooling mismatch.** SQLcl and compatible host Java are not ready. E.1 records exact versions and validates export/import, Liquibase, network authentication and failure propagation before prototype expansion.

**R-4 — Runner trust and availability.** A self-hosted runner can access local resources and stops when the Mac is unavailable. Limit it to trusted reviewed jobs, serialize writes and keep secrets scoped. The operator validates this before release; local execution is sufficient for the E.1 experiment only.

**R-5 — Infrastructure lifecycle reproducibility.** I.1 owns the infrastructure procedure in [docs/deploy.md](deploy.md), assessed on Podman 6.0.0, database 23.26.3.0.0, APEX 24.2.0 and ORDS 25.3.0.r2671248. Elaboration must take the procedure and supporting sources, validate/adapt provisioning and teardown, and record exact revisions/versions before claiming lifecycle reproducibility. Use scoped create/destroy operations as experiments require; preserve retained data, credentials and unrelated resources. A running instance is not a project prerequisite.

**R-6 — Legal and licensing assumptions.** This is a local synthetic-data lab. The operator must check the applicable Oracle image/tool and runner terms for their intended use and record provenance before redistributing a runtime or tool archive. Distribute project sources and instructions, not Oracle binaries or credentials. No legal suitability conclusion is claimed by this sprint.

**R-8 — Version drift and compatibility declarations.** A manually changed label or stale registry can misrepresent deployed code. E.1 must check source labels, artifact metadata and installed records together, reject unknown combinations, and demonstrate one accepted and one rejected Foundation/Hello/World set. The delivery operator owns the check; declarations need validation evidence.

**R-9 — Lost changes and false isolation.** Early component reservation must reject a competing task before editing and remain valid across capture/PR/delivery. Abandoned owners and out-of-tool edits need explicit recovery; reservation alone does not fence direct editors. Native Working Copy merges and Git merges have different semantics; shared schemas still expose colleagues to DDL. The developer/integration owner must demonstrate A developing Foundation, B and C independently developing Hello/World, early rejection when both request Hello, and deletion/dependency/migration handling. Out-of-tool same-page conflicts require controlled reconciliation rather than weakening the exclusive task-ownership rule. E.1 must validate identity normalization and a feasible task-area topology before promising isolated developer environments. Keep this risk open until actual APEX import and behavior evidence exists.

**R-10 — Drift, racing deployments and unsafe state recovery.** Delivery ownership and attempt evidence must exist before Foundation and survive its upgrades/imports; the selected implementation must preserve exclusion across DDL commits, subprocesses and disconnects. Initial assembly, verification permission and repair starting-state contracts require experiment evidence. A stale check, uncoordinated emergency editor or missing state guard can overwrite changes or expose a partial release. E.1 must prove unchanged-version App Builder drift, scoped database drift, rejection before writes, guarded concurrency, state inheritance, server enforcement and interrupted-deployment recovery. The operator owns the target baseline and recovery evidence. Fingerprint coverage and transition mechanics remain validation risks, not claimed controls.

**R-7 — Usability and scope growth.** Configuration semantics and one shared lab role are proposed decisions requiring Product Owner approval. Confirm them at this design gate; E.1 browser validation must expose confusing behavior.


**R-11 — Incomplete initial capture or developer baseline.** APEX export does not by itself establish a reproducible database/application system. The developer/reviewer must verify required object/static dependencies, consistent source identity, secret handling and a reconstruction from the candidate commit. Elaboration must validate onboarding and the branch-to-developer-area association alongside initial baseline capture, without claiming that a running source application or an export alone is the golden source.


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

## E.5 backend validation evidence

The [E.5 walkthrough](../progress/E.5/sprint_E.5_increment_demo.md) and [executed tests](../progress/E.5/sprint_E.5_tests.md) provide bounded Elaboration evidence for one Hello-entry page/API rule, real backend regression/coverage and independent fixtures. This SRS remains the production requirements authority; the experiment does not complete the broader authorization, concurrency or onboarding obligations.

## E.6 secure-contract evidence

The [E.6 walkthrough](../progress/E.6/sprint_E.6_increment_demo.md) and [tests](../progress/E.6/sprint_E.6_tests.md) provide bounded context/compatibility/transaction evidence. [Component contracts](component-contracts.md) own explicit version promises; this SRS remains the requirements authority. The synthetic permissions, trusted schemas and two selected interleavings do not complete general production authorization/concurrency or upgrade obligations.

## E.7 qualified experiment

[The E.7 walkthrough and deck](../progress/E.7/sprint_E.7_increment_demo.md) explain the bounded fresh-target upgrade/state/identity experiment; [its test report](../progress/E.7/sprint_E.7_tests.md) records passing A1/A2/A3 and full smoke/unit regression, HTTP stage checks and native Chrome visibility. [Implementation boundaries](../progress/E.7/sprint_E.7_implementation.md#finalization-and-qualified-boundaries) and [handover](../progress/E.7/sprint_E.7_handover.md) distinguish completed Elaboration criteria from production obligations. This experiment uses verified explicit SQL bundles; native SQLcl PROJECT production deployment requirements remain unchanged.

## E.9 validation evidence

The [E.9 implementation](../progress/E.9/sprint_E.9_implementation.md) and [verification](../progress/E.9/sprint_E.9_tests.md) record the bounded local capability service, report freshness and protected integration experiment. This document retains its existing requirements/design/test authority; the experiment does not assert GitHub or production identity/isolation qualification. See the [walkthrough](../progress/E.9/sprint_E.9_increment_demo.md) for reproducible operation.

## E.10 isolated execution experiment

The [E.10 design](../progress/E.10/sprint_E.10_design.md), [verification](../progress/E.10/sprint_E.10_tests.md) and [walkthrough](../progress/E.10/sprint_E.10_increment_demo.md) describe the local rootless-container experiment for PBI-072/073/074. Requirements remain owned by the SRS/backlog, architecture by this project's architecture document and operating steps by the walkthrough. This bounded result does not qualify production credentials, Oracle area isolation or hosted GitHub controls.


## E.11 reproducibility experiment

The [E.11 walkthrough](../progress/E.11/sprint_E.11_increment_demo.md) describes the selected clean-source container execution slice and pinned-tool cache measurements. [Verification](../progress/E.11/sprint_E.11_tests.md) distinguishes real container observations from synthetic integrity checks. [Handover](../progress/E.11/sprint_E.11_handover.md) records successful technical second-operator execution and its explicit nested-runtime limits. This experiment does not change the SRS product acceptance requirements, qualify fresh-host APEX/SQLcl delivery or establish hosted pipeline controls. PLAN owns assignment/status; the E.11 design owns this bounded experiment.

E.11 is closed after verified technical second-operator reproduction; see [closure](../progress/E.11/sprint_E.11_handover.md#sprint-closure). This accepts the bounded experiment, including its explicit nested-runtime limits, rather than full product deployment readiness.


## E.12 compatible Foundation experiment

The [E.12 walkthrough](../progress/E.12/sprint_E.12_increment_demo.md) owns operating steps for the isolated compatible-language and interrupted catch-up experiment. Its [design](../progress/E.12/sprint_E.12_design.md) records mechanism choices and requirement evidence; its [tests](../progress/E.12/sprint_E.12_tests.md) distinguishes real Oracle results from unverified production behavior. BACKLOG and PLAN retain requirement and lifecycle authority. This prototype does not replace the application-wide maintenance policy or qualify a production toolchain upgrade.


## E.13 Foundation bridge experiment

The [E.13 walkthrough](../progress/E.13/sprint_E.13_increment_demo.md) owns operating steps and the [design](../progress/E.13/sprint_E.13_design.md) owns the transactional bridge mechanism. [Verification](../progress/E.13/sprint_E.13_tests.md) and the [requirement checklist](../progress/E.13/sprint_E.13_remaining_work.md) record real Oracle outcomes, six passing gates and the lifecycle evidence. BACKLOG and PLAN retain acceptance and lifecycle authority. This isolated prototype does not qualify production rollout, caller discovery or E.14 component maintenance windows.


## E.14 component windows and architecture assessment

The [E.14 walkthrough](../progress/E.14/sprint_E.14_increment_demo.md) owns the separate-window laboratory journey; the [assessment](../progress/E.14/architecture_assessment.md) links accumulated risk evidence and proposes conditional Construction planning. The [checklist](../progress/E.14/sprint_E.14_remaining_work.md) distinguishes mandatory experiment criteria from implementation choices and unverified production behavior. Lifecycle Architecture acceptance remains a separate Product Owner decision.

## E.15 hosted validation

The [E.15 checklist](../progress/E.15/sprint_E.15_checklist.md) tracks PBI-083 acceptance, and the [draft walkthrough](../progress/E.15/sprint_E.15_increment_demo.md) explains the current hosted Oracle experiment and its limits. The corrected companion boundary verified real Oracle Testing, exact Review, ordinary protected merge and the assigned negative authority/freshness/cleanup cases. Lifecycle status is owned by PLAN and the closure record. This work does not change production requirements or qualify native SQLcl release delivery.
## E.16 evidence navigation

[PBI-084](../BACKLOG.md#pbi-084-validate-provenance-through-native-oracle-release-delivery)
and [PLAN E.16](../PLAN.md#sprint-e16---validate-provenance-through-native-oracle-release-delivery)
own this sprint's acceptance and assignment. The
[E.16 checklist](../progress/E.16/sprint_E.16_checklist.md) tracks evidence without
changing these product requirements. Native installation, upgrade, repeat and
provenance refusal have current native evidence in the linked checklist; all six gates pass and the sprint closure records Done.

## E.17 validation navigation

[PBI-085](../BACKLOG.md#pbi-085-reproduce-complete-native-delivery-on-a-clean-host) and [PLAN E.17](../PLAN.md#sprint-e17---reproduce-complete-native-delivery-on-a-clean-host) own this iteration's clean-host acceptance scope. Its [requirement-to-evidence ledger](../progress/E.17/sprint_E.17_checklist.md) distinguishes those requirements from fixture/host choices and current observations. The [architecture experiment](architecture.md#e17-clean-host-experiment) and [test profile](test-profile.md#e17-independent-host-reproduction) identify implementation and verification boundaries. Platform qualification and live demonstration are verified in the ledger; all selected gates pass, with lifecycle evidence linked from that ledger. These links do not amend the production requirements above.


E.17-specific [Product Owner amendment of 2026-11-26](../progress/E.17/sprint_E.17_acceptance_amendment.md) accepts Codex-driven automated clean-host reproduction without another external operator for PBI-085. This bounded sprint acceptance decision leaves the broader UC-6 and NFR-4 independent-operator requirements above unchanged.

## E.18 measurement navigation

[PBI-086 coverage](../progress/E.18/sprint_E.18_checklist.md) tracks the complete workload feedback and resource experiment assigned by PLAN. The SRS product requirements remain unchanged; measurements and runner recommendations require actual hosted evidence and do not establish broader production readiness.

## E.21 test-evidence elaboration

The [apxTest SRS](apx_test_SRS.md) serves as its development contract and consolidates the Product Owner's follow-up delivery scope and technical order. BACKLOG retains each acceptance criterion; the apxTest SRS does not establish implementation, production readiness or new sprint assignments.

PBI-089 criteria remain owned by the backlog. The [E.21 checklist](../progress/E.21/sprint_E.21_checklist.md) records execution coverage; [design](../progress/E.21/sprint_E.21_design.md) records implementation choices. Verified hosted/native test-evidence qualification is scoped to PBI-089; production acceptance remains a separate decision.

The [E.21 resumed corrections](../progress/E.21/sprint_E.21_corrections.md) address the existing PBI-089 committed-source and database/source-match requirements. They add no acceptance threshold. Earlier evidence cannot establish the corrected behavior; the correction record owns renewed verification and its limitations.

## Executing-tool evidence and validation refinement

[PBI-090](../BACKLOG.md#pbi-090-record-the-apxtest-version-in-test-evidence)
and [PBI-092](../BACKLOG.md#pbi-092-shorten-sprint-validation-while-preserving-required-coverage)
add tool attribution and deliberate validation requirements; their accepted
criteria remain in the backlog. The [E.22 design](../progress/E.22/sprint_E.22_design.md)
traces their implementation and [checklist](../progress/E.22/sprint_E.22_checklist.md)
tracks observed acceptance. Wider product requirements and Lifecycle
Architecture acceptance are not implied by this bounded increment.

## APEXlang research traceability

The [E.23 investigation](apexlang-investigation.md) maps all twelve use cases to published APEXlang capabilities and remaining qualification questions. It is research evidence and changes no accepted behavior or acceptance criterion.

## E.25 supporting replay evidence

The [five-story E.25 selection](../progress/E.25/story-selection.md) maps representative existing actor goals and source-format boundaries to classic historical records and actual APEXlang execution. [Requirements/evidence](../progress/E.25/requirements-evidence.md), [comparison](../progress/E.25/comparison.md) and [handover](../progress/E.25/sprint_E.25_handover.md) disclose exact scope and acceptance. The native mixed limitation answers only PBI-099/100's explicitly permitted experimental branch; it neither weakens FR-8 nor qualifies coexistence. Bounded reproduction does not establish NFR-4 independent-operator acceptance, full product use-case coverage or production toolchain adoption. This section adds evidence navigation and changes no requirement.

## Foundation macOS setup and lesson readiness increment

[PBI-137 and PBI-138](../PLAN.md#sprint-e32---prepare-macos-foundation-tools-and-verify-lesson-readiness) define the accepted E.32 increment for the developer journey (FR-11), native interfaces (FR-13), existing-stack preservation (FR-26), private configuration (NFR-4) and exact SQLcl source/build compatibility (NFR-5). [Design](../progress/E.32/sprint_E.32_design.md) owns mechanism choices; [requirement evidence](../progress/E.32/sprint_E.32_requirements_evidence.md) owns implementation/qualification status. Latest native tools do not override the selected Git state’s approved SQLcl release/build. This increment does not establish a toolchain upgrade, Windows/Linux readiness, separately hosted-stack setup or broader clean-OS production acceptance. The [operating reference](../progress/E.32/sprint_E.32_user_manual.md) keeps tool installation separate from database creation and live readiness.
