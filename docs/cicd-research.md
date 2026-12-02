# APEX CI/CD approach and infrastructure procedure assessment

## APEXlang CI/CD investigation — 2026-12-02

This initial desk research is the starting input to [Sprint E.23](../PLAN.md#sprint-e23---investigate-apexlang-cicd-against-sqlcl-project-use-cases). The [reviewed investigation](apexlang-investigation.md) refines these findings with explicit lifecycle and use-case assessments, qualification questions and a [source ledger](../progress/E.23/sources.md). [PBI-096](../BACKLOG.md#pbi-096-investigate-apexlang-cicd-against-current-sqlcl-project-use-cases) owns acceptance; the [handover](../progress/E.23/sprint_E.23_handover.md) records its outcome. No implementation or toolchain-adoption decision follows from the research. [Project orientation](../README.md#apexlang-cicd-investigation), [SRS use cases](srs.md#use-cases-and-success-criteria) and [architecture](architecture.md#native-technology-responsibilities) retain their respective orientation, requirements and design authority. Earlier research below retains its historical context.

### Finding and source authority

APEXlang is a candidate application source representation within the existing native delivery model. Oracle's [SQLcl 26.2 release notes](https://www.oracle.com/tools/sqlcl/sqlcl-relnotes-26.2.html) explicitly announce PROJECT support for APEXlang. This is stronger evidence of integration than the availability of standalone APEX export/import commands, but does not establish that our complete workflow is qualified.

No universal industry standard defines an APEXlang CI/CD workflow or its mapping to SQLcl PROJECT. This investigation uses Oracle's documented native lifecycle as the vendor practice, while retaining the project's Git authority, reviewed candidates, immutable artifact promotion and qualification requirements as project decisions. Oracle product documentation and release notes establish supported interfaces; named Oracle expert blogs explain techniques and release-specific behavior. The mappings below are project analysis, not Oracle guarantees.

### Version prerequisites and export completeness

The [Oracle getting-started guidance](https://www.oracle.com/apex/ai-application-generator/) requires APEX 26.1 and SQLcl or SQL Developer for VS Code 26.1.2 or later for initial APEXlang support. Native PROJECT support arrives in SQLcl 26.2. The project's [E.20 qualified baseline](../progress/E.20/sprint_E.20_design.md) uses SQLcl 25.4.1.022.0618; the architecture records APEX 24.2. These existing versions cannot be presumed to support the new path. This investigation leaves them untouched.

Patch selection matters: the [SQLcl changelog](https://www.oracle.com/tools/sqlcl/sqlcl-changelog.html) records an APEXlang PROJECT static-file corruption fix in 26.2.2 and export-layout corrections in 26.3.1. These are reasons to assess an exact release/build and asset fidelity, not to adopt the newest download automatically. Historical Git states must retain their compatible toolchains under the existing NFR-5 policy.

Oracle's [APEX 26.2 platform enhancements](https://blogs.oracle.com/apex/oracle-apex-26-2-additional-platform-enhancements), by Kornana Shanmukh and Aravind Madhavan, document translation-repository inclusion with APEX 26.2 and SQLcl 26.3. Investigate static files, translations, plug-ins, subscriptions and supporting objects explicitly; a readable application export is not proof of complete dependency capture.

### Mapping the native PROJECT lifecycle

The [PROJECT command reference](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/26.3/sqcug/project.html) defines init/config, export, stage, verify, release, gen-artifact and deploy. Retain those native responsibilities. For init/config, investigate how an existing project selects APEXlang and how its version contract and application mappings are represented; this research has not established the exact configuration property, so it supplies no invented setting.

For export, compare native PROJECT capture with the standalone APEXlang representation and verify that deleted pages and shared definitions disappear correctly. For stage, inspect the native changesets produced from committed APEXlang changes, including database dependencies and import ordering. For verify, distinguish native project/source/changelog checks from APEXlang compiler validation and application tests. For release and gen-artifact, determine exactly which source, compiled or generated files the immutable archive carries and whether deployment recompiles them. For deploy, establish compiler/tool requirements, target mappings, safe repeat and retained-state behavior. PROJECT support is documented; these specific artifact semantics remain unresolved here.

The [SQLcl APEXlang command reference](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/26.1/sqcug/apexlang.html) documents export, validate and import. Validation compiles definitions and can work without a database connection; connection and deployment context can affect compilation. Import compiles and executes PL/SQL, with deployment-file settings and override options. This provides a possible early source check, not evidence that migrations, authorization, transactions or browser behavior pass. No standalone import is proposed as an alternative production release route.

### UC-8, UC-9 and UC-12: onboarding, task preparation and adoption

For **UC-8**, assess the supported APEX/client/compiler combination, private schema/workspace access and optional editor setup against the existing onboarding contract. The editor is a development convenience; headless delivery must be independently understood. For **UC-9**, reconstruct the selected accepted Git baseline in the developer area only after component reservation. APEXlang files and editor locks do not establish atomic ownership of Foundation, Hello or World.

For **UC-12**, compare application capture in APEXlang with the current SQL baseline, including database definitions, assets, deployment metadata and reconstruction coverage. Oracle documents portable [SQL and APEXlang exports](https://docs.oracle.com/en/database/oracle/apex/26.2/apxdc/exporting-and-importing-applications.html), including combined export formats. A dual export could aid a future comparison, but this investigation does not choose two authoritative source formats. Baseline acceptance still requires consistent capture, secret review and reconstruction evidence.

### UC-10 and UC-7: capture, review and integration

For **UC-10**, investigate whether readable page/shared-component files improve review of actual changes while preserving deletions, identities and declared scope. Steve Muench's [Upgrading APEXlang for a New APEX Release](https://blogs.oracle.com/apex/upgrading-apexlang-for-a-new-apex-release) explains that upgrades change MMD metadata, file organization and omitted defaults; generated artifacts may be noneditable. He recommends isolating the format upgrade in its own commit. This is Oracle expert guidance, and a reason to separate format churn from feature changes in any later qualification.

For **UC-7**, compare simultaneous Hello/World edits, same-component conflicts and shared definitions with the existing reservation and combined-candidate rules. The [E.20 experiment](../progress/E.20/sprint_E.20_design.md) used three separate applications and did not qualify concurrent edits within one application. APEXlang's file granularity is a promising investigation target, not evidence that semantic conflicts or that qualification gap disappear. Combined import, backend tests and browser checks remain necessary evidence.

### File-level import: development technique to assess

Chaitanya Koratamaddi and Ashwin Rao's [Introducing File-Level Import with APEXlang in Oracle APEX 26.2](https://blogs.oracle.com/apex/introducing-file-level-import-with-apexlang-in-oracle-apex) describes selected-file imports into an existing application, plus compare/pull before import to reconcile live edits. The [APEX 26.2 SQLcl guide](https://docs.oracle.com/en/database/oracle/apex/26.2/apxdc/using-sqlcl-apexlang.html) documents the selected-files option and whole-application default. This may shorten private developer edit/import feedback under UC-9/10. It does not establish dependency closure, deletion handling, concurrent deployment exclusion or equivalence to a complete release archive. Investigate those boundaries before considering any controlled-target use; the current full-application promotion contract remains authoritative.

### UC-1 and UC-4: Foundation and reviewed delivery

For **UC-1**, retain ordered native database migrations and Foundation-first assembly. An application definition language cannot be presumed to supply the project's component-version compatibility or retained-data guarantees. Initial Foundation-only work must still work without an application to export.

For **UC-4**, assess native APEXlang packaging against the existing reviewed-source-to-archive provenance, disposable integration qualification and promotion of identical archive bytes to user_acceptance_test. Investigate fresh installation, supported upgrade, repeat, app/workspace/schema mapping, import offsets and wrong-target refusal. The SQLcl 26.2 release notes also report a PROJECT import-offset fix, making identity preservation a concrete qualification concern. Source validation alone cannot authorize release publication.

### UC-5: drift, partial failure and recovery

Determine whether live APEXlang comparison can assist drift inspection without replacing the existing verified application fingerprint and independent schema-definition checks. Compare/pull is an authoring aid, not proof of a locked, unchanged deployment target. Research interruption after database DDL or application import, the relationship to native migration history, and which partial states permit safe repeat or a new reviewed repair. Availability of file-level import does not demonstrate atomic recovery, maintenance fencing or preservation of application identities and private user settings.

### UC-2, UC-3, UC-11 and UC-6: behavior and reproduction

For **UC-2**, retain independent Hello/World configuration and rejection without partial writes. For **UC-3**, retain exact greeting/history semantics and all-field data preservation through upgrade. These are behavioral regression obligations; no APEXlang language check proves them. Map the [E.5/E.6 apxTest examples](../sprint-work/E.21/README.md) to any changed source paths and shared dependencies, including embedded code, while retaining native utPLSQL and browser responsibilities and authenticated evidence rules.

For **UC-11**, correlate observed target behavior, installed identities and retained history with the same accepted source/archive, then assess developer refresh without losing uncaptured work. For **UC-6**, identify all compiler metadata, generated assets, versions and target prerequisites needed for another operator to reconstruct the cycle from Git. Existing evidence from the older stack cannot qualify an APEXlang toolchain by implication.

### Recommendation and remaining research

Continue PBI-096 as a bounded investigation of native PROJECT with APEXlang. The likely value is clearer source review and faster private-development feedback, with PROJECT retaining release ownership. Before proposing an experiment, resolve exact PROJECT format configuration, archive/compilation semantics, complete export coverage, identity and deletion handling, and version-specific limits through additional Oracle documentation or expert clarification. Record unsupported or undocumented behavior explicitly. Any subsequent prototype, toolchain upgrade or pipeline adoption requires separate authorized work; this research supplies no implementation and makes no production-readiness claim.

## Laboratory validation planning — 2026-11-25

The [validation programme](validation-programme.md) maps laboratory design questions to
grouped capability-focused Elaboration experiments. [PLAN](../PLAN.md) owns
E.5–E.14 assignments; Foundation compatibility, breaking coexistence and component
windows belong to E.12, E.13 and E.14, with catch-up and bridge risks validated
inside their related capabilities.
This is planning authority, not a claim that new requirements, mechanisms,
commands or test results have been accepted. Reconcile this document during
the relevant managed design and retain the existing evidence boundaries.


Current E.3 setup: [GitHub environment configuration and ephemeral native connections](../progress/E.3/sprint_E.3_github_configuration.md). No machine environment file or .local-apex settings are required; scratch is temporary only.

E.3 correction: [native APEX/SQLcl with GitHub Actions control](../progress/E.3/sprint_E.3_native_correction.md) supersedes the earlier Python wrapper and recurring source adapter.

E.3 execution update — 2026-11-03: the Product Owner approved the bounded
[Git pipeline design](../progress/E.3/sprint_E.3_design.md) and authorized
implementation through technical handover. The
[walkthrough](../progress/E.3/sprint_E.3_increment_demo.md),
[implementation](../progress/E.3/sprint_E.3_implementation.md) and
[tests](../progress/E.3/sprint_E.3_tests.md) record real Working Copy/Main capture,
classified Git PRs, Release Please version/changelog preparation and manually
selected-tag deployment. PBI-053 is tested; [PLAN](../PLAN.md) owns lifecycle
status. E.4 requires refinement before activation. The wider E.1 requirements
below retain their baseline meaning. E.3's ordinary Working Copies, sequential
checkpoint and inherited native APEX approach are approved prototype dispositions,
not proof that atomic reservations, full fencing/drift/identity coverage or
FR-13 automation have been completed. Final acceptance/closure is separate.



## Recommendation for review

The [E.2 gap analysis](../progress/E.2/sprint_E.2_proposedchanges.md) will
reassess the current E.1 technology and the earlier recommendations below
against the supplied Oracle lifecycle paper. Required focused exercises and
the walkthrough must support gap/blocker findings and proposed backlog and
roadmap changes. E.2 does not assume a native replacement is already validated;
complex upgrades are deferred to the [original Foundation scope](../progress/E.5/sprint_E.5_proposedchanges.md)
after the technology/toolchain is stabilized.



Proposed on 2026-10-16 for Sprint I.1; no toolchain selection is accepted yet. Use SQLcl 25.3, split APEX exports, and explicitly authored database migrations executed by its bundled Liquibase. After merge package the accepted revision once, qualify those exact archive bytes in a disposable role and promote them unchanged into retained TEST; pre-merge candidate validation remains a separate gate. Validate locally in E.1 before adding a GitHub Actions self-hosted runner for the initial release. This is an engineering recommendation for a small teaching example, not a measured comparison or a claim that the tools already work together here.

## Evidence and alternatives

The supplied [Oracle paper](../refs/apex-lifecycle-management-v3.pdf), *Understanding the Oracle APEX Application Development Lifecycle*, is June 2025, version 3.2, despite its filename. Page 2 states that its examples use APEX 24.2 and SQLcl 25.1.1. Pages 18–20 explain PROJECT export/stage; pages 26–30 cover packaging and target mapping; pages 40–44 show automation. Figure 26 on page 29 was visually inspected: separate workspaces and schemas can share an instance, with distinct application IDs. This supports a modest local topology, with a shared failure boundary. The paper remains unchanged.

**SQLcl PROJECT** provides export, branch comparison, generated changesets, release packaging, and deployment. It is the strongest integrated alternative and fits the paper directly. It reduces custom orchestration but introduces snapshot/stage conventions and generated schema differences that still need review. It does not remove target mapping, data-migration design, or recovery testing. For this lab, explicit migration intent makes the database-change lesson easier to inspect. Reconsider PROJECT if maintaining the explicit release controller becomes more work than its conventions save. See [SQLcl 25.3 PROJECT](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.3/sqcug/project.html) and [25.3 CI/CD introduction](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.3/sqcug/introduction.html).

**Split export plus explicit migrations**, the proposed choice, separates APEX metadata snapshots from database evolution. A complete split export is reviewable by page/component; SQLcl can suppress export dates and retain original IDs. Use full application releases initially, rather than selective component deployment with deletion/dependency ambiguity. Hello and World are functional boundaries, not separate release units. The cost is a small controller that orders migration, application import, configuration, and checks. See [APEX 24.2 export options](https://docs.oracle.com/en/database/oracle/apex/24.2/aeadm/exporting-one-or-more-applications.html).

**Liquibase integration** supplies changeset tracking and locking without inventing a migration ledger. Use an XML root changelog with explicitly ordered formatted SQL files; keep application import outside that ledger and make its repetition testable. Preserve applied migrations; correct them with new changesets. Standalone Liquibase would add extension/JDBC version management without a demonstrated benefit here. SQLcl's standalone distribution includes the feature; its deployment privileges and tracking tables must be provisioned in each dedicated application schema. See [25.3 requirements](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.3/sqcug/requirements-using-liquibase.html), [bundled feature](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.3/sqcug/liquibase-sqlcl.html), and [open-source changesets](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.3/sqcug/liquibase-open-source-changesets-sqlcl-liquibase.html).

**APEX Supporting Objects or manual scripts** can bundle schema setup with an app. They are credible for tiny installations, but mixing two migration authorities would obscure history and rerun behavior. Exclude supporting objects from the chosen export and let Liquibase own database evolution. Manual GUI export/import remains an emergency inspection aid; it does not demonstrate the required repeatable automated checks and promotion.

**Runner choice.** A local shell pipeline can retire connectivity and delivery risks in E.1. For the release, propose GitHub Actions on a dedicated self-hosted macOS runner on this host, because the services bind to loopback. A hosted runner cannot directly reach this Mac's loopback; exposing database ports or adding a tunnel is unnecessary scope. Jenkins is viable but adds a controller to maintain. GitLab or Oracle VB Studio would add a service without a current project need. Self-hosted runners require maintenance and may retain state; only trusted reviewed jobs may access deployment credentials. Registration, workflow publication, and remote execution are later authorized work. See [GitHub runner model](https://docs.github.com/en/actions/concepts/runners/self-hosted-runners).

## Version and recovery limits

Propose SQLcl **25.3.0.274.1210** with Java **21**, not a moving latest download. Its [release notes](https://www.oracle.com/tools/sqlcl/sqlcl-relnotes-25.3.0.html) document Java 17/21 and fixes affecting APEX/Liquibase and PROJECT exports. Those fixes are reasons to test the selected combination, not evidence of a current defect in this environment. The host currently has Java 25.0.1 and no SQLcl command on PATH. E.1 must install or locate an isolated compatible Java runtime, record its exact patch and SQLcl archive checksum, and verify help and actual error propagation before deployment. Do not upgrade APEX to match newer documentation; APEXlang and 26.1-only features are outside this baseline.

An APEX import may replace an existing application. Target workspace, schema, ID and alias must be checked before import; see [APEX 24.2 installation](https://docs.oracle.com/en/database/oracle/apex/24.2/aeadm/installing-an-application.html). Database DDL can commit implicitly, so a failed release is not automatically atomic. The [26ai SQL reference](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/COMMIT.html) documents that behavior. Prefer additive migrations and forward repair; restore a prior APEX artifact only when compatible with the resulting schema. Do not promise that Liquibase rollback restores greeting data.

## Infrastructure procedure: ownership and applicability

I.1 owns the [infrastructure lifecycle procedure](deploy.md) and assessed all eleven supporting files in `scripts/`. The analysis reference is Podman 6.0.0, Oracle AI Database 26ai Free 23.26.3.0.0, APEX 24.2.0 and ORDS 25.3.0.r2671248, assessed on 2026-10-16. Elaboration must take this procedure and validate/adapt its create, verify and destroy path for the selected DEV/TEST and developer/task topology. Resource names and a running instance are implementation details, not the architectural baseline. A shared instance can reduce resource use but retains shared outage and administrative boundaries.

`apex-images.env` pins database and ORDS digests. `apex-start.sh`, `apex-stop.sh`, `apex-vm-start.sh`, and `apex-helper-setup.sh` are host lifecycle utilities, not CI deployment steps. The krunkit/launchd workaround is specific to this Mac. `apex-db-start.sh`, `apex-db-install.sql`, `apex-configure.sh`, and `apex-ords-install.sh` bootstrap the platform and must not run on each release. `apex-db-verify.sql` and `apex-verify.sh` are useful platform diagnostics but use elevated access; create least-privilege application checks separately. Bootstrap passwords are generated with a limited character set, and existing SQL interpolation relies on that assumption; do not reuse it as a general application secret mechanism. The procedure includes explicit infrastructure teardown and local credential-access steps. They were not executed in this analysis. Elaboration uses the owned lifecycle procedure for scoped experiment provisioning/teardown, while normal application deployment remains a separate path.

Fresh [read-only evidence](../progress/I.1/tests/environment_20261016.log) confirms Podman 6.0.0, running containers, database 23.26.3.0.0, APEX 24.2.0 VALID with zero invalid APEX objects, and static version 24.2. A separate ORDS version command reported 25.3.0.r2671248; its Java launcher emitted a deprecation warning. It was not a serving-configuration validation. All eight shell files pass `bash -n`. SQL success here is local OS-authenticated SYSDBA access, not proof of the future runner's password/network path. Historical browser login and restart checks remain those in the runbook; neither was repeated.

The supporting scripts and `.gitignore` remain untracked at the I.1 analysis checkpoint. Their assessment is not a Git source-adoption commit. Before a reproducible release, review and commit those exact assets through a scoped increment; preserve `.local-apex/` credentials and session files outside Git. No application, workspace, schema, runner registration, restart, credential rotation, or resource deletion was performed in I.1.

## Component version labels — review refinement

APEX 24.2's [application definition](https://docs.oracle.com/en/database/oracle/apex/24.2/htmdb/editing-application-attributes.html) provides an application Version and static substitution strings. Its [APP_VERSION reference](https://docs.oracle.com/en/database/oracle/apex/24.2/htmdb/using-available-built-in-substitution-strings.html) describes displaying the application version. For Hello/World page groups in one app, propose custom substitution labels and a small installed-component registry; the cited features do not establish automatic compatibility validation for those groups. Keep the version compatibility step in the project pipeline. The architecture proposes explicit approved triples as the smallest mechanism.

## Parallel development, page fixes and Git integration

### What the supplied paper covers

The previous draft covered export granularity but did not adequately model concurrent developers. This is a material gap in the proposed baseline, now addressed by UC-7 and FR-8 in the SRS. The supplied paper explicitly covers simultaneous editing and page locking on pages 12–14, modularization on 15–16, team-centric versus feature-centric development on 32–34, conflict resolution on 36–38, integration back into central DEV on 39, and automation on 40–44. These are proposed workflows supported by documentation, not experiments run in this lab.

In APEX terminology a developer edits a **Page** in **Page Designer**, including its regions, items, validations and processes. A page fix can use a **Working Copy** of the application. SQLcl also supports selected-component exports, such as `PAGE:3`; this is a transport granularity, not a guarantee that the page has no shared-component or database dependencies. Our versioned Hello/World modules are logical product components. An APEX **Component Group** groups certain Shared Components for copy/subscription/refresh; it is not a general bundle of pages, migrations and module versions. See [24.2 Component Groups](https://docs.oracle.com/en/database/oracle/apex/24.2/htmdb/using-component-groups.html) and [selected exports](https://docs.oracle.com/en/database/oracle/apex/24.2/aeadm/exporting-one-or-more-applications.html).

### Two distinct collaboration models

**Shared DEV, team-centric.** Developers edit different pages in a shared application, preferably using page locks and Working Copies for bounded fixes. Integration of a Working Copy replaces selected pages/shared components, can overwrite newer Main changes, and requires explicit deletion handling. Application properties and other component types have merge limitations. A Working Copy is an application copy, not a database/schema branch. Database changes in its shared parsing schema still affect colleagues. Use a coordinated integration owner and serialize schema changes and exports. Git snapshots of shared DEV represent coordinated team checkpoints; do not pretend they isolate each contributor's unrelated live changes. See [Oracle 24.2 Working Copies](https://docs.oracle.com/en/database/oracle/apex/24.2/htmdb/about-working-copies.html).

**Private development area, feature-centric.** Each task pairs a Git branch with an application and schema area restored from the same accepted base. Developers can then edit separate pages, export changes, combine their branches and rebuild the result before review. The paper's strongest isolation uses separate branch instances with matching workspace name/ID and APEX patch level; page 34 proposes PDB cloning or a matching independent installation. Separate workspaces/schemas on one instance save resources but require different identities and proven export normalization; they are not silently equivalent. A Git branch alone does not isolate APEX dictionary state, schema DDL or greeting data.

### Git protocol proposed for this lab

Use short-lived task branches from a recorded integration commit; each branch records its corresponding development target. Persist complete split SQL exports with stable original IDs and suppressed export dates, plus explicit migrations. Review changed pages, shared components, install controllers, component versions and compatibility metadata together. A one-page fix may have a small diff while still producing a complete application release. Selected page deployment remains a separate future choice, with dependency/deletion checks; it is not required for a focused fix.

Bring current integration changes into the task branch before review. Resolve same-page/shared-component conflicts deliberately, then import the combined SQL into a controlled validation target and verify both developers' intended results. Reject conflict markers and duplicate page/component identities. Coordinate new page numbers and shared names before export; do not repair arbitrary internal IDs with search-and-replace. Parallel database migrations require unique IDs, explicit order and a reviewed upgrade path. Component-version labels and the compatibility declaration are shared files that may also conflict.

The paper illustrates both YAML and SQL conflicts. For this APEX 24.2 baseline, keep SQL APPLICATION_SOURCE as the installable authority and READABLE_YAML as an optional review aid; do not assume editing a readable representation updates the deployable files. Oracle distinguishes these export types in [APEX_EXPORT 24.2](https://docs.oracle.com/en/database/oracle/apex/24.2/aeapi/GET_APPLICATION_Function.html). A text merge that Git accepts still needs an import and behavior check. The [Git project's merge documentation](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging) explains three-way merges and manual conflict resolution; APEX semantic validity is an additional project gate.

After review, build from the merged commit and deploy that artifact to central DEV/integration and TEST under target-specific guards. Do not overwrite unsaved shared DEV work: freeze integration, preserve approved work, or use an area with no direct editing. Before the next task, refresh its target from the new accepted baseline. Neither merging Git nor merging a Working Copy implicitly performs the other operation. No merge, push, provisioning or import was executed here.

### Independent public evidence and its limits

Rafał Grzegorczyk's [Pretius Working Copies walkthrough](https://pretius.com/blog/oracle-apex-working-copies) (updated 18 July 2024 for APEX 24.1) demonstrates two developers, separate copies, page-number collisions and application-property merge limits. It corroborates the practical collision risk rather than proving 24.2 behavior. Oracle's 24.2 reference controls version-specific claims; E.1 must reproduce the relevant cases.

The maintainer's [OPAL Tools documentation](https://github.com/daust/opal-tools) describes SQLcl-based APEX/database export, ordered installation and logging. This is an independent automation alternative to PROJECT or a small explicit controller. It adds a tool/distribution to pin and validate; no OPAL release was selected, installed or verified here. Its Java/bundled-library requirements must not be substituted for SQLcl 25.3 requirements. Prefer it only if a scoped trial shows less maintenance than the proposed controller; it does not solve merge semantics or developer isolation by itself.

### Decision and validation still needed

The following profile comparison informed the proposal; the subsequent Product Owner decision below reserves native Working Copies for break-glass use. Recommend feature-centric Git integration for the two-developer merge demonstration, with one controlled integration owner; retain shared DEV/Working Copies as the lower-resource UI alternative with explicit schema-sharing limits. A DEV/TEST-only topology does not supply independent task areas. E.1 must first validate an affordable target layout and stable export identities; additional PDBs/VMs or containers are not authorized by this research. If isolation cannot be achieved with agreed resources, return that limitation for a Product Owner decision.

For normal managed work require concurrent Hello/World page additions, shared bookkeeping/dependency attribution, safe scope expansion, a page deletion and parallel schema changes. Two different pages in the same module still conflict under the selected component reservation rule; same-page text conflicts remain a controlled break-glass/out-of-tool reconciliation case. Rebuild the integrated result from Git and prove both retained changes, version compatibility and preserved history. Research informs these gates; passing a synthetic text merge cannot retire them. This new collaboration risk keeps the toolchain recommendation provisional; PROJECT and explicit migrations must be judged against the same integration cases before claiming viability.

The implementor recommends the organizing workflow: developers work on task branches merged through Pull Requests, with CI validating the combined candidate and its Foundation/Hello/World dependencies before merge. CD deploys the accepted revision. Shared/private APEX development is an environment implementation choice underneath that flow, not a replacement for PR review. Revalidate when the PR or integration baseline changes. This is the implementor's technical recommendation for review, not a claim that APEX automatically supplies a Git/PR pipeline.

## Git authority, break-glass recovery and drift detection

Following the collaboration discussion, the Product Owner retained native Working Copies as a break-glass mechanism. Normal integration uses task branches, PR validation and controlled deployment. Earlier descriptions of shared DEV/native merge are researched alternatives, not the selected release path. A native Working Copy remains live in APEX and linked to Main; export creates files, including a selected subset if requested. A copy does not isolate business tables/data. The native merge is not a substitute for our PR/deployment controls.

For drift, [APEX_EXPORT.GET_APPLICATION in 24.2](https://docs.oracle.com/en/database/oracle/apex/24.2/aeapi/GET_APPLICATION_Function.html) provides CHECKSUM-SH256, documented as independent of internal IDs across instances/ workspaces. It also exposes export date/audit and content-scope options. This supports proposing a reproducible live-target fingerprint. It does not establish an atomic change counter, schema drift coverage or a complete deployment lock. Record the recomputed target fingerprint after successful deployment, then recompute before the next one with the same profile. Timestamp/version labels are supporting metadata, not content proof. Coverage/stability after import, target mappings and manual edits remain E.1 experiments; none was run in I.1.

APEX application availability/build-status settings can restrict runtime or editing; [24.2 documentation](https://docs.oracle.com/en/database/oracle/apex/24.2/aeadm/changing-build-status-for-multiple-applications.html) distinguishes these controls. They do not supply our proposed inherited component/page states or a lock honored by unrestricted administrators. Runtime state policy, deployment ownership, expected-revision checks and authorized emergency access must be designed together. The separate architecture chapters specify this project policy and label unvalidated mechanics explicitly.


## Analysis refinement — initial adoption before Git authority

The actor-led model distinguishes initial adoption from ordinary developer capture. UC-12 starts with an authorized source APEX application and establishes an accepted repository baseline only after the required database/dependency definitions, provenance, secret review and reconstruction evidence are available. An APEX metadata export is one input, not proof of the whole system. Thereafter accepted Git revisions are authoritative; App Builder is the developer authoring workspace, and later captures/reconciliation enter through reviewed task branches. UC-8–11 cover onboarding through the next task. Exact source/identity normalization and reconstruction remain Elaboration validation obligations.


## Core multi-developer acceptance refinement

The A/B/C journey is core proof-of-concept scope: A authors Foundation, B and C author Hello/World independently, and a later concurrent request by B and C to modify Hello must have exactly one winner as early as managed task acquisition. The implementor proposes shared atomic component reservation in UC-9, before task branch/developer-area preparation. Earlier investigation of mergeable independent pages within the same module is superseded by this deliberately coarser component-ownership policy for normal tasks. Native conflict resolution remains relevant to break-glass/out-of-tool reconciliation. Git/PRs, reservation ownership, runtime state and deployment locks have separate responsibilities. This is a project design proposal; no claim is made that APEX or Git supplies the reservation control natively or that the scenario has run.

## Review 2 reconciliation

The [final expert review](../progress/I.1/analysis_review_2.md) and [engineering decisions](../progress/I.1/analysis_review-answers_2.md) refine the candidate without changing the research comparison: select a single-host logical multi-developer proof; bootstrap durable control authority before Foundation; distinguish restricted initial assembly from a complete release; attribute shared semantic changes separately from validated generated bookkeeping; qualify exact post-merge archive bytes; permit only narrowly scoped maintenance verification; and authorize recovery from an inspected partial state. These are project contracts to prove, not additional Oracle-native capabilities or runtime evidence. The architecture is authoritative for their candidate mechanisms.
