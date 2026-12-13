# Product Backlog

### PBI-001. Establish the product vision

Produce `README.md` as the accepted product vision, using the Product Owner’s stated intent. It must clearly state the intended user value, problem, outcome, and important constraints.

Test: Review confirms that the product vision is understandable, internally consistent, and accepted by the Product Owner.

### PBI-002. Derive the initial project plan from the vision

Create the project-specific roadmap and propose the next sprint from the accepted vision. The resulting work must be prioritized, outcome-oriented, and open to iterative refinement.

Test: Review confirms that the roadmap and proposed next sprint are traceable to the accepted vision and ready for Product Owner acceptance.

### PBI-003. Define system view and stakeholders

Define the system boundary, context, and stakeholders that shape the accepted vision.

Test: Review confirms that the system view and stakeholders are understandable and traceable to the vision.

### PBI-004. Define actors, use cases, and success criteria

Identify the actors and define representative end-to-end use cases and success criteria for the accepted vision.

Test: Review confirms that each use case has a clear actor, outcome, and success criterion.

### PBI-005. Materialize the Software Requirements Specification

Create `docs/srs.md` as the Software Requirements Specification for the agreed system boundary, stakeholders, use cases, success criteria, functional and non-functional requirements, release scope, constraints, assumptions, and risks.

Test: Review confirms that the SRS is understandable, testable, and traceable to use cases and the accepted vision.

### PBI-006. Establish and prioritize the Product Backlog

Establish and prioritize Product Owner-level product increments from the agreed requirements.

Test: Review confirms that the backlog is outcome-oriented, ordered, and traceable to requirements.

### PBI-007. Define the initial release scope

Select the smallest valuable initial release from the prioritized backlog, with acceptance criteria and explicit exclusions.

Test: Review confirms that the initial release scope has measurable acceptance criteria and explicit exclusions.

### PBI-008. Identify constraints, assumptions, and major risks

Identify material product, legal, technical, delivery, and usability constraints, assumptions, and risks affecting the initial release.

Test: Review confirms that significant risks have a planned mitigation or validation approach and assumptions are explicit.

### PBI-009. Materialize the candidate architecture

Create `docs/architecture.md` as a candidate architecture that supports the selected initial release and identifies assumptions requiring validation. Identify the architectural guidance needed to refine the later prototype work without inventing that work prematurely. Complete the project test profile with the selected toolchain's exact build and test commands before the Elaboration iteration starts.

Test: Review confirms that the candidate architecture addresses essential requirements and significant risks, and that the project test profile contains the exact commands required for the Elaboration iteration.

### PBI-010. Review the Inception baseline for consistency and viability

Review the vision and intended outcomes, `docs/srs.md`, `docs/architecture.md`, Product Backlog, and test profile as one coherent Inception baseline. Record the checkpoint requiring the next Elaboration iteration to refine the prototype PBI into independently reviewable work items from the accepted architecture.

Test: Review confirms that the baseline is internally consistent, viable, ready for Elaboration, and has the required prototype-refinement checkpoint.

### PBI-011. Build an executable architectural prototype

Build a focused executable prototype that exercises the initial release's architecturally significant paths without claiming to be production implementation.

Test: Review confirms that the prototype can be executed and covers the intended architectural paths.

### PBI-012. Validate critical technical assumptions and use cases

Use the prototype to gather evidence for the highest-risk technical assumptions and use cases.

Test: Review confirms that each significant assumption and use case has validation evidence or explicitly defined remaining work.

### PBI-013. Refine use cases and supplementary requirements

Refine the use cases and supplementary requirements when prototype evidence exposes gaps, constraints, or changed assumptions.

Test: Review confirms that refinements are traceable to prototype evidence and remain consistent with the accepted vision.

### PBI-014. Stabilize the architecture baseline

Formulate and stabilize the architecture baseline from prototype evidence.

Test: Review confirms that the baseline addresses the initial release and its significant risks.

### PBI-015. Assess the Lifecycle Architecture milestone

Decide whether the stabilized architecture is ready to support Construction. If it is not, identify the remaining Elaboration objective rather than asserting the milestone prematurely.

Test: Review confirms that the milestone decision has explicit supporting evidence and remaining objectives where needed.

### PBI-016. Create the Construction plan

Create the Construction plan from the validation evidence, including the updated backlog, delivery order, resource assumptions, and remaining risks.

Test: Review confirms that the Construction plan follows accepted decisions, unresolved risks, resource assumptions, and the milestone assessment.

### PBI-017. Deliver a repository and pipeline reference guide

Provide a consolidated guide explaining how shared application sources, developer work, release artifacts and deployment environments fit together. Keep it consistent with requirements, architecture, operator guidance and validation evidence, with navigable links between related documents. Distinguish implemented behavior from planned capabilities so people and agents can follow the delivery model reliably.

Test: Review confirms that the guide matches the selected pipeline, covers its supported paths and limitations, and has working reciprocal references to related guidance.

Status: Proposed

### PBI-018. Prove atomic task reservations under contention

Demonstrate that competing tasks cannot own the same component simultaneously. Cover complete scope expansion, interruption and safe reassignment so work cannot proceed under stale or partial authority.

Test: Demonstrate exactly one winner for synchronized conflicting requests, an unchanged rejected competitor and safe scope expansion and reassignment.

Status: Proposed

### PBI-019. Prove parallel component collaboration and integration

Validate independent Hello and World contributions from private developer areas through shared source control. Preserve both contributions while rejecting ownership violations, stale integration bases and unresolved shared-source conflicts.

Test: Demonstrate parallel contributions reaching one validated application with complete provenance, and rejection of conflicting or stale candidates.

Status: Proposed

### PBI-020. Complete APEX capture and reconstruction validation

Establish the supported capture and reconstruction contract across private application identities, page deletion and shared definitions. Extend the current replacement-identity experiment to the application settings and user state explicitly supported by the release.

Test: Demonstrate equivalent supported definitions and retained user state after reconstruction and repeat import, with missing dependencies and identity collisions rejected.

Status: Proposed

### PBI-021. Complete release admission and promotion negative coverage

Complete validation of the immutable release admission contract beyond the demonstrated delivery path. Ensure changed artifacts, stale candidate evidence, missing integration evidence and unsupported starting states cannot be promoted.

Test: Demonstrate each invalid release case rejects before target mutation and an unchanged accepted artifact repeats safely.

Status: Proposed

### PBI-022. Prove deployment ownership and maintenance fencing

Validate exclusive deployment authority across competing attempts, commits, interrupted controllers and stale workers. Ensure ordinary requests and existing sessions remain blocked throughout maintenance and verifier permissions expire before publication.

Test: Demonstrate one authorized writer, rejected stale attempts and blocked ordinary mutations throughout installation, interruption and verifier revocation.

Status: Proposed

### PBI-023. Detect schema drift and reconcile unauthorized changes

Extend drift protection to the database definitions included in the supported release. Preserve unexpected changes for an operator decision and require reviewed reconciliation or restoration before deployment resumes.

Test: Demonstrate manual schema changes and supported application changes are identified before deployment writes, with explicit reconciliation restoring a validated baseline.

Status: Proposed

### PBI-024. Validate recovery beyond the selected additive failure

Define the additional partial deployment states that can be safely resumed or repaired beyond the demonstrated additive-index failure. Preserve committed work and history while keeping unknown, incomplete or changed observations blocked.

Test: Demonstrate approved recovery for each newly supported partial state and refusal of unsupported or interveningly changed states without data loss.

Status: Proposed

### PBI-025. Restrict privileges and protect deployment credentials

Define the minimum authority and credential lifecycle required before the lab becomes a shared delivery service. Separate infrastructure administration from routine provisioning and deployment, retaining auditable authorization boundaries.

Test: Demonstrate routine operations succeed with their assigned privileges while unauthorized administration, credential access and cross-area mutations are denied.

Status: Proposed

### PBI-026. Minimize gateway exposure for shared hosting

Define the required gateway features and access restrictions before exposing the application beyond the private lab. Disable or restrict unused entry points while preserving the supported APEX runtime and administration paths.

Test: Verify only approved gateway features and identities remain accessible in the selected shared-hosting profile.

Status: Proposed

### PBI-027. Unify delivery environment configuration

Consolidate the authoritative environment definitions used by provisioning, delivery and operating guidance. Prevent divergent mappings from directing an operation toward the wrong schema, workspace or application.

Test: Demonstrate all supported operations use consistent validated mappings and reject conflicting environment definitions before mutation.

Status: Proposed

### PBI-028. Extend supported release and toolchain profiles

Define compatibility and qualification rules when another component release or Oracle toolchain is selected. Keep unsupported combinations blocked and require contract evidence before widening the currently supported version sets.

Test: Demonstrate an additional selected profile qualifies its supported starts and rejects incompatible component or toolchain combinations.

Status: Proposed

### PBI-029. Strengthen automation failure diagnostics

Make automation outcomes dependable when Oracle clients produce diagnostics that do not match the current error patterns. Retain actionable context while ensuring client completion messages cannot conceal failed operations.

Test: Demonstrate representative client and server failures return nonzero with an actionable operation-specific error and prevent subsequent mutation.

Status: Proposed

### PBI-030. Automate source validation in hosted CI

Run the database-independent source and script checks on the candidate revision in hosted automation. Make results visible to reviewers and invalidate them when the candidate or required integration base changes.

Test: Demonstrate a clean candidate passes, a deliberately broken candidate fails and changed revisions cannot reuse stale validation results.

Status: Proposed

### PBI-031. Establish independent release validation provenance

Provide independently verifiable evidence binding a release to the reviewed source and validation environment before shared automated promotion. Prevent a deployment actor from substituting self-asserted or modified integration evidence.

Test: Demonstrate promotion validates the evidence issuer and artifact binding and rejects altered, unauthorized or mismatched attestations.

Status: Proposed

### PBI-032. Resolve repository licensing and reference distribution

Decide and document the repository reuse license and the distribution treatment of third-party reference material. Make public reuse conditions clear and ensure distributed material has an approved basis or is replaced by an authoritative reference.

Test: Review confirms explicit repository reuse terms and approved distribution treatment for every retained third-party reference.

Status: Proposed

### PBI-033. Validate an additional infrastructure host platform

Establish a reproducible infrastructure path when a host platform beyond macOS Apple Silicon is selected. Include the complete database, APEX and gateway environment rather than treating a database container alone as equivalent.

Test: Demonstrate the selected additional platform completes clean provisioning and the supported delivery checks with its constraints documented.

Status: Proposed

### PBI-034. Automate application browser acceptance checks

Validate the user-visible application behavior through browser interaction in addition to SQL and runtime API checks. Cover supported account roles, validation, escaped content, history navigation and upgrade behavior.

Test: Demonstrate browser checks pass for the supported release and detect a deliberately broken greeting, authorization or history interaction.

Status: Proposed

### PBI-035. Validate adoption of an existing APEX application

Establish the optional future path from an existing application to an accepted source-controlled baseline. Capture required dependencies and provenance while excluding secrets and business data and preserving uncaptured work.

Test: Demonstrate controlled reconstruction of an adopted application and rejection of incomplete capture, unsafe overwrite or unverified source state.

Status: Proposed

### PBI-036. Define Oracle lifecycle use-case coverage

Extend the laboratory scenarios with the actor journeys presented in the Oracle lifecycle paper. Require traceability from every scenario in both Oracle-style iterations to exact paper pages and applicable version-specific Oracle documentation, with observed evidence and explicit scope decisions. Distinguish documented recommendations from project extensions so native tool adoption does not silently weaken existing acceptance criteria.

