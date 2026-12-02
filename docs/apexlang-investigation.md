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

PBI-096 delivers the investigation. It makes no production-readiness, Lifecycle Architecture acceptance or toolchain-adoption decision. PBI-093, PBI-094 and PBI-095 remain separate Proposed work. The next Product Owner decision is whether and when to authorize the qualification described above, with no implied sprint assignment.
