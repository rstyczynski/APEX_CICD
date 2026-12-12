# Sprint E.31 setup

## Contract

Execution authorized by the Product Owner's 2026-12-12 request. E.31 alone assigns PBI-136; there was no active sprint and no existing E.31 evidence directory. Activated Planned → Progress using the explicit override; mode remains YOLO. Review: gpt-6.2-astra high. Test: unit, integration. Regression: none, explicitly directed by the Product Owner in PLAN. No arbitrary time boundary replaces acceptance.

The manager applies AGENTS.md, RUP_patch.md, USER_PREFERENCES.md, the Codex manager/phase adapters and pinned canonical procedures. Native Podman owns container/volume/network/secret lifecycle; existing installer scripts own Oracle/APEX/ORDS installation. GitHub Actions/SQLcl PROJECT responsibilities are not replaced. This sprint does not export, stage, package or deploy SQLcl projects; NFR-5 applies if that scope becomes necessary. Credentials stay out of evidence and Git. New persistent configuration belongs outside checkout scratch. The prepared-host E.1/E.2 credential exception is retained untouched.

Scope is the local installer and lab lifecycle, not PBI-137 tool installation, PBI-138 lesson readiness or PBI-139 external Oracle configuration. Existing earlier-sprint working changes are retained without attributing them to E.31. Baseline HEAD is ec5356ae; origin/main is ahead of that historical baseline. Publication must preserve remote history and unrelated work.

## Analysis

[PBI-136](../../BACKLOG.md#pbi-136-install-selected-oracle-database-and-apex-versions-on-podman) requires selective/all-stack cleanup including persisted data, default destructive initialization, explicit two-stack preservation, supported requested database/APEX versions with compatible ORDS, and a home-directory 0600 password cache with manual updates. Its Test paragraph requires real deletion/preservation, unrelated workload retention, separate connections, retained data, ORDS/APEX access and privately verified passwords. The [checklist](sprint_E.31_requirements_evidence.md) distinguishes those requirements from design choices.

Existing scripts hard-code apex-cicd, apex-db, apex-ords, apex-data, apex-net and credentials.env. DB/APEX installation already exists through apex-db-start.sh, apex-db-install.sql, apex-configure.sh and apex-ords-install.sh; extend these rather than create a competing installer. Their low-level default resource names remain compatible; the initializer default intentionally changes as required by PBI-136. The user-facing docs/training/scripts/setup-apex-lab.sh currently takes exactly one of --install/--rebuild/--check/--tools, generates platform.env outside the checkout, and refuses occupied stacks. It calls scripts/cicd-walkthrough-apex-init.sh, which takes no arguments, also refuses existing resources, and can create credentials in scratch when no explicit file is supplied. Both entry points must be covered by the design so the published initializer actually obtains the new default cleanup and explicit preservation behavior. scripts/apex-destroy.sh currently removes only apex-db/apex-ords and hard-coded volumes/network/secret; it additionally moves host walkthrough and release receipts into historical scratch. Selective/new-stack cleanup must not move unrelated host evidence or invoke that global side effect. The design must distinguish private cache records, disposable stack data, and retained historical evidence. The installed default Podman connection is down; explicit apex-cicd is reachable. Its existing workloads include apex-db/apex-ords and earlier experiment containers; these are protected retained targets, not disposable test resources. Tests must use an isolated owned namespace/engine and verify untargeted resources.

## Decisions and readiness

Use supported version selections with immutable image/archive inputs; discover compatibility before installation. Use synthetic disposable stack names and records. Neither version labels nor HTTP availability alone establish installed versions or working passwords. Supported-version discovery and isolation design precede construction. No acceptance criterion is yet verified. No established external blocker. Ready for design after independent phase review; exact token statistics are unavailable in this interface.

## History

The initial snapshot uses accessible persisted session records after native app-server thread/read exited before returning history. Coverage/truncation is recorded in [chat/index.md](chat/index.md); it is not claimed complete. No retry through --continue has been observed in this turn.

Independent phase review: [round 1](sprint_E.31_setup_review-1.md), [response](sprint_E.31_setup_review-1-response.md), [round 2](sprint_E.31_setup_review-2.md). R1-M1 resolved by independent source recheck; Phase 1 ready to exit.
