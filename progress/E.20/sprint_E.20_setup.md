# E.20 setup and analysis

## Contract

Activated on 2026-12-01 under the Product Owner’s explicit instruction to resume, activate if necessary and execute end to end in YOLO mode. [PLAN](../../PLAN.md#sprint-e20---verify-multiple-feature-staging-with-ui-and-database-changes) assigns only [PBI-088](../../BACKLOG.md#pbi-088-verify-multiple-feature-staging-with-ui-and-database-changes). Test and regression both require smoke, unit and integration, with full regression scope. User persistence overrides the generic ten-minute directive. No prior E.20 execution evidence exists. Existing uncommitted finalizer/README changes are preserved and excluded from sprint implementation ownership.

The manager and five role procedures apply proportionately to an Elaboration experiment. The local patch governs child items, native responsibilities, audit and handover. GitHub operations use rstyczynski/APEX_CICD_E.20; the main progress repository is APEX_CICD and final push is explicitly authorized. No submodule update is authorized. SQLcl must be 25.4.1.0, qualified build 25.4.1.022.0618, for all new native project states. Temporary private material belongs outside checkout scratch.

## Analysis

E.4 proved three independent UI author streams but its per-feature stage scripts were empty. This experiment must prove nonempty executable table migrations, independent pipeline tests, selected release assembly and observed UI/database behavior. Actors are Developer A/B/C, Release Manager, laboratory user, GitHub Actions and Oracle/SQLcl services. Codex may perform the three developer roles, as E.4 did; this does not establish three human participants or simultaneous editing. Conflict detection/resolution is explicitly excluded by PLAN and PBI-088.

Use prepared APEX fixtures with new isolated experiment schemas, avoiding retained business tables and accounts. Remote GitHub Actions will own independent feature testing. Local SQLcl PROJECT owns export, stage, verification, numbered release, packaging and actual deployment. Reuse earlier qualified tooling and native capabilities. Exact feature design and requirements are in the [design](sprint_E.20_design.md) and [checklist](sprint_E.20_checklist.md). Platform/access feasibility is being verified before implementation. Token usage per phase is unavailable from the tool interface and is not estimated.