Test: Review complete bidirectional scenario-to-paper-and-Oracle-documentation coverage for both iterations, with assigned outcomes, evidence requirements and approved dispositions for deviations or exclusions.

Status: Proposed

### PBI-037. Establish native Oracle source capture and staging

Make application and database changes reviewable and reconstructible through the Oracle-recommended project lifecycle. Preserve complete dependencies, stable identities and intentional data changes without maintaining a competing source or migration authority.

Test: Demonstrate initial capture, a subsequent application and database change, reviewed distribution changes and reconstruction with consistent source identity.

Status: Proposed

### PBI-038. Deliver native Oracle release artifacts

Reproduce the initial release and compatible Hello upgrade using Oracle-recommended release and deployment capabilities. Qualify and promote the same artifact while retaining source identity, supported starting states and existing user data.

Test: Demonstrate fresh installation, baseline upgrade and safe repeat using one qualified native artifact per release, with unchanged prior data and traceable results.

Status: Proposed

### PBI-039. Demonstrate native team-centric APEX collaboration

Show a small team completing a fix in shared development using native page coordination and isolated working changes. Include refresh, comparison, integration and abandonment so developers understand when this approach fits and where schema isolation stops.

Test: Demonstrate competing page access, an isolated fix refreshed and merged into Main, and discarded experimental work without unintended application or data changes.

Status: Proposed

### PBI-040. Measure PL/SQL regression coverage with utPLSQL

Make business-logic regression results and measured code coverage available for the laboratory releases. Use uncovered behavior to improve the tests and make failures visible to release reviewers.

Test: Demonstrate a detected regression, archived test and coverage reports with an explicit denominator, and improved coverage after adding a missing test.

Status: Done

### PBI-041. Demonstrate Oracle-recommended application quality audits

Expose application quality, security and performance findings before release using the audits described in the Oracle paper. Show how a developer investigates and corrects a finding, with unavailable or optional external products clearly distinguished from executed checks.

Test: Demonstrate repeatable built-in audits and code inspection detecting a controlled finding, its correction and retained results with stated tool coverage.

Status: Proposed

### PBI-042. Synchronize central development after accepted merges

Keep the central development application aligned with the accepted source revision after a feature is integrated. Make stale builds and unexported work visible so synchronization cannot silently overwrite another developer contribution.

Test: Demonstrate an accepted merge reflected in central development and a blocked stale or unsafe refresh with pending work preserved.

Status: Done

### PBI-043. Operate the Oracle lifecycle automation pipelines

Automate the paper’s source-to-release and build-test-deploy journeys with reviewable run history and downloadable artifacts and test results. Failed tests must stop downstream deployment, while a changed candidate requires fresh validation.

Test: Demonstrate successful runs of both journeys and a failing test that blocks deployment, with attributable source, artifact and archived reports.

Status: Proposed

### PBI-044. Demonstrate native mini-app component reuse

Show the paper’s optional modular application pattern separately from the single-application greeting release. Explain shared component subscriptions, controlled propagation and seamless authenticated navigation without presenting them as independent versioning of page groups.

Test: Demonstrate a common component subscribed by two mini apps, publish and refresh behavior, and authenticated navigation across the applications.

Status: Proposed

### PBI-045. Preserve scenario protections around native Oracle delivery

Retain the demonstrated incompatible-upgrade rejection, live application drift protection and inspected additive-failure repair when adopting the native lifecycle. Identify which protections Oracle supplies and justify any remaining project-specific control with observed evidence.

Test: Demonstrate the three protection scenarios with native release artifacts, preserved prior data and failure evidence, and refusal of an interveningly changed repair state.

Status: Proposed

### PBI-046. Compare and independently reproduce the Oracle-style laboratory

Let another operator reproduce the Git-based Oracle-style exercise and compare it with both the earlier custom prototype and the APEX-native exercise. Require paper and version-specific Oracle-documentation traceability alongside matched scenario results, operating effort and remaining gaps. Preserve historical evidence and provide a decision-ready recommendation without assuming which approach should win.

Test: Demonstrate independent reproduction and review a three-approach comparison with source-backed Oracle conformance, attributable results, comparable measurements, limitations and an explicit Product Owner decision record.

Status: Proposed

### PBI-047. Compare APEX-native delivery with the earlier prototype

Provide an evidence-based comparison of the APEX-native exercise with the earlier custom delivery prototype before accepting the native iteration. Map the scenarios to the Oracle paper and applicable Oracle documentation and explain observed benefits, limitations and remaining custom responsibilities. Preserve absent historical measurements as unknown rather than assuming improvement.

Test: Review matched scenario evidence, Oracle traceability, operating and maintenance measures, limitations and a decision-ready recommendation at the APEX-native iteration handover.

Status: Proposed

### PBI-048. Prove an available compatible Foundation extension

Extend Foundation from 1.0.0 to 1.1.0 with optional greeting-language support while preserving the existing public contract and legacy behavior. Cover both the PL/SQL interface and database schema so unchanged Hello and World consumers continue reading and writing throughout deployment and data migration. Preserve existing history and configuration, and demonstrate recovery from an interrupted upgrade without interrupting supported consumers.

Test: Demonstrate continuous successful legacy reads and writes during upgrade and recovery, correct optional-language behavior after upgrade, and preserved history and configuration.

Status: Done

### PBI-049. Prove an available breaking Foundation transition

Introduce a Foundation 2.0.0 public contract requiring greeting templates and structured parameters in place of arbitrary-text submission, following the compatible Foundation extension. Keep the legacy 1.x contract operational while Hello and World adopt the new contract independently, including simultaneous reads and writes against the evolving database schema. Preserve previously recorded greetings and configuration, and establish the supported return to legacy operation after new-contract writes before retiring legacy support.

Test: Demonstrate continuous successful old and new contract traffic with one consumer migrated and the other unchanged, preserved data through interruption and return to legacy operation, and legacy retirement only after all old callers have left.

Status: Done

### PBI-050. Prove an in-place Foundation upgrade with component windows

Upgrade the existing Foundation deployment from 1.1.0 to the breaking 2.0.0 contract across its PL/SQL API and database schema while preserving history and configuration. Keep Hello and World using Foundation 1.1.0 until each moves to Foundation 2.0.0 during its own maintenance window. Limit unavailability to the component being migrated while the other continues reading and writing, including during the interval when they use different Foundation versions. Establish safe recovery from an interrupted component migration without disrupting the other component.

Test: Demonstrate separate Hello and World maintenance windows in the existing deployment, uninterrupted reads and writes by the other component, correct operation against Foundation 1.1.0 and 2.0.0 during coexistence, and preserved data through migration and interrupted-migration recovery.

Status: Done

### PBI-051. Assess the E.1 delivery approach against Oracle lifecycle guidance

Assess the existing E.1 delivery approach against the supplied Oracle APEX lifecycle guidance to establish an evidence-backed evolution direction. Distinguish technology limitations, implementation gaps and project policy conflicts, using focused exercises where needed to demonstrate problems or solutions. Produce traceable gap findings, proposed backlog items and a dependency-ordered roadmap toward the Oracle-recommended approach, with explicit evidence for blockers and justified deviations. Present the findings and required exercises through a reproducible walkthrough on the current E.1 technology.

Test: Review source-linked gap findings and blocker evidence through the walkthrough, reproduce required exercises and verify that proposed follow-up items and roadmap decisions follow the findings.

Status: Done

### PBI-052. Define semantic versioning rules for component contracts

Define the observable interfaces and compatibility promises of APEX and database components, and map changes to major, minor and patch version increments. Cover consumer-facing behavior, shared definitions and retained-data expectations so developers can classify breaking changes, compatible extensions and compatible fixes consistently. Connect these rules to component version and dependency declarations understood by the delivery toolchain without requiring automatic inference from code changes.

Test: Review representative APEX and database changes, including shared LOV changes, and demonstrate justified major, minor and patch classifications against explicit component contracts and consumer compatibility expectations.

Status: Done

### PBI-053. Prove a simple Git-based development-to-release journey

Demonstrate a small architecture prototype in which a developer's Working Copy change becomes reviewed Git source and a deployer explicitly initiates its release. Keep pull-request integration separate from deployment so accepted changes can be released deliberately. Use one understandable happy path to establish feasibility and identify remaining architectural risks before completing the delivery solution.

Test: Demonstrate one Working Copy change through a manually opened pull request, accepted merge and manually triggered release to a lab target, with visible application behavior and traceable source and artifact evidence.

Status: Done

### PBI-054. Generate the complete local environment from a fresh checkout

Enable any operator with repository access and the documented prerequisites to generate every local file required to prepare and run the supported laboratory and workflows from a fresh checkout. Use declared platform configuration and reproducible tool/connection setup, with persistent infrastructure registration managed outside temporary checkout state. Do not require machine-specific environment files or copy another operator's private files, paths or retained lab. Obtain secrets and account authorization from the operator through documented inputs and keep them private; generate fresh local state rather than requiring another operator's credentials or business data.

Test: Demonstrate an independent operator starting from a fresh checkout with no local state, obtaining configuration through the supported platform, generating required temporary files through documented setup steps, and completing the supported walkthrough and workflow with newly supplied credentials and no copied private files or machine-specific environment files.

Status: Proposed

### PBI-055. Reduce repeated pipeline toolchain setup

Reduce deployment and qualification startup time and repeated tool downloads while preserving reproducible execution with the approved Java and SQLcl versions. Keep tool integrity and project compatibility checks effective when tools are reused or upgraded. Preserve private per-job connections and credentials independently of reusable tool installations.

Test: Compare cold and repeated runs with recorded setup duration and download volume, demonstrate reduced repeated setup, and verify incompatible or altered tools are rejected without retaining credentials between jobs.

Status: Proposed

### PBI-056. Provide isolated APEX environments for Git feature branches

Let developers obtain and retire private APEX development environments associated with their Git feature branches. Isolate application and database changes from shared development and other branches while preserving accepted source identity and keeping private credentials and business data out of shared artifacts.

Test: Demonstrate two independently prepared branch environments, isolated application and database changes, refresh from accepted source and retirement of one environment without changing the other or shared development.

Status: Proposed

### PBI-057. Show the deployed release identity in APEX

Let operators and users identify the installed application release from the APEX application and reconcile it with the selected Git release and deployment evidence. Keep displayed application metadata consistent through installation, upgrade and repeat deployment without confusing application release identity with independently versioned component contracts.

Test: Demonstrate that the APEX display and application metadata identify the selected release after installation, upgrade and repeat deployment and match its source and deployment receipt.

Status: Done

### PBI-058. Fix E.3 omission of native SQLcl project release

Correct the E.3 release journey, which packages the staged distribution without native SQLcl project release freezing. Use project release to establish a versioned native distribution before artifact generation, while keeping GitHub versioning consistent with the native release identity. The Product Owner identified this omission as a defect on 2026-11-05; preserve historical E.3 evidence and qualify the corrected release artifacts with existing data retained.

Test: Demonstrate native project release freezing before artifact generation, matching Git and native release versions, and successful installation, upgrade and repeat deployment of the resulting artifact with preserved existing data and traceable evidence.

Status: Done

### PBI-059. Require pull requests for target-product release preparation

Require reviewed pull requests for native release-generated distribution and metadata changes in the target product, with no direct changes to the protected main branch. The E.3 prototype follows the Oracle paper's simpler release-on-main example, which the Product Owner permits for the prototype but considers unsuitable for the target product's PR-only policy. Preserve native SQLcl release preparation while ensuring published versions and artifacts identify the accepted post-review revision.

