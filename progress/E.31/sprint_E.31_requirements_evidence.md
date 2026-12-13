# E.31 requirement-to-evidence checklist

This is the historical acceptance checklist for source 03960549. Post-closure BUG-193–BUG-198 and the requested connection/password summary have source/manual corrections, with tests and installer execution explicitly prohibited by the Product Owner. The passes below do not qualify that changed source; current defect status and pending verification are in [the correction record](../bugs/e31-installer-corrections-20261213.md) and the root bug register. The closed sprint lifecycle is not silently reopened.

Acceptance authority: [PBI-136 definition and Test paragraph](../../BACKLOG.md#pbi-136-install-selected-oracle-database-and-apex-versions-on-podman), [E.31 plan](../../PLAN.md#sprint-e31---install-and-replace-foundation-oracleapex-stacks-on-podman), the Product Owner execution instructions, and [local method policy](../../RUP_patch.md). Pending means no verified claim.

## Mandatory PBI acceptance

- [x] R1 — Standalone selective cleanup removed all seven beta native resources and persisted data in the [complete 03960549 run](test_run_A3_integration_20261212_230956.log).
- [x] R2 — Standalone --all removed populated gamma/delta, including all 14 native resources, in that completed run.
- [x] R3 — Native absence, retained alpha sentinels, unrelated persistent marker and unchanged original workspace fingerprint passed throughout that completed run. The fingerprint covers its recorded user/workspace fields, not every database row.
- [x] R4 — Direct gamma initialization without preservation removed populated alpha/beta; native absence and a fresh replacement without their sentinel table passed.
- [x] R5 — Alpha/beta and gamma/delta preservation passed real separate-connection, SQL-sentinel, release and service checks in that completed run.
- [x] R6 — Actual Database 23.26.3.0.0, APEX 24.2.0 VALID/ORDS 25.3.0.r2671248 and APEX 26.1.0 VALID/ORDS 26.1.1.r1321130 passed native readback.
- [x] R7 — Both stacks served the actual APEX Administration Services page and release-specific static content; native APEX account APIs passed. Both actual ADMIN browser sign-ins also pass; see [browser observations](tests/browser-interactions.html).
- [x] R8 — Current 03960549 A3 verifies mode 0600, every installer-supplied cached account including ORDS_PUBLIC_USER, SYSTEM and listener-only rotation/cache recovery, unchanged runtime authentication, wrong-runtime-cache ORA-01017 refusal and correction. [Current proof](test_run_A3_integration_20261212_230956.log). Independent quality round 2 verifies the correction.

## Mandatory delivery/process evidence

- [x] P1 — Configured independent review after every executed phase, findings resolved/rechecked before advance (RUP_patch P5.1).
- [x] P2 — Unit and integration gates with timestamped logs, no regression runs (PLAN; P15 validation design).
- [x] P3 — Demonstration, manual, presentation, screenshot evidence/index/gallery, inspected rendering/navigation and truthful coverage (PO instructions; P8/P9; tutorial quality guide where applicable).
- [x] P4 — Timestamped readable Markdown/HTML conversation and separate tools, coverage limits, local index/navigation verified and archive refreshed (PO instructions).
- [x] P5 — Documentation audit, scoped local commits, recorded closure only after all applicable gates, final origin publication preserving remote history (PO instructions; P8; sprint close procedure).

## Applicable product constraints

NFR-1 requires loopback services and secret privacy. NFR-2 requires pinned inputs and reproducible steps. NFR-3 requires truthful observable outcomes and retained redacted diagnostics. NFR-4 prohibits authoritative checkout scratch settings; this scoped test does not claim independent-operator acceptance of the full product. NFR-5 requires exact SQLcl compatibility for native PROJECT operations; no such operation is currently in installer scope. Sources: [SRS quality requirements](../../docs/srs.md#quality-requirements-and-initial-release).

## Implementation choices, not added acceptance

A labelled namespace, catalog format, generated stack names, selected test ports, locking and private cache format are implementation decisions. Tests may use fast doubles to check refusal/selection logic, but doubles cannot satisfy R1–R8's real-behavior checks. No extra production availability or performance service level is introduced.

All R1–R8 native checks were repeated successfully on immutable 03960549; [qualification identity](tests/qualification-03960549.json). The older e4037de7 pass is preserved separately. Independent quality round 2 passed. Actual browser sign-ins and local gallery/archive navigation passed separately. Documentation round2 independently verifies corrections; live1.3.0 source equality, build and actual footer/changelog/index navigation pass. Final independent documentation round3 passes and [closure](sprint_E.31_closure.md) records the lifecycle decision. Final evidence commits preserve this result.

## Post-closure request-to-evidence additions

The Product Owner requested labeled HTTP/database endpoints and the password location for each selected instance. This clarifies PBI-136/FR-26 operating access and private defaults (R5/R7/R8); it does not add acceptance criteria. Source: scripts/apex-lab.py connection_summary and PASSWORDS_SAVED. The summary uses the selected record’s ports, resolved selected cache path and connection/lab/stack key. Native verification precedes INSTANCE_SUMMARY; saving credentials precedes native installation and is not readiness. Retrieval commands include explicit selectors and account keys, with no secret values printed. Source inspection only; runtime behavior remains unverified under the explicit no-tests instruction.

The manual/deck/Desktop additions satisfy the requested operating explanations and reuse permission. [User observation](tests/podman-desktop-user-observation.html) and [crop provenance](screenshots/podman-desktop-provenance.json) establish only visible container status/ports, volume and network presence. Package/layout/import receipts and individual render inspection cover document presentation; they do not prove installer behavior or close BUG-193–198. No managed lifecycle fields were changed.

## Current --replace contract

The Product Owner’s later 13 December 2026 request supersedes implicit all-stack initialization and --preserve-existing/--overwrite. Normal installation reports an existing/partial selected stack with native properties and cached connection/password hints, explains --replace and leaves stack resources unchanged. An absent selected stack is created; explicit --replace recreates only that stack, retaining others. Historical qualification and closure stay unchanged. Current source, unrun fixture definitions, manual1.0.0/deck and shared prerequisites2.0.0 follow the [recorded PO decision](replace-contract-20261213.md). The update is delivered complete; runtime checks remain explicitly unrun at the PO’s request, with each untested path enumerated in that decision. Document artifact checks are separate.

## HTML guide and deletion alias update

The [manual1.1.0](sprint_E.31_user_manual.md) now explains default printable local HTML instance pages, --no-html, offline summary regeneration, and --delete/--destroy aliases for selected guarded cleanup without reinstalling. Existing terminal output is retained. [Source scope, actual document-generation observation and explicitly untested runtime paths](html-delete-update-20261213.md). No installer or native deletion/tests ran; no qualification or lifecycle transition is inferred.
