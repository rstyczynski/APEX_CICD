# E.23 source review ledger

Inspected 2026-12-02 through the web read/search interface, with native Chrome inspection of S1/S2. The report’s [use-case assessment](../../docs/apexlang-investigation.md#use-case-assessment) supplies project inference, while this ledger describes published support. Short paraphrases below retain the relevant facts without copying entire pages. Live pages can change. Web returned line ranges and URLs are preserved in [chat tool activity](chat/index.md). [Screenshots](screenshots/index.md) preserve two key source observations. No remote GitHub operation was required for this desk research.

## S1 — SQLcl 26.2 release notes

[Oracle release notes](https://www.oracle.com/tools/sqlcl/sqlcl-relnotes-26.2.html), July 2026, New Features/Bugs Fixed/Supported Java Versions. Read 2026-12-02. Explicit PROJECT APEXlang support and fixed import-offset behavior support the integration finding and identity-risk assessment. Java compatibility is release-specific. The web extractor includes an obsolete 26.1.2 label before the 26.2 heading, while the actual page/feature section identifies 26.2. The report cites the heading and feature text, not the stray label. [Capture 01](screenshots/01-oracle-project-support.png).

## S2 — SQLcl changelog

[Oracle changelog](https://www.oracle.com/tools/sqlcl/sqlcl-changelog.html), inspected entries 26.1.2, 26.2, 26.2.2, 26.3.1 and 26.3.2. It distinguishes initial standalone support from later PROJECT support, records the static-file corruption fix and later export-layout corrections, and lists December security fixes. These are vendor bug/fix statements, not reproduced defects on this project. A specific fixed build remains unselected. [Capture 02](screenshots/02-static-file-fix.png).

## S3 — PROJECT reference

[SQLcl 26.3 PROJECT reference](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/26.3/sqcug/project.html), subcommand overview and individual config/stage/verify/release/gen-artifact/deploy sections. Native commands own lifecycle operations. Generic artifact/deploy descriptions do not establish APEXlang compiler timing or exact format-selection property. A targeted search for SQLcl PROJECT APEXlang configuration and an Oracle-blog search did not resolve Q1/Q2. No absence-of-support conclusion follows.

## S4 — APEXlang reference

[SQLcl 26.1 APEXlang command reference](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/26.1/sqcug/apexlang.html), export/validate/import sections. Read full options and precedence. Export has overwrite/removal and default-deployment merge semantics. Validation can run disconnected, with MMD/deployment/connection context affecting interpretation. Import compiles then executes PL/SQL and may infer values or prompt. Prose uses `-applicationid` where the option table gives `-id`; qualification must reconcile exact-build help. This reference is versioned 26.1 and does not establish 26.2 selected-file semantics.

## S5 — APEX 26.2 SQLcl guide

[Using SQLcl with APEXlang](https://docs.oracle.com/en/database/oracle/apex/26.2/apxdc/using-sqlcl-apexlang.html), export/import, metadata-driven validation, disconnected validation and selected-files sections. `.apex/apexlang.json` records MMD. Imports validate first and use a parsing-schema connection. The `-files` behavior and relative-path handling are explicit, with whole-app import when omitted. This supports developer-source techniques, not PROJECT-specific packaging or product behavior.

## S6 — Application exports

[APEX 26.2 export/import guide](https://docs.oracle.com/en/database/oracle/apex/26.2/apxdc/exporting-and-importing-applications.html), SQL/APEXlang formats and combined export discussion. Capture options include original IDs/supporting objects. The guide supports comparison of representations and dependency inventory. It does not establish complete project reconstruction or all-field data preservation.

## S7 — Initial prerequisites

[Oracle APEX AI Application Generator](https://www.oracle.com/apex/ai-application-generator/), Getting started steps 1/2. APEX 26.1 and SQLcl/SQL Developer client 26.1.2 or greater are the initial prerequisites. AI-agent generation steps are outside the sprint’s CI/CD evaluation and are not adopted as required pipeline dependencies. The page is mutable marketing/getting-started guidance, so use versioned documentation and native help during exact-build qualification.

## S8 — Expert guidance on upgrades

[Upgrading APEXlang for a New APEX Release](https://blogs.oracle.com/apex/upgrading-apexlang-for-a-new-apex-release), Steve Muench, November 4, 2026. Inspected upgrade workflow, MMD, split shared components, omitted defaults and generated-artifact discussion. Supports isolated format-upgrade commits and orphan cleanup. Its general latest-tool recommendation remains subject to project NFR-5. This is a named Oracle expert’s technique, not evidence that project behavior survives conversion.

## S9 — Expert guidance on selected files

[Introducing File-Level Import with APEXlang in Oracle APEX 26.2](https://blogs.oracle.com/apex/introducing-file-level-import-with-apexlang-in-oracle-apex), Chaitanya Koratamaddi and Ashwin Rao, October 6, 2026. Inspected existing-app/source/target prerequisites, selected-file import and VS Code 26.3 compare/pull. Supports a possible shorter private-authoring loop. Shared-main-app examples do not override the SRS reservation/isolation policy. No runtime saving is measured here.

## S10 — Expert guidance on platform changes

[Oracle APEX 26.2: Additional Platform Enhancements](https://blogs.oracle.com/apex/oracle-apex-26-2-additional-platform-enhancements), Kornana Shanmukh and Aravind Madhavan, November 11, 2026. Translation-repository/generated SQL and subscription-mapping sections identify APEX 26.2 and SQLcl 26.3 prerequisites and replacement-import identity behavior for translated components. This bounded capability does not prove complete application/data identity preservation.

## Local requirement and baseline sources

[PBI-096](../../BACKLOG.md#pbi-096-investigate-apexlang-cicd-against-current-sqlcl-project-use-cases) and [PLAN E.23](../../PLAN.md#sprint-e23---investigate-apexlang-cicd-against-sqlcl-project-use-cases) define research acceptance. [SRS actors/use cases](../../docs/srs.md#use-cases-and-success-criteria) define all twelve goals, full-application boundary and retained-state requirements. [Architecture](../../docs/architecture.md#native-technology-responsibilities) defines native responsibilities and version policy. [E.20 design](../E.20/sprint_E.20_design.md) records the historical three-app experiment and qualified SQLcl baseline. These sources are read as records, with no claim of fresh application execution. The initial uncommitted desk research is preserved in the shared assessment and refined by the current report.