Test: Demonstrate native release changes reviewed and validated through a pull request before merge, blocked direct writes to main, and release tags and artifacts bound to the accepted merged revision.

Status: Proposed

### PBI-060. Present multi-developer SQLcl changes in one release

Provide a reproducible walkthrough showing three developers independently staging their changes with SQLcl PROJECT and choosing whether to join a later announced release. Make the selected A/C contributions visible in one numbered release and preserve B's deferred work for a later release so the team understands selective collaboration. Explain shared changelog conflicts and dependencies without implying that independently staged changes are automatically compatible.

Test: Demonstrate three attributable contributions staged independently in parallel, A/C opting into and being admitted to a later announced release and delivered together in one numbered native SQLcl release, with B excluded and preserved and changelog coordination and dependencies explained.

Status: Done

### PBI-061. Validate extraction of one page rule into a package API

Validate whether one existing greeting rule can be shared by its page and backend callers without changing accepted behavior. Keep the experiment limited to one operation, including its item-specific feedback and required data constraints.

Test: Demonstrate equivalent before/after page outcomes, direct rejection of invalid API input without unintended writes, and manual verification of the selected page mapping.

Status: Done

### PBI-062. Validate independent and repeatable backend fixtures

Establish which fixture and cleanup approaches keep a small backend suite independent of execution order and retained laboratory data. Include ordinary rollback and one committed or structural side effect so the limits of automatic rollback are observable.

Test: Demonstrate repeat and reordered runs with controlled time and locale, unchanged unrelated records, explicit cleanup of the selected nonrollback effect, and exclusion of test-only objects from release contents.

Status: Done

### PBI-063. Validate APEX session and country authorization test boundaries

Determine how session-dependent backend behavior can be tested with declared identity and country context while ordinary rules remain session-independent. Use synthetic country permissions and retain separate manual checks for authentication and page submission.

Test: Demonstrate allowed and denied country access, rejected cross-country writes, failed initialization propagation, session cleanup, and a recorded manual authentication/page check distinct from session creation.

Status: Done

### PBI-064. Validate executable compatibility of component contracts

Validate whether documented component contracts and consumer tests distinguish compatible fixes and additions from breaking behavior. Keep one whole-application deployment while separating component contract versions from migration and application release identities.

Test: Demonstrate passing existing consumers for a compatible change and detected incompatible results, errors, transaction behavior or calls, with justified version classifications and a callable deprecated interface.

Status: Done

### PBI-065. Validate deployed database state after a representative upgrade

Determine whether a small set of explicit database-state assertions detects a wrong deployment even when migration history appears complete. Rehearse one supported previous-release upgrade with synthetic retained data and post-upgrade behavior checks.

Test: Demonstrate detection of selected wrong column, constraint, grant, invalid-object and reference-data states, plus preservation and passing contracts after the supported upgrade.

Status: Done

### PBI-066. Prototype testing of the integrated pull-request candidate

Validate an end-to-end test path for the code proposed for integration rather than relying on layout checks or retained release evidence. Keep the experiment to one candidate and one laboratory target with attributable preparation, deployment and backend results.

Test: Demonstrate a passing integrated candidate and injected migration, compilation, state and assertion failures that prevent Testing success, with cheap checks stopping expensive dependent work.

Status: Done

### PBI-067. Validate fail-closed test-plan and result aggregation

Determine whether an explicit required plan prevents missing work from appearing successful. Keep applicability and evidence decisions outside the authority of the candidate being tested, including controlled handling of disabled or flaky mandatory coverage.

Test: Demonstrate rejection of empty mandatory suites, absent reports, unknown policy, weakened candidate policy and skipped, neutral, cancelled or failed mandatory work while preserving the original failure through reporting.

Status: Done

### PBI-068. Validate agent-generated pull-request context against the diff

Evaluate whether the developer agent can produce useful pull-request context grounded in the actual proposed change and available evidence. Include a scope change and developer annotations so unsupported success claims and lost context are visible.

Test: Demonstrate initial and refreshed summaries checked against the real diff, retained developer annotations, explicit test states and limitations, and correction of a deliberately unsupported claim.

Status: Done

### PBI-069. Prototype validation of developer-supplied AI review evidence

Validate the smallest review-evidence process that accepts the developer choice of agent while checking completion against an agreed policy. Keep reports outside the source branch and distinguish validated process evidence from independent approval or proof that all defects were found.

Test: Demonstrate a real agent report accepted for the declared revision and rejection of missing assessments, unauthorized submission, unknown severity, unresolved blockers and acknowledgement-only dismissal without changing the reviewed source.

Status: Done

### PBI-070. Validate review freshness through source and report changes

Determine whether review authorization remains bound to the exact source, base, policy and immutable report revision as events arrive. Exercise a bounded set of concurrent changes rather than assuming that successful validation remains current.

Test: Demonstrate invalidation after head or base changes, report editing, withdrawal or deletion and a change during publication, with retrievable accepted evidence and no stale Review success authorizing the changed candidate.

Status: Done

### PBI-071. Validate combined merge controls and their trust boundaries

Evaluate whether Testing and Review together control ordinary integration for the current candidate in a disposable repository. Include authorized exceptions and conditional merge-queue behavior without treating configured branch rules as proof that mandatory work ran.

Test: Demonstrate ordinary merge refusal for missing, stale or nonpassing evidence, wrong publishers, unresolved conversations and unauthorized direct writes, plus recorded bypass and independent-approval behavior where selected.

Status: Done

### PBI-072. Validate separation of proposed code and privileged validation

Test whether candidate execution, review publication and release authority can be separated with a minimal laboratory permission set. Use synthetic secret markers and adversarial input to expose leaks or unintended command execution without accessing production.

Test: Demonstrate denied privileged access from an untrusted candidate, inert review command text, protected validator-policy changes, and no marker in retained logs, reports or caches.

Status: Done

### PBI-073. Validate concurrent PR isolation and superseded-run cancellation

Determine whether two candidate streams can test concurrently without sharing mutable fixtures or overwriting each other’s authoritative results. Include duplicate events, a superseded candidate and an independent release stream.

Test: Demonstrate isolated data and external effects, cancellation of obsolete work only for its own PR, deduplicated authoritative results, a permitted deliberate retry and refusal of stale completion.

Status: Done

### PBI-074. Validate bounded waits and cleanup after interrupted testing

Evaluate how a small test run terminates and reclaims its resources when services hang or execution is interrupted. Distinguish transient infrastructure retries from assertion failures and make cleanup failure and orphan recovery visible.

Test: Demonstrate finite failure for unavailable services, bounded transient retries, no assertion retry-until-green, and scoped reclamation after success, failure, timeout, cancellation and forced termination without removing another run’s resources.

Status: Done

### PBI-075. Compare reproducible runner setup and feedback latency

Measure whether reusable pinned tools and optional dependency caches improve feedback for a representative laboratory workload. Compare the single-runner baseline with an additional worker only when measured savings and fixture isolation justify it, retaining the same mandatory validation.

Test: Demonstrate cold and warm measurements with sample counts and median/p95 phase times, wrong-version and corrupt-cache rejection, clean-cache success, and a justified runner/cache choice with proposed experimental budgets.

Status: Done

### PBI-076. Validate test selection and execution cadence

Determine whether a small trusted behavior inventory selects the necessary suites for pull requests, broader scheduled checks and release candidates. Expose unknown impact and changed migration or contract scope rather than silently omitting required checks.

Test: Demonstrate attributable PR, scheduled and prerelease executions, fallback for unknown impact, mandatory migration/contract inclusion and visible rejection or governed follow-up for disabled critical coverage.

Status: Done

### PBI-077. Validate release identity across artifacts and evidence

Validate a single trace from an application release to exact source, component contracts, migrations, configuration and test evidence. Keep released contents immutable and verify actual target state rather than inferring it from recorded versions.

Test: Demonstrate reconstruction of one release’s identities and evidence, rejected artifact or report substitution, explicit missing-evidence failure, and safe repeat of the supported deployment.

Status: Done

### PBI-078. Reproduce one validated delivery slice without retained host state

Determine which hidden host assumptions prevent a second operator from reproducing one selected laboratory journey. Limit the experiment to that slice with newly supplied private access and no copied credentials or retained business data.

Test: Demonstrate the selected source-to-result journey from a clean checkout with declared inputs, or reproduce and explain the blocker with a bounded remedy and an explicit unsupported-path decision.

Status: Done

### PBI-079. Validate transaction and competing-request behavior

Evaluate one component operation under competing sessions and partial failure against its documented transaction ownership. Make duplicate-request handling, committed side effects and rollback boundaries observable without claiming general concurrency safety.

Test: Demonstrate the selected interleavings, a rejected or safely handled duplicate request, preserved invariants and no unintended partial business change under the declared transaction contract.

Status: Done

### PBI-080. Assess validation evidence and the Construction entry decision

Synthesize the experiments into an evidence-backed recommendation for the reusable APEX delivery product. Identify accepted decisions, disproved assumptions, untested cases and prioritized production work without treating completed experiments as production acceptance.

Test: Review traceable results for each targeted design risk, explicit remaining blockers and conditional cases, and a proposed Construction sequence with a separate Product Owner Lifecycle Architecture decision.

Status: Done

### PBI-081. Validate migration catch-up while legacy writes continue

Isolate the risk of losing or overwriting live changes while preparing a new Foundation data representation. Keep existing consumers on the legacy contract during a bounded backfill and catch-up experiment with interrupted execution.

Test: Demonstrate attributable concurrent insert, update and delete capture, restart without newer-data overwrite, preserved identifiers and no missing or duplicated accepted changes at the selected cutover boundary.

Status: Done

### PBI-082. Validate dual-write failure and mixed-version data visibility

Determine whether the proposed compatibility bridge preserves consistent shared data when legacy and new consumers write through different contracts. Exercise a failure between corresponding writes and return to legacy operation after new-contract writes before attempting full consumer migration.

Test: Demonstrate either the declared consistency and recovery outcomes or a reproducible counterexample, including partial-write failure, old/new read visibility and the supported limits on return to legacy operation.

Status: Done

### PBI-083. Validate integrated GitHub and Oracle execution

Validate the combined candidate-testing, review and isolated-execution journey on GitHub with real Oracle execution. Establish whether the intended hosted trust boundary preserves validation authority and freshness under concurrent changes and interrupted runs. For this item's YOLO sprint, the Product Owner explicitly grants Codex full permission to create, configure and use the temporary GitHub repository named APEX_CICD_${sprint}, substituting the assigned sprint ID, including pushing branches and tags, opening and merging pull requests, running workflows and publishing sprint artifacts without further Product Owner confirmation. This authorization covers sprint-related operations in that temporary repository and does not grant push permission to the main APEX_CICD repository or unrelated repositories.

Test: Demonstrate an accepted candidate reaching ordinary merge, with stale evidence, unauthorized publication, cross-candidate access and interrupted cleanup unable to authorize an invalid merge or damage another run.

Status: Done

### PBI-084. Validate provenance through native Oracle release delivery

Establish complete release traceability through the native SQLcl PROJECT lifecycle, connecting reviewed source, release preparation, qualified artifacts and observed deployment state. Preserve existing data and require the approved toolchain for every processed Git state. For this item's YOLO sprint, the Product Owner explicitly grants Codex full permission to create, configure and use the temporary GitHub repository named APEX_CICD_${sprint}, substituting the assigned sprint ID, including pushing branches and tags, opening and merging pull requests, running workflows and publishing sprint artifacts without further Product Owner confirmation. This authorization covers sprint-related operations in that temporary repository and does not grant push permission to the main APEX_CICD repository or unrelated repositories.

