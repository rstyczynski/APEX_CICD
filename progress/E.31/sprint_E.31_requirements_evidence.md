# E.31 requirement-to-evidence checklist

Acceptance authority: [PBI-136 definition and Test paragraph](../../BACKLOG.md#pbi-136-install-selected-oracle-database-and-apex-versions-on-podman), [E.31 plan](../../PLAN.md#sprint-e31---install-and-replace-foundation-oracleapex-stacks-on-podman), the Product Owner execution instructions, and [local method policy](../../RUP_patch.md). Pending means no verified claim.

## Mandatory PBI acceptance

- [ ] R1 — Standalone selective cleanup removes selected Oracle/APEX stack containers and persisted data. Pending real Podman evidence.
- [ ] R2 — All-stack cleanup removes all stacks in the selected lab, including persisted data. Pending.
- [ ] R3 — Targeted data is removed; untargeted stacks and unrelated Podman workloads remain. Pending SQL/readback and native inventory.
- [ ] R4 — Initialization defaults to all-stack cleanup. Pending default-path replay.
- [ ] R5 — Explicit preservation leaves two stacks usable, with separate connections and intact retained data. Pending real SQL checks before/after.
- [ ] R6 — Existing installer installs and reports requested supported Oracle Database/APEX versions and compatible ORDS. Pending actual installed-version queries and ORDS build.
- [ ] R7 — Both stacks expose working APEX through ORDS. Pending final native ORDS login-page/static-file readback and private APEX account verification. Rendered browser interaction is tracked separately under P3; native reachability alone does not establish that UI behavior.
- [ ] R8 — Installer defaults are saved in a home-directory cache with mode 0600; working passwords verified privately. Manual password changes can be reflected in the cache. Pending permission, negative and private authentication tests.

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
