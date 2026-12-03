# APEXlang and SQLcl PROJECT investigation

Research date: 2026-12-02. Scope: published capabilities and project implications for [PBI-096](../BACKLOG.md#pbi-096-investigate-apexlang-cicd-against-current-sqlcl-project-use-cases), assigned to [E.23](../PLAN.md#sprint-e23---investigate-apexlang-cicd-against-sqlcl-project-use-cases). This is desk research, with no tool installation, conversion, pipeline change or deployment. The [source ledger](../progress/E.23/sources.md) identifies inspected sections, dates and limitations. The [initial research](cicd-research.md#apexlang-cicd-investigation--2026-12-02) supplies context. The [SRS](srs.md#use-cases-and-success-criteria) owns requirements and actor goals, and [architecture](architecture.md#native-technology-responsibilities) owns technology responsibilities. [Walkthrough](../progress/E.23/sprint_E.23_increment_demo.md) and [evidence checklist](../progress/E.23/requirements-evidence.md) explain review and coverage.

## Finding

Oracle explicitly announces APEXlang application support in SQLcl PROJECT 26.2. This gives a credible native integration path to investigate. APEXlang represents application definitions as editable source and offers compiler checks and selected-file developer imports. These capabilities could improve review and private development feedback. This project has not measured those benefits or qualified an APEXlang release. [SQLcl 26.2 release notes](https://www.oracle.com/tools/sqlcl/sqlcl-relnotes-26.2.html), [APEX 26.2 SQLcl guide](https://docs.oracle.com/en/database/oracle/apex/26.2/apxdc/using-sqlcl-apexlang.html).

The recommended next step is a separately authorized, isolated qualification experiment using native PROJECT, after resolving its exact APEXlang configuration and artifact/compilation semantics. Retain the current approved delivery path while evaluating it. Published support does not establish our concurrency, provenance, recovery or retained-data acceptance criteria.

## Prerequisites and version boundaries

Oracle’s getting-started page gives APEX 26.1 and client 26.1.2 or greater as the initial baseline. SQLcl PROJECT support arrives in 26.2. Selected-file imports need APEX 26.2 source and target according to the expert guidance. Translation-repository capture needs APEX 26.2 with SQLcl 26.3. VS Code compare/pull guidance names extension 26.3. These are distinct feature prerequisites, not interchangeable version requirements. [Getting started](https://www.oracle.com/apex/ai-application-generator/), [file-level import](https://blogs.oracle.com/apex/introducing-file-level-import-with-apexlang-in-oracle-apex), [platform enhancements](https://blogs.oracle.com/apex/oracle-apex-26-2-additional-platform-enhancements).

The project’s recorded stack is APEX 24.2 with SQLcl build 25.4.1.022.0618 in [E.20](../progress/E.20/sprint_E.20_design.md) and subsequent qualification. This research reads those records; it does not inspect a live installation or presume compatibility with APEXlang. NFR-5 requires the actual SQLcl release to match project metadata and the same approved build in developer and automated processing. A later upgrade must review metadata, pins/checksums and historical-tag version selection together, followed by native pipeline and preservation validation. The generic expert recommendation to update tools does not override this project policy. See [toolchain compatibility](architecture.md#sqlcl-project-toolchain-compatibility).

SQLcl’s changelog lists a PROJECT APEXlang static-file corruption fix in 26.2.2, layout fixes in 26.3.1, and security fixes in 26.3.2. Release 26.2 notes also list a fixed application import-offset issue. These findings make asset fidelity and identity regression essential to future qualification. No exact newer build/checksum is selected by this report. Release notes name Java 17, 21 or 25 for SQLcl 26.2 and a supported GraalVM JavaScript runtime for local JavaScript scripting. Verify the chosen release’s prerequisites independently. [Changelog](https://www.oracle.com/tools/sqlcl/sqlcl-changelog.html), [26.2 release notes](https://www.oracle.com/tools/sqlcl/sqlcl-relnotes-26.2.html).

APEXlang metadata records the language’s MMD version in `.apex/apexlang.json`. The APEX guide says to preserve it until a native re-export updates it. Compiler context includes deployment settings and may include connection metadata. Connected and disconnected validation therefore need separate interpretation. [APEX guide](https://docs.oracle.com/en/database/oracle/apex/26.2/apxdc/using-sqlcl-apexlang.html), [SQLcl APEXlang reference](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/26.1/sqcug/apexlang.html).

## Native PROJECT lifecycle

The following operation responsibilities come from the [PROJECT reference](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/26.3/sqcug/project.html). The qualification implications are project analysis. This reviewed reference documents the generic lifecycle but does not explain an exact APEXlang configuration property or the internal artifact compilation boundary. Targeted Oracle documentation/blog searches did not resolve those details. They remain open, without an invented property or execution recipe.

### Init and config

Native init establishes the project and config manages its settings. Assess how an existing accepted project enables APEXlang, preserves application mappings and selects its SQLcl version. Compare generated metadata in an isolated future project. Never silently change version metadata to bypass compatibility checks. Git supplies the accepted baseline.

### Export

Native export captures database sources. The release notes establish PROJECT APEXlang support. Standalone APEX export supports APEXlang and SQL representations, including combined output, but that does not prove PROJECT uses identical options. Establish complete capture of application definitions, assets, translations, plug-ins, subscriptions and supporting objects, alongside schema objects. Review deletion removal and overwrite behavior. Keep only one accepted source authority after any qualification comparison. [Export guide](https://docs.oracle.com/en/database/oracle/apex/26.2/apxdc/exporting-and-importing-applications.html).

### Stage

Native stage creates changesets. Determine how APEXlang edits, renames and deletions become changesets and how database dependencies and generated assets are ordered. Retain export, review, commit and test-before-stage discipline. A clean textual merge cannot establish successful combined import or correct behavior.

### Verify

Native verify checks project consistency. APEXlang validation compiles source and reports errors. Treat those as distinct checks. utPLSQL/apxTest and browser checks still assess data/API/UI behavior and authenticated test evidence. Neither compiler success nor project verification proves greeting correctness, authorization or history preservation.

### Release

Native release freezes staged work into a versioned release. Determine which APEXlang and generated files enter that release and whether format changes affect earlier releases. Keep format upgrades separate from feature commits and preserve historical native releases.

### Gen-artifact

Native gen-artifact packages the project state. Inspect a future archive to determine source, generated SQL, metadata/compiler inputs and whether target-time compilation remains necessary. The current immutable archive and provenance contract still governs promotion. Verify actual archive bytes and contents, rather than assuming a source ZIP equals a qualified release.

### Deploy

Native deploy consumes the artifact and invokes its installer. Establish compiler/tool needs, application/workspace/schema/offset mapping, fresh/upgrade/repeat semantics and partial-failure state. Promote the same qualified archive to user_acceptance_test under exclusive target ownership. Standalone selected-file imports remain a potential private-development technique, not an accepted alternate controlled release route.

## Use-case assessment

Each paragraph below maps the actual [SRS use case](srs.md#use-cases-and-success-criteria) to published capability, project inference and an unresolved qualification check. Human actors remain A-01 Developer, A-02 Reviewer/Packager, A-03 Delivery operator and A-04 Laboratory user, with A-05 Git hosting as supporting system. APEXlang and its compiler are implementation components, not new actors.

### UC-1 — Establish or upgrade the database foundation

A-03 needs a known compatible Foundation and preserved existing data, including Foundation-only operation before an application exists. PROJECT retains database migration ownership. APEXlang supplies application source, so no additional evidence establishes Foundation version compatibility or preservation. Later qualification must install Foundation without requiring an APEX export, then exercise compatible upgrade and incompatible/stale-target refusal. This is inference from the SRS and native lifecycle, not a missing APEXlang feature claim.

### UC-2 — Configure a component

A-04 must change Hello and World independently and reject invalid configuration without partial writes. Compiler checks can reject malformed definitions, while application processes and database transactions determine behavior. Retain positive and negative API/browser cases for both components. The desk review supplies no behavioral pass. Preserve native utPLSQL responsibility and trace changed `.apx` embedded code to applicable suites.

### UC-3 — Record and inspect a greeting

A-04 needs exact greeting/history semantics and all-field retention through upgrades. Editable definitions can describe relevant pages, but compilation cannot establish the stored values or transaction outcome. A future native packaged upgrade must preserve seeded history/configuration and confirm subsequent greetings in the browser and database. Do not equate application export with business-data backup or migration.

### UC-4 — Deliver a reviewed change

A-03 delivers reviewed source through validation, packaging and same-byte promotion. PROJECT support is documented, while archive/compiler details remain unresolved. Determine complete source-to-archive provenance, disposable integration qualification, target mapping, wrong-target refusal and serial deployment. Retain fresh install, upgrade and repeat checks plus identity/data comparison. No standalone APEX import becomes a production promotion bypass.

### UC-5 — Reconcile drift or repair a failed delivery

A-03 needs to detect and reconcile target drift and partial mutations without losing retained data or concealing failed state. Expert compare/pull guidance assists authoring; it does not establish deployment fencing, rollback or safe repeat. Qualification must inject interruption around schema and application changes, inspect native migration history and identities, then verify reviewed repair or safe repeat. Native Working Copies remain break-glass under the SRS. No evidence here proves atomic rollback.

### UC-6 — Reproduce the laboratory cycle

A-03 needs another operator to reconstruct the cycle from Git. Preserve MMD/compiler inputs, exact build/checksum, assets, schema dependencies, mappings and operating prerequisites in a future experiment. Identify any online compiler/metadata acquisition and prove the actual headless path from a clean authorized host. An optional editor or AI agent cannot become an unrecorded pipeline dependency. Historical SQL-export reproduction evidence does not qualify APEXlang.

### UC-7 — Review and integrate developer changes

A-01 with A-02 reviews current combined candidates. Finer source granularity and expert compare/pull guidance may ease review, but cannot resolve semantic conflicts automatically. Check simultaneous Hello/World work and same-component rejection, shared definitions, page identities and embedded dependencies in one application. E.20’s three-app experiment leaves the single-app journey unqualified. Retain component reservations, combined import, backend tests and browser/history checks after a merge. [E.20 design](../progress/E.20/sprint_E.20_design.md).

### UC-8 — Onboard a developer

A-01 needs verified identity, repository access and a private usable authoring area. New APEX/client feature prerequisites expand the documented toolset, while editor setup remains optional if a supported headless path suffices. Qualify actual authentication, workspace/schema and independent developer isolation with the chosen build. No new credentials belong in scratch. The prepared-host exception does not authorize new-host credential copying.

### UC-9 — Prepare a task from the accepted baseline

A-01 reserves the complete component scope before branch/target preparation or managed editing. APEXlang files and selected-file imports do not implement that atomic reservation. Reconstruct the accepted source in an owned private area and validate dependencies. Later qualification must retain exactly-one-winner same-Hello reservation, concurrent distinct-component ownership, losing-request refusal before mutation and safe cancellation. Compare/pull alone does not meet those criteria.

### UC-10 — Capture and submit an application change

A-01 captures a reviewable diff including deletions, commits it and submits a PR. Oracle documents editable `.apx` source. Expert upgrade guidance explains format churn, removal of orphan files and metadata/default changes. Qualify add/edit/delete/rename and shared-component capture, static-file byte fidelity and a clean repeat export. Preserve Foundation-only capture without an app. Scope expansion still needs reservation before capture. [Upgrade guidance](https://blogs.oracle.com/apex/upgrading-apexlang-for-a-new-apex-release).

### UC-11 — Verify delivery and prepare the next task

A-01/A-04 must relate observed target behavior to the accepted Git/archive identity and refresh without losing uncaptured work. A language representation changes neither responsibility. Qualification must correlate native release receipts and actual installed identities/history, then preserve local edits during refresh. Missing behavior or mismatched provenance enters UC-5. No read/refresh guarantee is inferred from import availability.

### UC-12 — Establish the initial Git source baseline from an application

A-01 with A-02/A-03 captures a consistent authorized source application plus dependencies, reviews secrets and reconstructs it before baseline acceptance. Oracle documents SQL/APEXlang export options. Compare both in a future controlled experiment to expose missing assets, translations, plug-ins, subscriptions and supporting objects, while capturing schema definitions separately. Verify a consistent capture window and identity mapping. Accept one canonical representation only after reconstruction evidence. Export alone cannot establish completeness.

## Source capture, collaboration and recovery limits

Steve Muench’s November 4 upgrade article recommends a separate format-upgrade commit and explains metadata, shared-component layout and omitted-default changes. The project implication is to isolate representation churn and test semantic equivalence, including generated artifacts that authors should not hand-edit. Native orphan removal helps source hygiene but must be exercised in an isolated checkout because it can remove files. [Upgrade article](https://blogs.oracle.com/apex/upgrading-apexlang-for-a-new-apex-release).

Chaitanya Koratamaddi and Ashwin Rao’s October 6 article describes selected-file imports into an existing application, plus compare/pull before import. This could reduce a developer’s import scope. It establishes neither dependency closure nor deletion/recovery semantics for our full application. Its shared-workspace workflow also differs from the accepted private-development and component-reservation policy. Evaluate the technique inside those boundaries. [File-level import article](https://blogs.oracle.com/apex/introducing-file-level-import-with-apexlang-in-oracle-apex).

Kornana Shanmukh and Aravind Madhavan’s November 11 article documents translation artifacts and subscription mapping in APEX 26.2, with client prerequisites. Translation identity retention is specific vendor behavior, not proof of our complete application-identity and business-data requirements. Qualify subscriptions across workspaces and retain generated translation SQL alongside the required source. [Platform article](https://blogs.oracle.com/apex/oracle-apex-26-2-additional-platform-enhancements).

The reviewed command reference allows inferred/generated identity values or prompting when deployment settings are incomplete. It also names both `-applicationid` in prose and `-id` in its import option table. This documentation inconsistency is a reason to inspect exact-build native help and fail-closed automation in future qualification. Do not publish a guessed override command. PROJECT-specific offset handling and the existing target checks need their own tests. [APEXlang command reference](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/26.1/sqcug/apexlang.html).

## Qualification questions

Q1: What exact native PROJECT configuration enables APEXlang, and what metadata/version changes does it require? Resolve using exact-build help or Oracle clarification before any conversion. The reviewed PROJECT command reference and targeted Oracle searches leave this undocumented here.

Q2: Does stage/package include source, compiled SQL, MMD and generated assets, and does deploy compile again or need network access? Inspect native changesets/archive/install behavior under the chosen pinned build. Do not introduce a custom compiler wrapper as a substitute.

Q3: Does full capture/reconstruction preserve add/edit/delete, binary assets, translations, plug-ins, subscription mappings and supporting objects? Compare original/export/reconstructed definitions and bytes, including clean repeat export. Supporting objects cannot substitute for explicit migration/history policy.

Q4: Which explicit mappings preserve application, component and import-offset identities, private settings and retained rows through install/upgrade/repeat? Exercise wrong-target refusal and partial-failure/repair. Language validation alone is insufficient.

Q5: Does one-app Foundation/Hello/World collaboration preserve reservation, combined-candidate testing and authenticated evidence freshness with the new source paths? Reuse accepted assertions with reviewed dependency mapping and fresh affected real execution. The future experiment must include semantic conflict and stale-definition cases.

Q6: What usable review/import benefit and added qualification/upgrade cost result? Measure comparable changes, review scope, runtime and asset fidelity only in a future experiment. No performance numbers or cost saving are available from this desk review.

These are unresolved research results and proposed experimental checks. They do not prove impossibility, are not external blockers to PBI-096, and are not newly assigned backlog work.

## Recommendation

Proceed only to a separately authorized, bounded native-PROJECT qualification experiment, starting with Q1/Q2 before a full environment upgrade. The documented integration and source granularity justify further evaluation. The existing approved stack cannot provide the requested newer features by assumption, and patch-specific asset/identity fixes make immediate adoption unjustified.

Retain current SQLcl PROJECT release ownership, Git history authority, visible GitHub Actions sequencing, utPLSQL behavioral checks and browser verification. Evaluate one exact APEX/client/compiler/build combination on disposable targets, pin downloads/checksums, isolate format churn and preserve compatible tool selection for previous Git states. If native PROJECT cannot satisfy an accepted criterion, return the evidenced technology/requirement mismatch and alternatives to the Product Owner before replacing a native responsibility.

PBI-096 delivers the investigation. It makes no production-readiness, Lifecycle Architecture acceptance or toolchain-adoption decision. PBI-093, PBI-094 and PBI-095 remain separate Proposed work. At research completion, qualification remained an unregistered next-step recommendation; the subsequent Product Owner requests below register and schedule the experiments without activating execution.

## Proposed APEXlang replay and mixed-staging experiments — 2026-12-02

The Product Owner refined the initial paired-replay proposal to avoid a new classic execution campaign: replay representative completed user stories in APEXlang and compare them with historical E.x evidence. Add one mixed-format release scenario in which a classic contribution and an APEXlang contribution retain separate native staging within the same repository and delivery session. This replaces the earlier plan for two complete replay modes and two common-format authoring experiments. [BACKLOG](../BACKLOG.md#pbi-097-qualify-apexlang-sources-in-the-existing-native-project-pipeline) owns the revised PBI-097 through PBI-103 acceptance criteria, [SRS](srs.md#use-cases-and-success-criteria) retains product acceptance authority, and [PLAN](../PLAN.md) retains scheduling and activation authority. [README](../README.md#apexlang-cicd-investigation) provides reciprocal navigation. On the Product Owner's subsequent planning request, the seven proposals were assigned across E.24 and E.25 as described below, retaining their identifiers, order, criteria and root Proposed status. At that planning decision both sprints remained Planned; this paragraph is historical planning rationale, not execution evidence or an adopted implementation design.

### Sprint grouping and evidence reuse

Two sprints are the minimum practical planning choice for this scope, not a universal standard or a calendar-duration promise. The approach follows the project's [P4 coherent-outcome policy](../RUPStrikesBack.patch/RUP_patch.md#p4-a-sprint-may-deliver-multiple-coherent-outcomes) and RUP's documented risk-driven iteration practice in [IBM's project-planning guidance](https://public.dhe.ibm.com/software/rational/web/whitepapers/2003/tp151.pdf#page=4). One sprint would combine unresolved native source/compiler and fidelity risks with all dependent comparative user journeys; two provide a bounded usable qualification result before that wider exercise. A third sprint for comparison or mixed-format negative cases would duplicate preparation and review of the same observations. The Product Owner subsequently selected YOLO mode for both sprints and explicitly authorized committing and pushing this backlog/planning increment. Both remain Planned; sprint execution and toolchain adoption are not activated by publication.

[E.24](../PLAN.md#sprint-e24---qualify-native-apexlang-processing-and-test-evidence) assigns PBI-097/PBI-098/PBI-101: native APEXlang lifecycle, reconstruction fidelity and representation-aware test/evidence integration. These share one pinned toolchain and fixture and produce the executable foundation for replay. Select the historical source/evidence references once, reuse actual E.21/E.22 assets where applicable, and capture native lifecycle and test observations against all matching item criteria instead of running one lifecycle per PBI. Verify the actual PBI-093–095 prerequisite behavior; their Proposed status is not proof of implementation, and scheduling PBI-101 does not assign that broader work or waive its criteria. Any unavailable prerequisite outside the assigned scope needs an explicit dependency disposition before the affected criterion can pass.

[E.25](../PLAN.md#sprint-e25---replay-apexlang-stories-and-qualify-mixed-format-staging) assigns PBI-099/PBI-100/PBI-102/PBI-103: representative APEXlang story replay, the same-application mixed-staging release and stale/conflict cases, and comparison against historical classic evidence. Reuse E.24's pinned inputs and fixture specification, with prepared targets reused only after ownership, isolation and reset checks. Cite E.24 executions for exact overlapping story assertions where applicable, extend the mixed-staging fixture only for its negative cases, and derive comparison directly from these runs. This is one coherent developer-to-release demonstration with a comparison, not separate positive replays for each backlog item.

Historical classic records provide comparison and applicability evidence; they never attest the new candidate. Each new integrated or release candidate receives fresh required validation, and changed tool/source/trust dependencies repeat affected checks. Do not rerun every E.x iteration, recreate the classic implementation, repeat unchanged migration research or run a paired benchmark campaign. Missing historical timings remain unknown. Evidence of unsupported mixed staging can satisfy only the limitation outcome explicitly allowed by PBI-099/PBI-100, without claiming coexistence; other unmet acceptance requirements remain unmet. These planning dependencies do not introduce a custom lifecycle stage, alternate deployment authority or automatic activation of E.25.

### Practice and responsibility boundaries

There is no universal standard prescribing this APEX replay workflow. The selected established practice is risk-based and history-based regression test selection, documented in section 2.2.1 of the [ISTQB Advanced Test Analyst syllabus](https://www.istqb.org/wp-content/uploads/sdm-uploads/ISTQB-CTAL-TA-Syllabus-v4.0-EN.pdf#page=27), with this project's [deliberate validation policy](test-profile.md#deliberate-validation-design) governing coverage and safe evidence reuse. These are professional testing guidance and local policy, respectively. Using historical classic observations as the comparison baseline is an intentional project decision to reduce experimental cost; it does not make old evidence an acceptance result for a new APEXlang candidate.

Oracle documents combined SQL/APEXlang capture in the [export guide](https://docs.oracle.com/en/database/oracle/apex/26.2/apxdc/exporting-and-importing-applications.html), validation/import in the [APEXlang guide](https://docs.oracle.com/en/database/oracle/apex/26.2/apxdc/using-sqlcl-apexlang.html), and lifecycle operations in the [PROJECT reference](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/26.3/sqcug/project.html). The export and PROJECT references were rechecked on 2026-12-02. These vendor mechanisms do not by themselves establish that classic and APEXlang staging can safely compose changes to the same application. Exact-build native behavior remains an experimental question.

SQLcl PROJECT retains export, stage, verification, release, packaging and deployment ownership; database migrations retain schema evolution and their existing recovery duties. GitHub Actions retains visible workflow sequencing. Data preservation is a focused assertion on the APEXlang upgrade, not a new APEXlang backup or migration programme. Exercise compiler/import failure handling only where its timing or effects change the delivery boundary, retaining actual partial-state evidence and the existing repair procedure. Reuse unchanged migration and platform evidence with a documented applicability argument, and run fresh affected tests when source, toolchain or shared-input changes invalidate that argument. Broader unresolved product requirements remain explicit.

### APEXlang qualification and story replay

[PBI-097](../BACKLOG.md#pbi-097-qualify-apexlang-sources-in-the-existing-native-project-pipeline) resolves native APEXlang configuration, exact-build compatibility, compiler inputs/timing and archive semantics before dependent qualification. [PBI-098](../BACKLOG.md#pbi-098-verify-apexlang-application-capture-and-reconstruction-fidelity) demonstrates APEXlang reconstruction from an accepted source baseline, including identities, deletions and assets, with historical classic capture as the reference. Neither requires another full classic lifecycle or round trip. A focused classic check is justified only by an evidenced compatibility gap or the mixed-staging scenario.

[PBI-101](../BACKLOG.md#pbi-101-validate-apexlang-aware-test-selection-and-evidence-freshness) extends only representation-dependent selection/evidence inputs, including embedded code and shared definitions. It builds on PBI-093 through PBI-095 without duplicating their general CLI, manual recording or evidence-reuse work, and retains required fresh complete integration/release validation. Establish actual prerequisite availability during elaboration rather than inferring implementation from backlog status.

[PBI-102](../BACKLOG.md#pbi-102-replay-representative-completed-user-stories-using-apexlang) selects one representative per unique already demonstrated actor outcome and changed format boundary, not one per historical sprint. Link each new APEXlang execution to the original story, actual classic execution evidence, known source revision, synthetic fixtures and assertions; state any missing baseline information. The [validation programme](validation-programme.md) supplies capability context. Preserve historical sprint records and identify why overlapping iterations add no coverage. The following candidate stories guide later elaboration without creating new sprint assignments.

For UC-2/3/10, reuse the [E.5 page-to-package story](../progress/E.5/sprint_E.5_increment_demo.md) and [E.6 authenticated component story](../progress/E.6/sprint_E.6_increment_demo.md). Execute the representative page or embedded-code changes through APEXlang with relevant positive, rejection and browser checks, comparing observed behavior with the recorded classic results. Required backend checks run against the new candidate; separate fixture research and every transaction interleaving are not repeated merely because the source format changed.

For UC-4/7/11, replay a representative [E.3 native release journey](../progress/E.3/sprint_E.3_increment_demo.md), with applicable later provenance evidence as the historical reference, through an APEXlang installation/upgrade/repeat sequence. For candidate gating, use the [E.21 test/evidence journey](../progress/E.21/sprint_E.21_increment_demo.md) and a representative current-candidate rejection, avoiding repetitions of equivalent earlier local and later hosted exercises. A historical success cannot replace new assembled-candidate validation. The mixed-staging execution may supply overlapping replay assertions when its exact inputs and observations support them.

For UC-6/8/9/12, demonstrate the minimum APEXlang baseline reconstruction, private-area preparation and fresh-checkout processing needed for the selected story, using declared compiler/tool inputs. This bounded reproduction does not establish broader independent-operator acceptance by itself. For UC-1/5, repeat affected application-installation and failure-boundary cases with a representative retained-data assertion; unchanged Foundation backfill, dual-write and maintenance-window research remains reusable where applicable. Cases never proved within a single application must be labelled new qualification rather than historical replay.

### One release with classic and APEXlang staging

[PBI-099](../BACKLOG.md#pbi-099-assemble-classic-and-apexlang-staging-in-one-native-release) is the added coexistence scenario: one developer changes Hello through Builder/classic capture and another changes World through APEXlang in private copies of the same logical application. Stage the classic contribution and the APEXlang contribution independently using native PROJECT, preserving attributable staging in the same repository, then assemble and deliver one native release during the same controlled delivery session. Component reservations and reviewed current-candidate validation remain in force. Separate source formats must not become two independently authoritative snapshots of the final application.

Determine whether native changesets carry cumulative whole-application snapshots or composable changes, what source and format configuration each stage needs, and how the installed result preserves both contributions. Two different applications in one release may establish a narrower capability, but cannot satisfy this same-application goal. Likewise, converting both contributions to one format before staging proves mixed authoring only; it does not prove the requested mixed staging. Do not silently substitute either narrower result.

[PBI-100](../BACKLOG.md#pbi-100-verify-conflicts-and-stale-state-handling-in-mixed-staging) extends that same fixture with stale or overlapping definitions, verifying that later installation cannot silently erase the earlier developer's work and still receive accepted release status. Correct the conflict through reviewed integration and fresh combined validation. Reuse the successful mixed release observations rather than execute another full positive journey. If PROJECT cannot perform the required composition, preserve reproducible native mismatch evidence, leave coexistence unqualified and return supported alternatives for a Product Owner decision; do not build a replacement staging/deployment framework. Existing technology ownership is unchanged.

### Historical comparison and its limits

[PBI-103](../BACKLOG.md#pbi-103-compare-apexlang-replay-with-historical-classic-evidence) consumes new APEXlang and mixed-staging runs alongside existing classic E.x records. Compare correctness and observable workflow differences first. Use source churn, conflicts, authoring/review effort, feedback/release times, setup and fidelity measures only where both records provide a meaningful basis; missing classic measurements remain unknown. No new classic benchmark campaign is required.

Record the actual source, versions, host/resources, workload, assertions, authoring style, setup/cache state and measurement sample counts for each historical and new observation. This is a historical comparison, not the controlled paired experiment described by the [NIST guidance on paired observations](https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm). Explain differences in conditions and avoid attributing timing improvements solely to APEXlang. Fresh focused classic execution is reserved for an evidenced gap or affected boundary and must state why historical evidence cannot answer that specific question. The resulting evidence can support a practical adoption recommendation without claiming isolated causal savings, comprehensive use-case qualification or production readiness.

## E.24 observed qualification checkpoint

The separately authorized E.24 experiment now records actual native configuration, target-time compilation, attributable archives and mapped application reconstruction. Add/edit/delete/rename/shared definition checks, binary bytes, repeat capture and real runtime behavior are observed. Source/target internal ID changes and native diagnostic limitations remain explicit. This updates the runtime questions with evidence, without turning historical research into a new candidate pass or claiming production adoption. The existing prepared-target ABI resolves the narrow execution path: version 0.3.0 runs sixteen real native cases and the existing authenticated PR action rejects a compiler-valid no-op. Fresh correction and all required gates pass; the 41-slide handover records verified outcomes and limits. See the [walkthrough](../progress/E.24/sprint_E.24_increment_demo.md), [requirement/evidence checklist](../progress/E.24/requirements-evidence.md) and [handover](../progress/E.24/sprint_E.24_handover.md).

## E.25 observed replay and mixed-staging checkpoint

The separately authorized [E.25 execution](../progress/E.25/sprint_E.25_handover.md) now preserves real Builder capture, independently staged classic/APX sources for the same logical application and native combined verification failures under both global modes. [The exact native limitation](../progress/E.25/mixed-staging-result.md) leaves coexistence and cross-format protection unqualified, without a substitute implementation. [Story selection](../progress/E.25/story-selection.md) and [comparison](../progress/E.25/comparison.md) connect actual new source/candidate/application observations to classic E.5/E.6/E.21 evidence and identify unavailable measures and version/host/workload differences. The [walkthrough](../progress/E.25/sprint_E.25_increment_demo.md), [checklist](../progress/E.25/requirements-evidence.md) and [tests](../progress/E.25/sprint_E.25_tests.md) govern actual verified scope and remaining final qualification/closure, not this earlier research narrative. BUG-1's actual hosted fault/clean result pair preserves reports and propagates cleanup failure correctly. Existing production metadata/adoption and broader product acceptance stay separate.

## Combined delivery resolution — 2026-12-03

The Product Owner rejected an overall green interpretation of E.24/E.25. APEXlang-only qualification/replay passed, but separately staged Classic and APEXlang contributions failed combined native verification for the same application, and no combined deployment preserving both changes was demonstrated. Historical PBI-099/PBI-100 Done states reflected their original allowance for a reproduced limitation, not delivery success. The [corrected E.24 report](../progress/E.24/sprint_E.24_closure.md#reporting-correction--2026-12-03) and [corrected E.25 report](../progress/E.25/sprint_E.25_completion_report.md#reporting-correction--2026-12-03) supersede that reporting interpretation while preserving original run evidence.

[PBI-104](../BACKLOG.md#pbi-104-resolve-combined-classicapexlang-delivery-for-the-same-app) is the explicit follow-up, still Proposed and now assigned to [Sprint E.26](../PLAN.md#sprint-e26---resolve-combined-classicapexlang-delivery-for-the-same-app), activated in YOLO mode by subsequent Product Owner execution direction on 2026-12-03. The current execution evidence follows below. Acceptance requires a successful native combined deployment and safe repeat preserving both independently staged contributions and existing data in one application, with fresh combined-candidate validation and stale/conflict handling. Only regular Oracle-documented paths may be used, without hacks, bypasses, manual generated-payload patches or custom delivery substitutes. Common-format staging, two applications or separate releases cannot silently replace the requested result.

The only exception requires an explicit claim in authoritative Oracle documentation establishing technical impossibility for the exact scenario and toolchain, with a cited passage and reproducible native evidence. The existing failure and documentation silence alone do not satisfy that exception; no such Oracle claim is established by E.25. Any impossibility outcome must label the capability unavailable. Oracle's [PROJECT reference](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/26.3/sqcug/project.html) and [APEX export/import guide](https://docs.oracle.com/en/database/oracle/apex/26.2/apxdc/exporting-and-importing-applications.html), rechecked on 2026-12-03, document lifecycle and capture mechanisms rather than proving the requested mixed composition or its impossibility. These are vendor references; the stricter acceptance is a Product Owner decision. The [project orientation](../README.md#combined-classicapexlang-delivery-correction--2026-12-03) provides reciprocal navigation.

### E.26 execution evidence

The active E.26 [walkthrough](../progress/E.26/sprint_E.26_increment_demo.md), [native results](../progress/E.26/sprint_E.26_tests.md) and [remaining-requirement audit](../progress/E.26/remaining-requirements.md) record fresh refusal in both native modes and after restaging. PBI-104 remains unresolved and PLAN remains Progress. These observations provide neither successful mixed delivery nor the required explicit Oracle documentation proof of impossibility. [README](../README.md#e26-native-mixed-delivery-investigation) provides the maintained entry point.