Test: Demonstrate native installation, upgrade and safe repeat with verifiable source-to-target provenance, and rejection of substituted artifacts, mismatched evidence and incompatible tool versions before target mutation.

Status: Proposed

### PBI-085. Reproduce complete native delivery on a clean host

Reproduce the supported Oracle Database, APEX, ORDS and native delivery journey on a genuinely clean host; by explicit Product Owner amendment on 2026-11-26, Codex-driven automated reproduction satisfies E.17 without another external operator. Require declared prerequisites and newly supplied private inputs so retained laboratory state cannot conceal missing dependencies. For this item's YOLO sprint, the Product Owner explicitly grants Codex full permission to create, configure and use the temporary GitHub repository named APEX_CICD_${sprint}, substituting the assigned sprint ID, including pushing branches and tags, opening and merging pull requests, running workflows and publishing sprint artifacts without further Product Owner confirmation. This authorization covers sprint-related operations in that temporary repository and does not grant push permission to the main APEX_CICD repository or unrelated repositories.

Test: Demonstrate provisioning, application access, native installation, upgrade and repeat deployment on an independent host, with preserved test data and documented inputs, tool identities and cleanup.

Status: Proposed

### PBI-086. Measure complete pipeline feedback and runner capacity

Measure feedback time and resource demand for the integrated JDK, SQLcl, utPLSQL and Oracle workload. Establish defensible runner and caching recommendations while preserving mandatory validation and candidate isolation. For this item's YOLO sprint, the Product Owner explicitly grants Codex full permission to create, configure and use the temporary GitHub repository named APEX_CICD_${sprint}, substituting the assigned sprint ID, including pushing branches and tags, opening and merging pull requests, running workflows and publishing sprint artifacts without further Product Owner confirmation. This authorization covers sprint-related operations in that temporary repository and does not grant push permission to the main APEX_CICD repository or unrelated repositories.

Test: Report declared sample counts, cold/warm phase timings, median/p95 feedback, queue delay and resource use under serial and concurrent workloads, with a justified capacity recommendation and explicit measurement limits.

Status: Proposed

### PBI-087. Provide JavaScript support checks as catalogued GitHub Actions

Inventory the existing Python support scripts used by delivery workflows and convert their supporting checks to reusable JavaScript GitHub Actions, removing the migrated checks' Python dependency. Provide a discoverable catalogue describing each action's purpose, inputs, outputs, failure behavior and usage, with explicit dispositions for scripts outside this scope and preserved historical evidence. Keep workflow orchestration in GitHub Actions and native release operations in SQLcl PROJECT, reuse existing native capabilities, and replace the documented optimization-sensitive provenance assertions with checks that cannot be disabled by runtime optimization.

Test: Demonstrate every inventoried in-scope check through its catalogued action in a real GitHub workflow without Python, with passing valid cases, rejected malformed or missing inputs and source, artifact and tool mismatches before target mutation, plus passing applicable acceptance and regression tests and documented scope dispositions.

Status: Proposed

### PBI-088. Verify multiple feature staging with UI and database changes

Extend the E.4 experiment with three developers independently delivering features that each include APEX UI and database changes, so multiple staging is verified with executable database migrations. Declare each developer's exact set of tables before work begins and require pairwise non-overlapping table changes, with each feature independently testable by a pipeline. Verify selected contributions retain their separate native SQLcl staging directories and execute together in one numbered release, while deferred work remains intact. This experiment verifies multiple staging and release assembly; conflict detection and resolution are outside its scope.

Test: Demonstrate three independently staged UI and database features with explicit disjoint table sets and passing pipeline tests for each, then release A/C together with both database migrations and UI behavior verified, B excluded and preserved, existing data retained and repeat deployment safe.

Status: Proposed

### PBI-089. Provide apxTest for single-change and bulk test verification

Provide apxTest so developers can test one APEX/database change and senior developers and pipelines can execute and verify the complete tests for an integrated or release candidate. Support native utPLSQL tests and suites, explainable change-based selection and evidence bound to the complete relevant source dependencies, accepting unrelated edits while rejecting stale, incomplete or altered evidence. Deliver JavaScript/Node.js utilities with a GitHub Actions verifier wrapper usable locally and in workflows without requiring Python or AI, keeping utPLSQL, Git, GitHub Actions and SQLcl PROJECT responsible for their native operations. Cover developer testing after export and before staging, plus fresh full-suite validation of proposed merges into develop and release PR targets, using both the E.5 API and E.6 multi-table database API examples.

Test: Demonstrate E.5 and E.6 single-change and bulk CLI and real PR-workflow execution using the shared verifier through its GitHub Actions wrapper, with all required native tests accounted for, accepted unchanged scoped evidence despite unrelated edits, rejected dependency, test, policy, report and publisher substitutions, and passing applicable acceptance and regression checks.

Status: Proposed

The retained E.21 criteria below qualify the original full hosted execution path. For current product requirements, PBI-095 and PBI-123 also require a CI path that independently verifies and reuses committed developer evidence. The full hosted path remains available for forced fresh execution and policy-required runs.

#### Agreed acceptance criteria and command contract

The Product Owner explicitly requested retention of all agreed acceptance criteria and both bulk commands with this item on 2026-12-01; this item therefore includes more detail than the usual concise backlog format. These are requirements for future delivery, not implemented commands, recorded test results or authorization to begin implementation. By the Product Owner's subsequent clarification on the same date, this item remains Proposed and is assigned to [Sprint E.21](PLAN.md#sprint-e21---deliver-apxtest-cli-and-pr-evidence-validation), which is Planned in YOLO mode; the earlier unscheduled state is superseded. No sprint is activated by this planning/publication change, and no existing item is reprioritized.

1. **One JavaScript utility family.** Provide the apxTest CLI with run and verify operations and shared selection and verification logic for local development and GitHub Actions. Its utility runtime must not require Python or AI. Choose and document supported Node.js, utPLSQL, Oracle and SQLcl versions during elaboration, preserving the project's approved SQLcl release/build checks; this item does not require wholesale conversion of unrelated historical Python assets.

2. **Developer sequence and source identity.** Support change, native project export, review and commit of application source and tests, apxTest execution and evidence verification, native project stage, then native project verify. Accepted evidence must identify the committed source and tests; relevant staged, unstaged or untracked inputs must be reported and prevent an accepted committed-source result until resolved. A later commit may reuse evidence when the complete relevant inputs remain identical; a different whole-repository commit alone must not invalidate evidence. apxTest must not stage, commit, push or edit application source automatically.

3. **Change detection with an immutable baseline.** Detect additions, modifications, deletions and renames, including relevant uncommitted and untracked files. Resolve a named comparison branch to recorded immutable commit identities and use the feature branch's merge base for change-based selection. Report the exact baseline, candidate and local-input state; branch names alone are not evidence identities. A changed integration base that changes relevant candidate inputs requires fresh validation.

4. **Deterministic explanation.** The explain option performs selection without database test execution or AI inference. For every changed file, show the matching suite rule, exclusion rule and rule location, or missing mapping, with selected suites deduplicated and their complete evidence input scope shown separately. Explain that matching a configured suite does not establish adequacy of its assertions; do not claim installed test discovery without querying the declared test environment. Equivalent inputs and policy produce equivalent selection and reasons.

5. **Explicit exclusions.** Allow developers to propose version-controlled .testignore rules using documented Git ignore pattern syntax, applied by apxTest to test selection even for tracked files; .testignore is a project convention, not a Git feature or universal standard. Show every excluded changed file and its matching rule. An exclusion must not silently remove a declared test dependency, test package, runner or policy input; conflicting rules require correction. A documentation-only selective run may report no tests required with its reasons, but must not claim tests passed. Files excluded from test selection may still be added to Git and committed normally.

6. **Native tests and suite composition.** Developers can add multiple annotated test procedures to a package, add multiple packages under a suite path and use native utPLSQL setup/cleanup annotations. Map relevant changes to suite paths and let utPLSQL discover and execute packages and tests without maintaining a parallel JavaScript list of individual procedures. Support explicit suite, package and individual-test execution. Individual or partial runs produce evidence only for their actual scope and cannot satisfy a broader required-suite gate. Unknown relevant impact or an unmapped nonexcluded change must fail selection rather than silently omit work.

7. **Selective command contract.** The following proposed commands must be supported. The first explains selection only; the second runs the selected required suites and writes evidence; the remaining commands select an explicit suite, package or test. The developer supplies an appropriate base and an output directory; examples naming develop express the agreed integration use case, not a requirement to create a branch or replace an existing project's branch convention.

```bash
apxTest run --base origin/develop --explain
apxTest run --base origin/develop --out /tmp/e6-test-run
apxTest run --suite E6_TEST:e6.requests
apxTest run --suite E6_TEST.TEST_SECURE_GREETINGS
apxTest run --test E6_TEST.TEST_SECURE_GREETINGS.creates_pair
```

8. **Complete test dependency scope.** Changed files select suites; each suite's full declared dependency scope determines evidence validity, including unchanged dependencies. For E.6 this includes the multi-table wrapper, called packages, permissions/request/audit table definitions and relevant constraints, grants and triggers, required APEX initialization/session/authorization configuration, test packages, fixtures, fault injection, installation/setup inputs, runner/helpers, tool pins and selection/exclusion/scope policy. Record actual matching files and their paths, modes and content identities from the tested commit, while directory or pattern rules detect new files and deletions. The initial scope may cover the whole small backend component; do not claim automatic inference of every PL/SQL or dynamic SQL dependency. Establish the reviewed scope and record any external dependencies explicitly. Evidence artifacts themselves must not create circular source dependencies.

9. **Approved policy and inventory.** Verification obtains the authoritative scope, required suites and exclusion policy from an independently approved immutable revision. A candidate cannot authorize itself by narrowing a scope, weakening a mapping, editing .testignore or substituting its verifier. Policy changes require review and fresh evidence under the resulting approved policy. Compare the required suites with discovered and executed tests; flag removed packages, disabled tests and reduced inventories for review, accounting for legitimate approved changes without hard-coding the illustrative test counts as permanent requirements. Missing suites, zero-test required runs, failed/errored tests, disabled mandatory tests, missing reports and incomplete or cancelled mandatory execution cannot authorize acceptance.

10. **Database/source match and isolation.** Before running tests, establish and record that the tested database definitions correspond to the committed source, using a declared installation/preparation or definition-comparison method; exporting source or recording a commit alone is insufficient. Use isolated fixtures and declared application/schema/session identities, preserving unrelated data. Retain distinct scopes for backend logic, APEX-context integration, browser authentication/page behavior and two-session concurrency; privileged session creation is not proof of password authentication. Test code and injected faults must stay out of production release contents.

11. **Evidence and reports.** Generate a machine-readable evidence manifest and native utPLSQL JUnit-compatible XML, with an execution log, on successful and unsuccessful runs where execution permits. Record a unique run identity, UTC start/end times, tested and baseline/candidate commit identities as applicable, complete input identities, policy identity, selected/required suites, discovered and executed tests and their outcomes, counts of failures/errors/disabled tests, actual runner exit status, environment and nonsecret database/PDB/schema/APEX application identifiers, actual tool versions, database/source-match method and result, and cleanup outcomes. Record report references and SHA-256 digests and preserve attributable failures. Do not retain passwords, credential-bearing connection strings, session tokens or real business data in evidence. Reports remain external to the source snapshot they describe. Coverage may be retained when measured, but this item does not invent a universal coverage threshold.

