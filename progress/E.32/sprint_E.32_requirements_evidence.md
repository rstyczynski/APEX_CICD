# Sprint E.32 requirement-to-evidence checklist

Authoritative scope: [PLAN](../../PLAN.md#sprint-e32---prepare-macos-foundation-tools-and-verify-lesson-readiness), [PBI-137](../../BACKLOG.md#pbi-137-install-foundation-cli-tools-on-macos-with-version-control), [PBI-138](../../BACKLOG.md#pbi-138-verify-foundation-lab-readiness-before-running-a-lesson), [SRS](../../docs/srs.md), and the actual PO request in the [chat archive](chat/index.md). Implementation choices belong in the design; they are not added acceptance criteria. No prior completion claim is evidence of this candidate.

## R1 — mandatory

Source: PBI-137 Test; PLAN E.32 tool installation.

Fresh Bash, latest stable native setup, explicit versions and compatible existing tools; actual paths/release/build; useful unavailable/incompatible refusal.

Status: unrun. Evidence pending; unit contracts alone will not attest native behavior.

## R2 — mandatory

Source: PLAN E.32 platform/configuration paragraphs; NFR-4.

macOS only; unsupported platforms refuse before installation; private home config and tool overrides; no scratch settings authority.

Status: unrun. Evidence pending; unit contracts alone will not attest native behavior.

## R3 — mandatory

Source: PBI-137; PLAN E.32 SQLcl paragraph; NFR-5.

E.29 baseline25.4.1.0/build25.4.1.022.0618 and maintained E.30 baseline25.4.2.0/build25.4.2.37.1654 remain distinct. Project Git-state release and qualified build checked before PROJECT work; newest installation never overrides metadata.

Status: unrun. Evidence pending; unit contracts alone will not attest native behavior.

## R4 — mandatory

Source: PBI-138 Test; PLAN E.32 readiness paragraphs.

Valid configuration passes actual lesson checks; wrong build, insufficient repository permissions and wrong database target refuse before mutation.

Status: unrun. Evidence pending; unit contracts alone will not attest native behavior.

## R5 — mandatory

Source: PBI-138; PLAN E.32 aggregate diagnostics.

Independent failures together with stage/resource, cause/uncertainty, corrective action; dependency-blocked checks explicit; no readiness mutations.

Status: unrun. Evidence pending; unit contracts alone will not attest native behavior.

## R6 — mandatory

Source: PLAN E.32 existing-stack/capacity paragraphs; FR-26.

Preserve E.31 selected-stack/replace/delete and private credentials/HTML contract; explain selected Podman VM and separate create/start; capacity admission remains in delegated install.

Status: unrun. Evidence pending; unit contracts alone will not attest native behavior.

## R7 — mandatory

Source: PBI-138 Test; PLAN E.32 output paragraph.

Clear terminal and default standalone printable HTML for completed runs; selected platform/tools/requests/resolutions/paths/config/results/next steps, applicable endpoints/password retrieval without values; disable and regeneration tested.

Status: unrun. Evidence pending; unit contracts alone will not attest native behavior.

## R8 — mandatory

Source: PLAN E.32 learner journey; tutorial quality guide; FR-14/15 as applicable.

Self-contained concise learner instructions consistent with actual CLI and VS Code Bash route; real standard/compatible-tool and refusal/recovery demos; any published tutorial qualified live.

Status: unrun. Evidence pending; unit contracts alone will not attest native behavior.

## R9 — mandatory

Source: PO execution instructions; RUP P8/P9/P15/P5.1.

Sprint remote work uses APEX_CICD_E.32; final progress publication uses APEX_CICD. Focused A2/A3; no regression; every executed phase independently reviewed; audits, commits, handover/deck, closure then final origin push.

Status: unrun. Evidence pending; unit contracts alone will not attest native behavior.

## R10 — mandatory

Source: PO screenshot/gallery instructions.

Capture major actual UI states as they occur, readable window/viewport captures and indexed offline gallery with working navigation/evidence links; use captures in demo/deck.

Status: unrun. Evidence pending; unit contracts alone will not attest native behavior.

## R11 — mandatory

Source: PO chat archive instructions.

Timestamp/thread snapshots using native read/export, readable actual conversation + separate tools, coverage/redactions/local navigation; refresh before final response.

Status: partially evidenced. [Native history snapshot](chat/20261213T134739832989Z_01a26fa6-db74-7371-b8d3-9152f88bae8f.html) cross-checks actual accessible messages against native thread/read; initial sandbox fallback is retained. Final refresh, rendered navigation and redaction verification remain pending.
