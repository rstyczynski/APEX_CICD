# E.31 requirement-to-evidence checklist

Acceptance authority: [PBI-136 definition and Test paragraph](../../BACKLOG.md#pbi-136-install-selected-oracle-database-and-apex-versions-on-podman), [E.31 plan](../../PLAN.md#sprint-e31---install-and-replace-foundation-oracleapex-stacks-on-podman), the Product Owner execution instructions, and [local method policy](../../RUP_patch.md). Pending means no verified claim.

## Mandatory PBI acceptance

- [x] R1 — Standalone selective cleanup removed all seven beta native resources and persisted data in the [complete e4037de7 run](test_run_A3_integration_20261212_133025.log).
- [x] R2 — Standalone --all removed populated gamma/delta, including all 14 native resources, in that completed run.
- [x] R3 — Native absence, retained alpha sentinels, unrelated persistent marker and unchanged original workspace fingerprint passed throughout that completed run. The fingerprint covers its recorded user/workspace fields, not every database row.
- [x] R4 — Direct gamma initialization without preservation removed populated alpha/beta; native absence and a fresh replacement without their sentinel table passed.
- [x] R5 — Alpha/beta and gamma/delta preservation passed real separate-connection, SQL-sentinel, release and service checks in that completed run.
- [x] R6 — Actual Database 23.26.3.0.0, APEX 24.2.0 VALID/ORDS 25.3.0.r2671248 and APEX 26.1.0 VALID/ORDS 26.1.1.r1321130 passed native readback.
- [x] R7 — Both stacks served the actual APEX Administration Services page and release-specific static content; native APEX account APIs passed. Rendered browser login/interaction is unverified and tracked separately under P3.
- [ ] R8 — Home cache/mode 0600, SYSTEM stale-password recovery and existing account checks passed. [Quality R1-H1](sprint_E.31_quality_review-1.md) identified missing independent ORDS_PUBLIC_USER retention/authentication. Corrected source and additional listener/runtime negatives require fresh qualification.

## Mandatory delivery/process evidence

- [ ] P1 — Configured independent review after every executed phase, findings resolved/rechecked before advance (RUP_patch P5.1).
- [ ] P2 — Unit and integration gates with timestamped logs, no regression runs (PLAN; P15 validation design).
- [ ] P3 — Demonstration, manual, presentation, screenshot evidence/index/gallery, inspected rendering/navigation and truthful coverage (PO instructions; P8/P9; tutorial quality guide where applicable).
- [ ] P4 — Timestamped readable Markdown/HTML conversation and separate tools, coverage limits, local index/navigation verified and archive refreshed (PO instructions).
- [ ] P5 — Documentation audit, scoped local commits, recorded closure only after all applicable gates, final origin publication preserving remote history (PO instructions; P8; sprint close procedure).

## Applicable product constraints

NFR-1 requires loopback services and secret privacy. NFR-2 requires pinned inputs and reproducible steps. NFR-3 requires truthful observable outcomes and retained redacted diagnostics. NFR-4 prohibits authoritative checkout scratch settings; this scoped test does not claim independent-operator acceptance of the full product. NFR-5 requires exact SQLcl compatibility for native PROJECT operations; no such operation is currently in installer scope. Sources: [SRS quality requirements](../../docs/srs.md#quality-requirements-and-initial-release).

## Implementation choices, not added acceptance

A labelled namespace, catalog format, generated stack names, selected test ports, locking and private cache format are implementation decisions. Tests may use fast doubles to check refusal/selection logic, but doubles cannot satisfy R1–R8's real-behavior checks. No extra production availability or performance service level is introduced.

The R1–R7 checks above identify actual evidence for e4037de7. They are not a claim that the corrected candidate is already qualified. A complete repeated A2/A3 will qualify the runtime-account correction; the [candidate index](tests/qualification-candidate.json) records its source/result. Browser evidence, publication and closure remain open regardless of native gate results.