12. **Execution freshness and cleanup.** Compare relevant source/test/configuration input identities before and after execution and reject evidence if they changed during testing. Clean generated test data and APEX sessions and remove injected faults after success or failure, with interrupted/failed cleanup visible and unable to produce accepted evidence. Unexplained database changes during execution must not be presented as a verified source match. Preserve bounded execution and scoped cleanup rather than resetting retained shared targets.

13. **Shared evidence verification.** The same verify operation is usable by a developer before staging and by a pipeline gate. Recompute the applicable input scope and compare it with recorded tested contents and current candidate/working-tree state, allowing unrelated README/documentation changes but rejecting changes to any relevant dependency, test, fixture, runner or configuration, including additions, deletions and renames. Check evidence completeness, report hashes, required suite/test accounting, database/source matching, cleanup and execution results, with precise rejection reasons and a suggested rerun command. Return zero only for an acceptable result and nonzero for rejection; SQL client process success alone is not proof that tests passed.

14. **Evidence authenticity.** Distinguish locally generated developer feedback from authenticated evidence usable for an enforced acceptance gate. An approved runner must prepare the identified candidate, run tests and publish attributable evidence; the pipeline verifies the allowed runner/workflow identity and integrity through an independently trusted record or attestation. A digest supplied alongside a developer-editable report is not sufficient authentication, and provenance alone does not establish test adequacy. Select and document the concrete authentication and evidence-retention mechanism during elaboration, including rejection of an unauthorized publisher or a substituted report. The compact verify command below relies on independently configured trusted policy and origin information, not self-asserted manifest fields.

15. **Bulk command contract.** Both of the following commands must work for senior-developer validation and GitHub Actions. The run command executes every registered required suite in the candidate's approved test inventory, independent of changed-file filtering and .testignore, discovers all supplied tests in that inventory and writes reports/evidence to the requested directory. The verify command checks that complete run; RUNNER_TEMP is supplied by GitHub Actions and a local user supplies an equivalent temporary output directory.

```bash
apxTest run --all --out "$RUNNER_TEMP/apxTest"
apxTest verify --evidence "$RUNNER_TEMP/apxTest/evidence.json"
```

16. **Integration and release PR gates.** For a PR into develop, test the proposed merge with the current integration target in an isolated environment, running all required suites from the assembled contributions rather than accepting a collection of separate developer passes. Apply the same full-suite execution and evidence verification to a release PR's proposed merge with its actual target branch. Produce fresh authenticated evidence for each integrated/release candidate; do not reuse individual developer evidence as a substitute for the combined run. Require current successful checks before merge, with an up-to-date candidate or merge queue preventing stale validation from authorizing a changed merge. Summaries for the senior developer must identify the candidate, required/discovered/executed inventory, failures, disabled tests, source matching, cleanup and evidence validity. Review of test changes, mappings, exclusions and inventory reductions remains a human responsibility.

17. **Release qualification and native responsibility boundaries.** In release validation, run the required tests against the native packaged migrations and include fresh installation, supported previous-release upgrade, retained-data checks and safe repeat through the existing qualification mechanisms. PL/SQL unit results alone cannot satisfy those checks. Git owns source identities, utPLSQL owns test discovery/execution and native reporting, GitHub Actions owns visible pipeline sequencing and required checks, and SQLcl PROJECT owns native export, stage, project verification, release, packaging and deployment. apxTest supplies narrow test selection/evidence glue, must not conceal a replacement delivery pipeline or dependency framework, and does not turn SQLcl project verify into a substitute for utPLSQL or browser testing.

18. **E.6 acceptance demonstration.** Demonstrate developer-defined multiple tests and packages grouped into native suites for the E.6 wrapper over permission, request and audit tables. Cover a successful request/audit pair with expected message/country/actor, invalid input and missing/mismatched/denied APEX context without writes, duplicate rejection preserving original rows, second-write failure without a partial request and with earlier caller work preserved, and caller rollback of successful writes; retain the existing two-session concurrency checks separately. Demonstrate selective explanation and execution, single-test evidence rejected for an incomplete required suite, fresh full integration and release runs, and failed test propagation. Accept an unrelated README change while rejecting wrapper, called-package, table/constraint, APEX-context, test, fixture, runner and policy changes, a new/deleted scoped file, tampered evidence/report, unauthorized publication, a relevant change during execution, missing/disabled tests and unsuccessful cleanup. Include clear documentation of setup, commands, results, limitations and the chosen trust mechanism without implementing the tool as part of this backlog-only request.

19. **GitHub Actions verifier wrapper and developer workflow access.** Deliver a reusable JavaScript GitHub Action wrapper over the same verification logic invoked by apxTest verify, with declared inputs, outputs, documented usage and failure behavior; do not duplicate or weaken the CLI's policy, freshness, completeness or authenticity decisions. The actual PR validation workflow must invoke that action as an explicit visible step, rather than documenting an unused wrapper or accepting a separate workflow-only verifier. Demonstrate the same valid, stale, tampered and incomplete evidence receiving equivalent acceptance/rejection decisions through the CLI and the action, with a rejected result failing the required workflow check. Developers must be able to run tests and verification from the CLI and optionally request hosted validation through a documented manually dispatched workflow, with candidate/base and selective/bulk inputs resolved to recorded immutable identities. Manual dispatch must use the same approved verifier/action and trust rules; a developer-selected branch or workflow run is not automatically authoritative evidence for another PR or candidate. Keep workflow sequencing in GitHub Actions and obtain job configuration and credentials from the declared platform inputs, not retained checkout scratch.

20. **E.5 and E.6 single-change/bulk validation matrix.** Reuse the E.5 HELLO_ENTRY_API example and the E.6 SECURE_GREETINGS multi-table database API example in isolated fixtures without rewriting their historical sprint evidence. Define and execute multiple native utPLSQL tests/suites for both APIs: E.5 must cover valid trimming, blank/overlength rejection, the length boundary, invalid active state and preservation on rejection; E.6 retains the behavior and transaction cases in criterion 18. Demonstrate a change affecting only E.5 selecting its required suites, a change affecting only E.6 selecting its required suites, and bulk execution discovering and running the required tests for both examples together. Execute and verify those selective and bulk cases both through the developer CLI and real GitHub PR workflows, using the verifier action in the latter, and demonstrate developer-requested workflow validation. Include a real failing assertion for each API that makes CLI execution fail and prevents PR Testing success, plus recovery after correction and fresh evidence. Combined develop and release PR candidates must still run all required suites; selective runs in PR feedback cannot replace those mandatory bulk gates. Native utPLSQL results, real Oracle observations and actual hosted workflow receipts must establish the matrix rather than synthetic reports alone.

#### Related authority and documented practices

