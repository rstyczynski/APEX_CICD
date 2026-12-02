# Sprint E.24 analysis

Status: Complete

This file materializes the analysis originally recorded in [setup](sprint_E.24_setup.md) and its evidence-driven refinements in [design](sprint_E.24_design.md). It is written during the continuation audit, without claiming that a separate analysis file existed at activation. The [plan](../../PLAN.md#sprint-e24---qualify-native-apexlang-processing-and-test-evidence) assigns only PBI-097, PBI-098 and PBI-101. The [requirement checklist](requirements-evidence.md) owns exact acceptance-to-evidence tracing. Analysis readiness does not imply implementation acceptance or sprint closure.

## Actors and journeys

The existing [SRS actors and use cases](../../docs/srs.md#use-cases-and-success-criteria) remain authoritative. Developer A-01 captures and reviews committed application definitions. Reviewer/packager A-02 requires current behavioral evidence and produces a native release. Operator A-03 reconstructs that application using private target mappings. Laboratory user A-04 submits greetings and observes success, duplicate refusal and country authorization. GitHub A-05 provides authenticated candidate execution and status. SQLcl PROJECT, GitHub Actions, Git, APEX and utPLSQL keep their established responsibilities.

The capture-to-runtime journey starts from the accepted synthetic E.5/E.6 application, independently records baseline definitions/assets/runtime behavior, captures through native PROJECT and reconstructs into an explicitly mapped target. Success requires matching supported definitions/assets/intended identities and real behavioral outcomes. Missing theme, duplicate active definitions, incompatible tool version or conflicting target mapping must be visible and refused. A native misleading success is a failed observation until the existing guard rejects it; resetting an owned disposable target is not retained-target recovery.

The evidence journey starts from a committed APEXlang candidate with independently approved policy/controller. Relevant representation changes select required behavioral suites and invalidate prior scoped evidence. Native Oracle outcomes flow through the existing CLI and authenticated complete PR gate. A compiler-valid no-op must fail a real assertion and be rejected, then a correction must pass freshly. README-only changes may retain the existing permitted local reuse semantics. Compilation and native PROJECT verification alone do not prove application behavior.

## PBI-097 analysis

[PBI-097](../../BACKLOG.md#pbi-097-qualify-apexlang-sources-in-the-existing-native-project-pipeline) requires native capture, stage, verify, release, packaging and deployment with attributable source/artifact contents, supported prerequisites/configuration, classic comparison and refusal of incompatible or ambiguous inputs. Exact client/project release and qualified build are mandatory under NFR-5. A newer executable alone is insufficient. Compatibility research therefore precedes processing; old accepted production metadata remains unchanged. One isolated application/toolchain supplies shared observations without repeating the full historical classic campaign.

The existing PROJECT native lifecycle and Actions workflow structure remain compatible. The bounded output guard handles observed zero-exit failure diagnostics, while actual SQLcl/APEX execute lifecycle and compilation. Risks include target-time compiler compatibility, misleading native import success, branch-name behavior and absent historical measurements. The actual tests retain these failures and narrowly qualify the repaired supported path.

## PBI-098 analysis

[PBI-098](../../BACKLOG.md#pbi-098-verify-apexlang-application-capture-and-reconstruction-fidelity) requires supported definition/behavior equivalence, preserved assets/intended identities, additions/edits/deletions/renames/shared definitions, clean repeat export and detected missing dependencies/conflicting mappings. Translations, plug-ins and subscriptions are conditional on the selected application inventory. Actual inventory finds no translations and seven THEME$ base/subscription components, not seven independently authored custom plug-ins. Generated internal numeric-ID changes are exposed alongside intended mapping identities rather than silently treated as equivalence or as an invented requirement for universal ID stability.

The independent target is disposable and isolated from retained application evidence. Native capture comparisons and actual BLOB bytes establish fidelity. Real HTTP/native Chrome observations plus independent Oracle assertions cover the user journey. The known failed-import ledger behavior makes retained-target recovery a stated unqualified capability; it does not substitute for, or weaken, the assigned conflict-detection criterion.

## PBI-101 analysis

[PBI-101](../../BACKLOG.md#pbi-101-validate-apexlang-aware-test-selection-and-evidence-freshness) requires representation-aware selection/freshness, permitted unrelated reuse, and real failing/corrected Oracle outcomes through the existing CLI and PR verifier. Initial source inspection focused too narrowly on the fixture-production path and incorrectly inferred a broad prerequisite approval dependency. Further inspection verifies the existing APXTEST_PREPARED_JSON/runPrepared ABI and existing scoped verify reuse. Qualifying that ABI for the pinned E.24 context is assigned compatibility work. The broad prerequisite request is withdrawn for this narrow path, while PLAN's rule remains binding if genuinely broader missing behavior becomes necessary.

The unchanged core selector conservatively maps src/ to both suites. There is one shared CLI/core/auth/action authority. Independent committed-source Oracle definitions and complete native target re-export bind actual deployment before native utPLSQL. The added test uses native APEX_EXEC on actual deployed process source. Private GitHub attestations are unavailable on the current user-owned plan; an authorized additional public companion uses only audited nonsecret synthetic/already-public inputs and the same native OIDC/Sigstore provider. The primary repository remains private. No general installer, recorder, reuse-before-run mode or custom signer is introduced.

## YOLO Mode Decisions

Reuse the accepted synthetic laboratory application and historical classic evidence, with explicit version/host/workload gaps. Isolate APEX 26.2 qualification from retained APEX 24.2 production and preserve the original E24PDB UI target while destructive fixtures run in E24CLIPDB or disposable hosted FREEPDB1. Resolve the real existing ABI before expanding scope or asking for permission. Use the supported public native-attestation configuration under explicit companion-repository authorization. Material decisions and contrary failures remain in design, implementation and tests.

## Readiness and validation

Requirements and native responsibilities are sufficiently clear for the accepted narrow design. No external approval dependency is currently established. Implementation and final acceptance remain subject to actual corrected-source qualification, complete ordered gates and handover audit. The [P15 design](sprint_E.24_design.md#accepted-narrow-prepared-source-qualification-and-complete-validation-scope) owns exact executable levels, coverage union, cost, isolation and repeat triggers. Phase-level token accounting is unavailable from the accessible interface and is not fabricated.
