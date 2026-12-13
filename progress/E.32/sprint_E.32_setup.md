# Sprint E.32 setup and analysis

## Contract

Activated Planned→Progress on 2026-12-13 under the Product Owner’s explicit authorization to edit activation fields. Mode YOLO; Review gpt-6.2-astra high; Test unit,integration; Regression none. Only PBI-137 and PBI-138 are assigned. Windows/Linux implementation and PBI-139 are excluded. This is a code-bearing Elaboration increment; all five manager phases apply, with native acceptance, documentation, live artifact demonstration, editable presentation and independent phase reviews. The PO requires persistence beyond the stock ten-minute suggestion and requires APEX_CICD_E.32 for sprint remote implementation/acceptance work and APEX_CICD for final progress publication. The private sprint repository now exists; every remote command will use an explicit destination. The isolated origin remains APEX_CICD and will be used only for the final authorized progress integration.

The manager/phase adapters, pinned canonical manager, contractor/analyst, generic adoption, sprint definition and board procedure, RUP_patch P1/P5.1/P7/P8/P9/P15, USER_PREFERENCES and tutorial quality guide govern delivery. Native Homebrew/vendor installation, Git/GitHub, SQLcl PROJECT, Podman and Oracle retain their responsibilities. Secrets/settings stay in private home configuration; retained prepared-host credentials are untouched. No unrelated dirty work or earlier sprint artifacts may be edited.

## Analysis

PBI-137 serves a macOS learner beginning in a fresh Bash shell: discover/install native tools, select latest stable or explicit compatible paths/versions, persist nonsecret selections privately and explain unavailable versions without substitution. PBI-138 consumes the same selections for a named lesson and checks tools, relevant GitHub authority and, for database work, the actual Oracle/PDB/APEX/ORDS route. Each independent failure remains visible; dependency-blocked checks cannot pass. Readiness is read-only except its local report snapshots.

Existing E.29 `check-tools.sh`, `checks.sh`, `docs/training/scripts/existing_target.py` and E.31 native stack installer supply compatibility and target checks. E.29 pins SQLcl 25.4.1.0 / 25.4.1.022.0618. The maintained E.30 manual selects 25.4.2.0 / 25.4.2.37.1654 through its native vendor-bundle installer. The selected Git state’s metadata remains the release authority; each lesson/source needs its own qualified build. Latest installed SQLcl can coexist but cannot perform an incompatible PROJECT operation. The existing checks cannot be reused as complete readiness unchanged: E.29 check-tools exits early without DB variables and only checks GitHub sign-in; existing_target defaults to prepared cache/JDK. Reuse its native identity, APEX and ORDS queries, but supply selected tool paths explicitly, make DB checks conditional on lesson and collect independent failures. Add repository-specific native permission reads rather than interpreting sign-in as write access. E.27/E.28 transfer routes need Git/GitHub and Python, with no PROJECT or database dependency in their learner path; E.29/E.30 native routes additionally require SQLcl metadata/build and live Oracle/APEX/ORDS.

Existing E.31 `capacity_preflight` remains mandatory in the separate database install route. E.32 does not add a competing lab lifecycle or replay earlier acceptance suites.

## Verified baseline and decisions

The primary checkout has extensive pre-existing changes and HEAD ec5356ae. A clean existing planning checkout identifies d978eeb2 as the E.32 plan baseline, descendant of origin 9a713098. Work continues in an isolated clone at that baseline; original work remains preserved. Origin inspection is source/state evidence only, not prior-test acceptance. No E.32 implementation or evidence existed at entry.

Decision 1: retain current E.31 stack commands and expose separate setup/readiness commands, minimizing mutation risk. Decision 2: use a versioned lesson requirement catalog and private tool-path configuration, independent of OS adapters; implement macOS only. Decision 3: maintain one timestamped report contract for terminal/HTML and offline regeneration, explicitly distinguishing live results from snapshots.

## Risks and verification limits

Native installer/version availability must be checked against current vendor sources; historical pins do not attest new versions. A prepared host can prove fresh-shell and alternate-tool routes but cannot be described as a clean OS. Real native checks and pre-mutation refusal demonstrations are required in addition to unit doubles. The requirement checklist owns all outstanding outcomes. Setup review rounds1–2 resolved all findings; [phase exit](sprint_E.32_setup_review-2-response.md) permits design. Token statistics are not exposed by the tool interface and are not invented.

[Requirements and evidence](sprint_E.32_requirements_evidence.md) · [Plan](../../PLAN.md#sprint-e32---prepare-macos-foundation-tools-and-verify-lesson-readiness) · [Backlog](../../BACKLOG.md#pbi-137-install-foundation-cli-tools-on-macos-with-version-control) · [Archive](chat/index.md)