This item reuses the bounded backend and transaction experiments from PBI-061 through PBI-064 and PBI-079 and the candidate, policy and provenance findings from PBI-066/PBI-067, PBI-071/PBI-072 and PBI-076/PBI-077; it does not change their statuses or replace their broader follow-up scope. The [SRS](docs/srs.md) retains product-requirement authority, the [architecture](docs/architecture.md#native-technology-responsibilities) retains native responsibility boundaries and the [test profile](docs/test-profile.md) retains existing validation definitions. The [E.5 operating walkthrough](progress/E.5/sprint_E.5_increment_demo.md), [E.6 design](progress/E.6/sprint_E.6_design.md), [component contracts](docs/component-contracts.md) and [E.6 operating walkthrough](progress/E.6/sprint_E.6_increment_demo.md) supply the two required examples; the later apxTest suite paths above are proposed interfaces, not claims that these exact packages already exist. [Sprint E.21](PLAN.md#sprint-e21---deliver-apxtest-cli-and-pr-evidence-validation) owns the planned implementation assignment, not evidence that implementation has started.

Native suite annotations and JUnit-compatible reporting follow the [utPLSQL annotation](https://www.utplsql.org/utPLSQL/latest/userguide/annotations.html), [execution](https://www.utplsql.org/utPLSQL/latest/userguide/running-unit-tests.html) and [reporter](https://www.utplsql.org/utPLSQL/latest/userguide/reporters.html) documentation. File comparison and exclusion syntax follow the [Git diff](https://git-scm.com/docs/git-diff) and [Git ignore](https://git-scm.com/docs/gitignore) documentation. Proposed-merge checks and merge enforcement use documented [GitHub PR events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request) and [protected branch checks](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches). These are vendor interfaces and established continuous-integration practices; there is no universal apxTest scope/evidence format or .testignore standard. The utility name, command contract, scope format, branch examples, mandatory full PR runs and evidence reuse rules are intentional project choices.

The required verifier wrapper and optional developer-triggered hosted validation follow GitHub's documented [JavaScript action model](https://docs.github.com/en/actions/tutorials/create-actions/create-a-javascript-action) and [workflow dispatch event](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_dispatch). These references identify supported vendor mechanisms, not a requirement for a new general-purpose orchestration layer.

### PBI-090. Record the apxTest version in test evidence

Save the version of apxTest used for each test run in its retained test evidence. This makes results traceable to the tool behavior that produced them, since apxTest's algorithms may change between versions. Keep the recorded version attributable to the actual executing tool so historical evidence remains interpretable after an upgrade.

Test: Demonstrate that evidence from runs using two different apxTest versions retains the correct executing version for each run and remains distinguishable after an upgrade.

Status: Proposed

### PBI-091. Stop sprint finalization retries when the saved chat is unavailable

Make sprint-finalize.sh stop retrying the same saved chat when the broker reports that the chat cannot be found or resumed. Report the failure clearly with an actionable recovery instruction and preserve existing logs and resume information so the operator can recover without losing evidence. Keep bounded retries for transient failures and do not silently start a replacement chat.

Test: Demonstrate that an unavailable saved chat stops after the first definitive refusal with a nonzero exit, recovery guidance and preserved logs/resume information, while a transient failure can still retry and a valid chat resumes normally.

Status: Done

### PBI-092. Shorten sprint validation while preserving required coverage

First audit existing regression groups and their requirement coverage, source and shared-tool dependencies, environment prerequisites, execution costs and overlap, then remove only unjustified duplicate runs and setup. Require deliberate test design in the RUP design phase: trace selected checks to requirements, risks and affected dependencies, catch source-identity and trust-boundary defects early, and justify focused development checks, final qualification, repeat triggers and safe evidence or environment reuse. Include project tooling, applicable local skill adapters and local RUP policy changes through `RUP_patch.md` so each sprint definition explicitly justifies its Test and Regression levels and scope, is reconciled with the detailed test design before execution, and does not automatically inherit every level or the entire historical aggregate; leave the canonical RUPStrikesBack submodule unchanged. Measure shorter feedback and reduced repeated setup against comparable workloads while preserving required acceptance coverage, isolation, cleanup, candidate-specific evidence freshness, mandatory gates and native technology responsibilities.

Test: Demonstrate an audit-backed regression grouping and dependency map, explicitly justified sprint test levels and scope consistent with the design-phase test specification, earlier detection of representative source and trust-boundary defects, and measured validation savings from removing unjustified duplicate runs or setup, with all required coverage traceable, fresh affected checks after relevant changes, applicable local RUP policy and skill behavior verified, and no canonical submodule changes.

Status: Proposed

### PBI-093. Test SQLcl-exported E.5/E.6 source through apxTest CLI and PR workflows

Use committed SQLcl-exported E.5 and E.6 package, table, constraint, grant and relevant APEX definitions as the authoritative application source for apxTest selection and actual Oracle testing, rather than duplicate fixture production definitions. Support isolated selective and bulk execution from the developer CLI and current proposed integration and release merges through the existing shared JavaScript GitHub Actions verifier. Keep synthetic test data, test-only support and fault injection as fixtures, preserve native SQLcl lifecycle ownership and the export, commit and test-before-stage journey, and document reviewed source-to-suite mappings including shared dependencies. Bind evidence to the exact exported source and independent database-definition baselines, retaining scoped freshness, authentication and cleanup guarantees.

Test: Demonstrate that exported-only changes for each API, with fixture production copies unchanged or absent, select the expected suites and produce real passing and failing Oracle outcomes through both CLI and PR workflows, with corrected fresh evidence, combined bulk success, independent-definition and stale-evidence rejection, unrelated-file reuse and safe cleanup.

Status: Proposed

### PBI-094. Record manual utPLSQL runs as verifiable apxTest evidence

As a mandatory apxTest capability, provide supported tooling that prepares test metadata, captures developer-authored native utPLSQL executions and generates evidence without developers constructing evidence manifests themselves. Support single-test, suite and bulk recording from the developer CLI and approved developer-triggered and PR workflows, preserving native utPLSQL discovery, hooks, options and reporting and using the existing shared CLI and GitHub Actions verifier. Bind observed results to the committed application, dependencies, tests, manual SQL and effective options, independently validated database definitions, execution environment and cleanup; retain unrelated-file reuse while rejecting relevant drift, incomplete coverage, failures and tampering. Distinguish local diagnostic evidence from authenticated pipeline acceptance: workstation output alone must not satisfy the existing publisher and candidate trust policy, and partial runs must not authorize complete integration or release gates.

Test: Demonstrate real E.5 and E.6 single-test, suite and bulk native calls recorded without hand-written evidence through CLI and approved workflows, equivalent shared-verifier decisions, unchanged-scope reuse and enforced rejection of stale source or database definitions, altered scripts/options/reports, failed or missing tests, incomplete coverage, failed cleanup and unauthenticated workstation evidence, followed by accepted fresh complete hosted evidence.

Status: Proposed

### PBI-095. Reuse verified apxTest evidence before rerunning tests

As a mandatory apxTest capability, provide an optional developer mode for selective and bulk execution that reuses evidence only for required tests it fully covers, preserving the native utPLSQL suite lifecycle and required coverage. Unrelated edits and an apxTest upgrade alone permit reuse when the current verifier supports the evidence format and verifies the original execution against current policy. Explain each decision, retain original execution and runner attribution, and rerun affected tests for unsupported formats, missing, stale, failed, incomplete, altered or insufficiently trusted evidence, or invalidating changes to source, dependencies, tests, runner, policy, options or environment. Honor explicit fresh requests and require CI to verify committed developer evidence against the current proposed merge and approved trust policy, reuse qualifying results and execute the remaining required scope.

Test: Using real E.5 and E.6 selective and bulk cases, show that unchanged scope, unrelated edits and a verifier upgrade with compatible valid evidence avoid native reruns and preserve original provenance, that an unsupported format or evidence insufficient under current policy produces a specific reason and fresh execution, that explicit fresh requests always execute, and that CI reuses fully verified committed developer evidence without native reruns while a target-branch change invalidating only one suite causes that suite to run again.

Status: Proposed

### PBI-096. Investigate APEXlang CI/CD against current SQLcl PROJECT use cases

Investigate APEXlang CI/CD techniques using Oracle documentation and relevant expert blogs, mapping documented capabilities and limitations to the existing SQLcl PROJECT lifecycle and UC-1 through UC-12. Explain version prerequisites, source capture and collaboration, validation, release packaging and promotion, drift and recovery, and application identity and retained-data implications so the team can judge whether further qualification is worthwhile. Work autonomously in YOLO mode within a research-only scope, distinguishing documented support, project-specific inference and unresolved questions without implementing, upgrading tools, changing pipelines or deploying anything.

Test: Review confirms a dated, source-linked investigation maps every existing use case and native PROJECT lifecycle operation, identifies prerequisites and evidence gaps, and offers a justified next-step recommendation without implementation or environment changes.

Status: Done

### PBI-097. Qualify APEXlang sources in the existing native PROJECT pipeline

Establish APEXlang source processing in the existing repository and native SQLcl PROJECT pipeline, using historical classic delivery evidence as the reference rather than repeating its full qualification. Resolve supported configuration, compiler prerequisites, artifact contents and source authority using a pinned compatible toolchain. Keep SQLcl PROJECT, database migrations and GitHub Actions responsible for their existing duties, with fresh classic checks limited to an affected compatibility boundary or the mixed-staging experiment.

Test: Demonstrate native APEXlang capture, staging, verification, release, packaging and deployment with attributable source and artifact contents, explain differences from cited classic evidence, and reject incompatible or ambiguous inputs.

Status: Done

### PBI-098. Verify APEXlang application capture and reconstruction fidelity

Establish APEXlang capture and reconstruction fidelity for accepted application definitions and private target mappings, referencing existing classic capture evidence and source snapshots. Cover additions, edits, deletions, renames, shared definitions and binary assets, including translations, plug-ins and subscriptions where used by the selected application. Make missing dependencies, identity changes and repeat-export churn visible without requiring a second full classic round trip.

Test: Demonstrate equivalent supported definitions and behavior after the APEXlang round trip against the accepted baseline, preserved asset bytes and intended identities, correct deletion and repeat-export results, and detected missing dependencies or conflicting mappings with gaps in historical comparison stated.

Status: Done

### PBI-099. Assemble classic and APEXlang staging in one native release

Determine whether one classic-export contribution and one APEXlang contribution can retain their separate native staging in the same repository and delivery session and reach one SQLcl PROJECT release for the same logical application. Preserve both developers' intended changes and existing component ownership and combined-candidate validation. Establish actual native support and application-state ordering rather than converting both contributions to a common format and calling that mixed staging. If native PROJECT cannot satisfy this scenario, retain reproducible mismatch evidence and return alternatives for a Product Owner decision without a custom staging or deployment substitute.

Test: Demonstrate one classic and one APEXlang contribution staged independently and assembled into one native artifact whose deployment and safe repeat preserve both changes in one application, with attributable staging and target-state evidence, or reproduce the native limitation and explicitly leave coexistence unqualified.

Status: Done

### PBI-100. Verify conflicts and stale-state handling in mixed staging

Challenge the mixed classic and APEXlang release scenario with overlapping application definitions and stale source states so a later application installation cannot silently erase an earlier contribution. Retain the existing component reservation, reviewed conflict-resolution and current-candidate controls while checking the additional cross-format boundary. Use the same mixed-staging fixture as PBI-099 and extend only its negative cases, without creating another full authoring-mode replay.

Test: Demonstrate that stale or conflicting mixed-format contributions cannot receive accepted release status until corrected and revalidated, with both intended changes present in the corrected deployment and original failure evidence retained, or record the evidenced native limitation without claiming protection.

Status: Done

### PBI-101. Validate APEXlang-aware test selection and evidence freshness

Ensure APEXlang application definitions, embedded code and shared dependencies select the required existing behavioral tests and invalidate affected prior evidence. Extend the exported-source and evidence work of PBI-093 through PBI-095 only where the new representation changes relevant inputs, preserving native utPLSQL execution and authenticated complete candidate gates. Keep language compilation distinct from behavioral acceptance and avoid duplicate test-selection or evidence authorities.

Test: Demonstrate relevant APEXlang edits, additions, deletions and shared-dependency changes select the expected suites and reject stale evidence, unrelated changes retain permitted reuse, and real failing and corrected Oracle outcomes propagate through the CLI and existing PR verifier.

Status: Done

### PBI-102. Replay representative completed user stories using APEXlang

Replay a nonduplicated selection of already demonstrated user stories using APEXlang, preserving their original actor goals and observable acceptance outcomes and comparing results with historical E.x evidence. Trace selected stories and omitted duplicate iterations to actual execution records, and retain known baselines, synthetic fixtures and assertions where applicable. Cover the developer-to-release journey and affected application integration boundaries without repeating the classic implementations or unchanged migration and platform research. Keep new or previously unproven behavior distinct from replayed evidence, and run fresh affected checks for every new candidate.

Test: Demonstrate real APEXlang executions of the selected stories linked to their historical classic evidence, with acceptance outcomes, justified exclusions and reuse, identified baseline differences and missing evidence, and no claim that historical runs validate the new candidate.

Status: Done

### PBI-103. Compare APEXlang replay with historical classic evidence

Compare new APEXlang story results with existing classic E.x execution evidence and report the separate mixed-staging experiment to judge benefits, costs and coexistence. Use recorded correctness, source churn, conflicts, authoring and review effort, feedback and release times, and setup and fidelity observations only where the historical evidence supports them. State missing measurements and differences in toolchain, host, workload, authoring style and setup explicitly, without presenting historical comparisons as controlled paired benchmarks or attributing every difference to APEXlang. Require no new classic benchmark campaign; any focused compatibility rerun must address an evidenced gap or affected boundary.

Test: Review source-linked historical and new results, comparable observations, unknowns and confounding differences, the mixed-staging outcome and a justified recommendation without duplicate classic replay or unsupported savings claims.

Status: Done

### PBI-104. Resolve combined Classic/APEXlang delivery for the same app

Resolve the failed same-application combined delivery experiment so independently staged Classic and APEXlang contributions reach one native release without losing either developer's intended change. Use only regular, Oracle-documented paths with a compatible, pinned toolchain; no hacks, verification bypasses, manual patches to generated delivery payloads or custom staging/deployment substitutes are allowed. A technical-impossibility conclusion is acceptable only when an explicit claim in authoritative Oracle documentation applies to this exact same-application scenario and toolchain, with a cited passage and reproducible evidence; failed local verification or documentation silence alone is insufficient. Converting both contributions to a common format before staging, using two applications or delivering separate releases does not satisfy this requirement.

Test: Demonstrate successful native verification, packaging, combined deployment and safe repeat of one release containing independently staged Classic and APEXlang contributions to the same application, with fresh combined-candidate tests and independent source/target and behavioral evidence that both intended changes and existing data survive, including stale/conflicting-input rejection followed by corrected revalidation, or substantiate technical impossibility with an explicit, cited Oracle documentation claim applicable to the exact scenario and toolchain plus reproducible native evidence, while clearly reporting the capability as unavailable rather than passed.

Status: Done

Product Owner disposition — 2026-12-03: accepted as completed with the answer that this request is not supported by Oracle. This later explicit decision closes the investigation; the original Test criterion above is retained and is not reported as passed.

### PBI-105. Test dirty files or named commits with content-bound evidence

Allow apxTest to test current working-tree files, including uncommitted and untracked relevant files, or an explicitly named Git revision, including an older commit, so developers can validate unfinished or historical work. For every local or CI test run, retain a machine-readable evidence file recording Git’s pre-execution blob ID, path and mode for every present file in scope, including unchanged dependencies, record absent paths, and reject reuse if inputs change during execution. Associate evidence with a commit only when its complete relevant paths, modes and contents match the tested fingerprints, allowing unrelated differences while preserving the original execution identity and results. Establish database correspondence to the selected source without overwriting current work, and preserve native tool responsibilities, version compatibility and existing authenticated fresh integration and release candidate requirements.

Test: Inspect the retained evidence files for passing and failing runs to verify every covered file’s Git blob ID, including an unchanged dependency, and demonstrate real dirty-worktree, named-current-commit and older-commit test runs with matching database definitions and compatible tools, accepted commit association only for matching relevant inputs, distinct Git blob IDs for partially staged versions before any candidate commit exists, rejection of staged-content mismatches and input changes during execution, permitted unrelated differences, preserved working files and original evidence provenance, and unchanged authenticated fresh integration and release gates.

Status: Proposed

### PBI-106. Configure apxTest project policy

Let projects declare apxTest policy in .asptest/config.yaml, including the selected mode, protection file patterns and conditional exclusion rules. Make the effective policy visible and validate it consistently for developer and pipeline use so configuration errors cannot silently weaken required checks. Preserve independent approval and evidence freshness requirements for policy changes.

Test: Demonstrate valid project configuration is interpreted consistently locally and in CI, protection patterns and exclusion conditions are attributable to configured rules, invalid settings are rejected, and unapproved or relevant changed policy cannot authorize existing evidence.

Status: Proposed

### PBI-107. Support permanent apxTest file exclusions

Let projects declare permanent test-selection exclusions in .asptestignore so intentionally untested files need no conditional exception. Apply these exclusions in both restricted and relaxed modes and identify excluded files and their matching rules without presenting them as tested. Reconcile exclusions with configured protection rules and existing approved-policy and dependency safeguards so conflicts cannot silently remove required test inputs.

Test: Demonstrate permanent exclusions apply in both active modes with visible matching rules, nonexcluded files retain their applicable obligations, and conflicting protection or required-dependency exclusions are reported rather than silently accepted.

Status: Proposed

### PBI-108. Enforce restricted, relaxed and unrestricted apxTest modes

Let projects choose how strictly apxTest requires files to belong to tests. Restricted mode requires every file outside permanent exclusions to belong to one or more tests; relaxed mode permits configured conditional exclusions and requires pipeline warnings naming those files and the exclusion reasons. Unrestricted mode disables apxTest at the commit hook while leaving required CI acceptance checks in force. In either active mode verify offered evidence against the complete relevant staged paths, modes and Git object IDs, permitting mapped work to remain pending when association fails and execution is deferred.

Test: Demonstrate restricted-mode rejection of an unmapped nonexcluded file, relaxed-mode acceptance of permitted conditional exclusions with pipeline warnings and rejection when their conditions are unmet, and unrestricted commit-hook bypass without claiming tests ran or disabling required CI checks.

Status: Proposed

### PBI-109. Defer defined tests to pipeline execution

Allow developers to define tests and their file mappings while deferring execution to the pipeline, so local test execution is not required merely to commit. A defined, mapped test may satisfy restricted-mode file-assignment requirements while remaining visibly pending execution, distinct from a passing test or an excluded file. Require the pipeline to execute all deferred required tests for the actual candidate and produce matching evidence before integration or release acceptance, preserving existing authentication, freshness and completeness requirements.

Test: Demonstrate a commit with defined, mapped but locally unexecuted tests is allowed and reported as pending, an unmapped file still fails restricted mode, and actual pipeline execution produces candidate-bound results while failed, missing or skipped required tests block acceptance.

Status: Proposed

### PBI-110. Verify native utPLSQL results and configurable coverage thresholds

Verify native utPLSQL unit-test results and coverage reports against approved project policy, including configurable thresholds for coverage metrics supplied by the qualified utPLSQL toolchain. Require complete passing results for the required tests and coverage of the declared source scope, retaining the native counts, coverage denominator, exclusions and measurement limitations so missing or unavailable measurements cannot appear to satisfy a threshold. Keep scenario design and assertions with test authors and execution, measurement and reporting with utPLSQL; apxTest verifies native reports and their source-bound evidence without inventing metrics or inferring behavioral adequacy from coverage percentages. Preserve permitted pipeline deferral and existing freshness and authenticity checks, with broader test levels left to future scope.

Test: Demonstrate actual native utPLSQL reports are accepted when required tests pass and configured coverage thresholds are met for the declared source scope, while failing or missing required tests, below-threshold coverage, missing or unsupported required metrics, narrowed coverage scope and altered or stale reports are rejected, with native measurement details preserved and deferred execution remaining pending until qualifying results arrive.

Status: Proposed

### PBI-111. Override test-level gates for a pipeline run

Allow approved pipeline-run gate settings to override corresponding test-level gate settings, including coverage thresholds, so a pipeline can apply its intended acceptance requirements. Keep test-level settings for gates without a pipeline override and report each effective setting with its value, source and overridden value where applicable. Bind the effective settings and verification decision to the run evidence, preserving native utPLSQL measurements and existing source, freshness and authenticity checks rather than changing test results to satisfy an override.

Test: Demonstrate a pipeline run overrides selected test-level gates with both higher and lower configured thresholds, retains settings without overrides, records effective values and their origins, evaluates unchanged native reports against the effective gates, and rejects unauthorized overrides or evidence presented under different effective settings.

Status: Proposed

### PBI-112. Qualify direct database-object tests through apxTest

Support native utPLSQL tests that exercise tables, constraints, views and triggers directly through DML, queries and assertions without requiring an application API wrapper. Reuse existing apxTest execution and verification wherever sufficient, extending only demonstrated gaps in source-to-suite mappings, declared object dependencies, isolated preparation or cleanup. Verify native results and apply PBI-110 coverage gates only to executable PL/SQL objects supported by the qualified utPLSQL toolchain, distinguishing test assignment and passing behavioral assertions from measured code coverage. Report coverage as not applicable for objects without native executable-code coverage rather than inventing table, constraint or view coverage percentages, while retaining source/database matching, evidence integrity and cleanup guarantees.

Test: Demonstrate direct table DML and constraint rejection, view-result comparison and trigger effects through apxTest locally and in CI, with controlled defects causing native failures, relevant object-definition changes invalidating evidence, native trigger coverage where supported, explicit coverage nonapplicability for tables, constraints and views, and preserved unrelated data after cleanup.

Status: Proposed

### PBI-113. Define APEX application modules by source files

Group application source files into named modules so each module has a defined scope for its gates. Select tests from reviewed file-to-test mappings and explain which files belong to each module. Preserve native source layout, expose unassigned or ambiguously assigned files and bind module membership to the evidence used for its gates.

Test: Group exported files into two modules, show each gate’s file scope and any ownership gaps, select each mapped test once for a shared file change, and detect when a membership change invalidates prior module gate evidence.

Status: Proposed

### PBI-114. Apply module-level gates to native utPLSQL results and coverage

Let projects configure separate quality gates for declared modules using required native utPLSQL test results and supported coverage metrics, building on PBI-110 and the file-based module definitions. Verify each module against its declared source and test scope, retaining native counts, coverage denominators, exclusions and limitations so an application-wide average cannot hide a failing module. Evaluate test and module gates independently over their declared scopes and require every applicable gate to pass, binding module definitions, effective settings and the target of each approved pipeline override to the evidence. Treat objects without native executable-code coverage as not applicable for coverage percentages while still requiring their mapped tests, leaving measurement to utPLSQL and scenario design to test authors.

Test: Demonstrate different gates for two business modules and a shared module using actual native reports, reject both a failing test gate within a passing module and a failing module gate with passing test gates despite an acceptable application total, reject incomplete modules or missing expected coverage objects, report nonapplicable metrics, and verify that an approved override changes only its targeted gate while evidence records effective settings and decisions after overrides and relevant source or module-definition changes.

Status: Proposed

### PBI-115. Provide native utPLSQL HTML coverage reports

Let developers and pipeline users request and retrieve native utPLSQL HTML coverage reports with navigable summaries and source-level detail alongside the run's machine-readable results. Retain the report and required supporting assets as attributable run artifacts, with integrity references and effective nonsecret coverage options, source mappings, scope and exclusions recorded in evidence. Preserve native measurements and required test and coverage gates; an HTML report must not substitute for missing machine-readable evidence or turn a failing run into an accepted result.

Test: Demonstrate actual local and pipeline runs produce retrievable, browser-readable native HTML coverage with working detail navigation and matching machine-readable measurements, recorded effective options and artifact integrity checks, while failing tests, unmet coverage gates and missing or altered required reports prevent acceptance.

Status: Proposed

### PBI-116. Pass native utPLSQL-cli options through apxTest

Let advanced users supply native utPLSQL-cli options through apxTest while retaining ordinary apxTest selection, evidence and gate behavior. Forward supported options with their native meaning on a pinned, qualified client and framework combination, and explain unsupported options or conflicts instead of silently ignoring them. Record effective nonsecret native options, relevant configuration and file mappings in evidence, binding behavior-affecting inputs to freshness and preserving secret redaction. Verify actual executed test and coverage scope against the approved effective gates so narrowed selectors, filters, exclusions or reporter choices cannot silently satisfy broader requirements.

Test: Demonstrate native selector, execution, reporter and coverage options produce equivalent native behavior directly and through apxTest, retain attributable effective options and reports without secrets, reject unsupported or conflicting options explicitly, and prevent reduced test scope, omitted coverage objects, absent required reports or changed relevant options from authorizing broader required gates.

Status: Proposed

### PBI-117. Assist authors in generating native utPLSQL tests with an agent

Help test authors generate reviewable native utPLSQL test packages and synthetic fixtures from selected application source, database definitions and declared behavioral requirements. Support existing API calls and direct database-object tests using native assertions, annotations and setup/cleanup patterns, identifying assumptions and missing expected behavior rather than treating the implementation as proof of correctness. Preserve existing tests and application code, keep scenario and assertion ownership with test authors, and use ordinary apxTest execution and native utPLSQL reports to assess the generated tests. Keep agent assistance optional for authoring so running tests, measuring coverage and verifying evidence never requires AI or a parallel testing framework.

Test: Demonstrate actual agent-assisted generation of reviewable native tests for an existing API and direct database objects, trace assertions to supplied requirements, expose missing behavioral assumptions, execute the tests through apxTest without AI, detect a controlled defect, and retain native results and applicable coverage with isolated fixture cleanup and existing source preserved.

Status: Proposed

### PBI-118. Expose shared apxTest capabilities through a JavaScript API

As a mandatory apxTest interface, provide a documented callable JavaScript API for the supported selection, native execution or recording, report retrieval and evidence verification capabilities. Reuse the same implementation and effective native options, module policy and gate decisions as the CLI and GitHub Action where applicable, without duplicating utPLSQL execution or measurement logic. Expose attributable results, pending work and actionable failures to callers while preserving source identity, complete required scope, freshness, cleanup and authenticated pipeline acceptance boundaries.

Test: Demonstrate a JavaScript caller selects and executes real native tests, retrieves native reports and verifies evidence with decisions equivalent to the corresponding CLI and Action paths, including native failure, relevant input or option drift, incomplete scope and unauthorized evidence rejection, using documented API contracts without AI.

Status: Proposed

### PBI-119. Investigate optional database inputs for apxTest retesting

Investigate whether test authors can declare database inputs alongside Git file fingerprints so apxTest can identify tests affected by database changes alone. Assess object definitions, grants, selected rows and session settings for reliable change detection without exposing sensitive values.

Test: With Git inputs fixed, document which declared changes require retesting, which unrelated changes permit reuse and which inputs cannot be verified, using observed Oracle cases that include row insertion, update and deletion.

Status: Proposed

### PBI-120. Pilot apxTest with an outside developer on their own application

Validate that a developer outside the apxTest team can use the published instructions to diagnose and correct a defect in their own APEX application. Record any assistance the developer needs from the apxTest team so gaps in the instructions can be addressed.

Test: Using the published instructions independently, the developer introduces a controlled defect in an exported package, explains why apxTest selects its mapped native test, observes the expected Oracle failure, fixes the package and obtains a fresh authenticated passing test run for the corrected PR candidate.

Status: Proposed

### PBI-121. Analyze native APEX references to explain test impact

Trace references recorded by APEX to identify affected application files and explain their reviewed file-to-test mappings. Distinguish shared component usage, group membership and database object references, identify unresolved references and keep the analysis attributable to the source under test.

Test: Change only the shared Countries list of values, trace its exported references to pages 10, 20 and 30, run country_choices once for pages 10 and 20 and edit_request once for page 20, and report page 30’s missing mapping even if both tests pass.

Status: Proposed

### PBI-122. Inspect test mappings and result freshness across a complete SQLcl export

As a developer, I want to inspect every file in a SQLcl project export so I can find gaps in test assignments and evidence, including for unchanged files. Show each file’s mapped tests and, for each test, its recorded outcome and whether the result is current for the inspected source and policy, stale, or missing. Identify unmapped files and report excluded files with their applicable exclusion rules.

Test: With all tests selected by the latest change passing, inspect the entire export and verify that an unchanged nonexcluded file with no mapped test is listed as unmapped, excluded files remain visible with their rules, and every mapped test shows its own result and freshness, including stale or missing results.

Status: Proposed

### PBI-123. Run PR tests and evaluate gates locally before opening a PR

As a developer on a shared branch, I want my local pre-PR run to check mappings and execute the tests required by my own commits plus staged, unstaged and relevant untracked work by default, with the option to include named additional committers or all committers. Report the selected Git committer identities, uncovered changes, approved exclusions, pending tests, failed assertions and effective test and module gate decisions for that scope. Prepare and execute the chosen working-tree or staged snapshot with its complete dependencies, record Git file object IDs before commit, and let CI reuse verified committed evidence while checking the entire proposed merge.

Test: On a shared branch with three committers, demonstrate distinct own-only, own-plus-one and all-committer selections, detect an unmapped change from an earlier selected commit, show a failing local coverage gate despite passing assertions, then test a partially staged correction alongside the developer’s commits, refuse evidence association while staged and tested snapshots differ, stage the tested contents and verify CI reuses qualifying evidence without duplicate execution while accounting for the whole PR.

Status: Proposed

### PBI-127. Establish separate Foundation 1.x and 2.x simulation repositories

Prepare two partner repositories from the proven Foundation migration baselines, one maintaining the 1.x line and one maintaining the 2.x line. Give each line its own validation and release lifecycle so either partner can continue maintenance and publish a release independently.

Test: Reproduce the 1.1.0 and 2.0.0 baselines from their respective repositories and demonstrate that each repository can validate and publish a simulation release while the other remains at its baseline.

Status: Done

### PBI-128. Exercise selective change transfers between Foundation partners

Transfer selected SQL fixture changes in both directions between the partner repositories using only main on each version line. Fetch the sender's main through a named partner remote, compare the affected area at both revisions, and cherry-pick the selected commits and prerequisites in order onto the receiver's main. Record the source and receiving commits and validate the result against the receiving contract.

Test: Transfer exactly one SQL fix commit from 1.x main to 2.x main, then transfer at least two dependent SQL commits from 2.x main to 1.x main in prerequisite order, leaving an unrelated 2.x commit behind. Verify the fetched revisions, SQL comparison, source-to-receiver commit mapping, absence of the unrelated change on 1.x and passing receiving checks for both transfers without introducing a partner submodule.

Status: Done

### PBI-129. Replay the Foundation migration across partner repositories

Repeat the Foundation migration from PBI-050 using releases produced independently by the partner repositories. Transfer a visible page update through a receiving pull request into main and demonstrate it in the running project APEX application. Verify that Hello and World can move from 1.1.0 to 2.0.0 in separate maintenance windows while preserving greeting history and configuration.

Test: Show the deployed page before and after the transfer, submit a greeting and verify its persisted text in the browser, then demonstrate active consumer reads and writes during each window, mixed-version operation and recovery with history and configuration intact.

Status: Done

### PBI-130. Demonstrate the partner repository branch and release workflow

Extend the team guide to show how maintainers develop, selectively transfer and release a change using feature, develop, release and main branches. Link each receiving pull request to the original so a teammate can trace the selected change from its source to the receiving release.

Test: Demonstrate linked source and receiving pull requests for both transfer directions, trace a feature from develop through integration and release to a validated tag on main, and show how develop incorporates the released state for subsequent work.

Status: Done

### PBI-131. Validate partner SQL transfers through receiving pull requests

As a receiving maintainer, I want to review selected partner SQL changes in a pull request before they enter main. The review must identify the source commits, their order, the proposed diff and the receiving fixture results.

Test: Demonstrate one SQL fix from 1.x to 2.x and an ordered dependent selection from 2.x to 1.x through receiving pull requests targeting main, verify the unrelated change is excluded, and trace each merge to its passing receiving checks.

Status: Done

### PBI-132. Replay E.27 graphically in VS Code with an illustrated walkthrough

Provide a graphical walkthrough of the E.27 Foundation partner transfers in Microsoft Visual Studio Code so teammates can create and selectively transfer changes without relying on terminal instructions. Cover both directions, including actual source edits, commits, readable tags, partner remotes, fetching, comparisons and ordered cherry-picks while excluding the unrelated diagnostics change. Perform the walkthrough in the real application and capture screenshots of its meaningful actions and intermediate results, as in the APEX walkthroughs, documenting required extensions and any unavoidable terminal steps. Use only synthetic training data in an isolated VS Code window, capture that window alone after checking visible content, and keep sensitive information out of screenshots, chat/tool output and retained artifacts.

Test: Follow the illustrated walkthrough in fresh training clones, demonstrate one fix transferred from 1.x to 2.x and three dependent changes transferred back with diagnostics excluded, verify source attribution and before/after comparisons, and confirm screenshots show the actual VS Code execution, match the written steps, contain only the intended application window and disclose no sensitive information in images, chat/tool output or retained artifacts.

Status: Done

### PBI-134. Teach the staged Foundation upgrade as an advanced exercise

Provide a separate advanced exercise for learners who have completed the E.29 page transfer. Show how to upgrade the shared Foundation database API and migrate Hello and World independently while preserving greeting history and configuration. Give CLI and VS Code learners a way to verify that the other component remains available during each maintenance window.

Test: Replay both modes from the E.29 handoff and demonstrate mixed-version operation, successful reads and writes by the active component during each window, rollback and retry, and intact history and configuration after both migrations.

Status: Proposed

### PBI-136. Install selected Oracle Database and APEX versions on Podman

Provide a standalone cleanup command that removes all Oracle/APEX stacks in the Podman lab or only the selected stacks, including the persisted data of each stack removed. Initialization defaults to all-stack cleanup, with an explicit option to preserve the existing stack and its data when two stacks are needed. Use the existing APEX_CICD installer to install and report the requested supported Oracle Database and APEX versions and a compatible ORDS version. Store installer-provided default passwords in a mode 0600 cache file in the user's home directory and let users who change a password manually update the cache to match.

Test: Demonstrate selective cleanup, all-stack cleanup, and default initialization, verifying that targeted stacks and data are removed and untargeted stacks and unrelated Podman workloads remain, then verify that explicit preservation keeps both stacks usable at their requested versions with separate connections, intact retained data, APEX access through ORDS, and working passwords cached with mode 0600 and verified privately.

Status: Done

### PBI-137. Install Foundation CLI tools on macOS with version control

Provide a user-friendly macOS installation of the command-line tools required by Foundation lessons E.27 through E.30, including Bash, Git, GitHub CLI, Python, Java, SQLcl and the Podman CLI where applicable. Use native macOS installation techniques such as Homebrew and supported vendor installers, default new selections to the latest stable releases, and let the learner explicitly select or retain tool versions with clear compatibility and availability feedback. Learners can supply compatible existing tools and manage their selections through private home-directory configuration; the installed latest SQLcl release does not waive the selected Git state’s exact release/build requirement before PROJECT operations. Keep shared requirements, version selection and user reporting ready for future Windows and Linux support, with implementation of those platforms deferred to their separate backlog items.

Test: Demonstrate macOS setup from a fresh learner shell using latest-stable defaults, explicit version selections and compatible existing tools, report the actual selected paths and releases/builds, and verify that the applicable lesson checks pass with a Git-compatible tool selection while unavailable or incompatible selections produce actionable feedback without silent substitution.

Status: Done

### PBI-138. Verify Foundation lab readiness before running a lesson

Use the existing read-only checks to verify the selected lesson’s actual CLI tool versions and required GitHub access, initially on macOS. For database lessons, also verify the intended Oracle PDB and APEX/ORDS endpoints without installing, resetting or deploying anything. Report independently detectable problems together with specific causes, unchecked dependencies and corrective actions before any push, app reset or deployment. Finish with a clear terminal summary and a keepable, printable HTML summary of selected tools, configuration, readiness and next steps, including applicable database endpoints and password locations without values, with HTML enabled by default and options to disable and regenerate it.

Test: Show that a valid configuration passes and that a wrong SQLcl build, insufficient repository permissions or a wrong database target each produces a specific pre-mutation refusal, then verify consistent user-friendly terminal/HTML summaries and the HTML disable/regenerate behavior.

Status: Done

### PBI-139. Configure Foundation labs to use a learner-provided Oracle stack

Expose the existing E.29 and E.30 option to use a learner-provided Oracle Database, APEX, and ORDS stack. Present it alongside local stack installation, before lab schema and app configuration. Let learners supply the Oracle PDB connection string, the ORDS URL, and the required passwords through the private credential entry supported by the lesson.

Test: Follow the published E.29 and E.30 setup from a fresh learner session against a compatible, separately hosted training PDB, verify the supplied connection and credentials, and configure the lab schema and deploy the baseline to the intended app without exposing passwords.

Status: Proposed

### PBI-140. Support Foundation CLI setup and readiness on Windows

Provide a user-friendly Windows-native installation and selection of the Foundation CLI tools, including the Bash environment required by the lessons. Support the same latest-stable defaults, explicit version choices and compatible learner-provided tools through home-directory configuration, while enforcing the selected Git state’s toolchain compatibility before native PROJECT operations. Provide lesson-specific read-only readiness checks and the same terminal and keepable HTML summaries without exposing passwords.

Test: Replay setup and readiness in a fresh supported Windows learner session with default and explicit version selections and compatible existing tools, verify actionable refusal for incompatible tools, permissions and targets before mutation, and verify terminal/HTML reporting and its disable/regenerate options.

Status: Proposed

### PBI-141. Support Foundation CLI setup and readiness on Linux

Provide user-friendly installation and selection of the Foundation CLI tools on explicitly supported Linux distributions using their native installation facilities. Support the same latest-stable defaults, explicit version choices and compatible learner-provided tools through home-directory configuration, while enforcing the selected Git state’s toolchain compatibility before native PROJECT operations. Provide lesson-specific read-only readiness checks and the same terminal and keepable HTML summaries without exposing passwords.

Test: Replay setup and readiness in a fresh learner session on each declared supported Linux distribution with default and explicit version selections and compatible existing tools, verify actionable refusal for incompatible tools, permissions and targets before mutation, and verify terminal/HTML reporting and its disable/regenerate options.

Status: Proposed

### PBI-142. Assess pipeline verification and Oracle runner costs

Assess whether native SQLcl verification should run in the pipeline and whether creating an Oracle database on each runner is justified. Evaluate confidence, execution time, resource cost, isolation and reproducibility before recommending an approach. Retain the current required checks until the Product Owner accepts the analysis.

Test: Present an evidence-backed comparison and recommendation covering verification coverage, runner startup cost, isolation and reproducibility for a Product Owner decision.

Status: Proposed
