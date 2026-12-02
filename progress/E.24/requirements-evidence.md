# E.24 requirement-to-evidence checklist

Requirements come from [PBI-097](../../BACKLOG.md#pbi-097-qualify-apexlang-sources-in-the-existing-native-project-pipeline), [PBI-098](../../BACKLOG.md#pbi-098-verify-apexlang-application-capture-and-reconstruction-fidelity), [PBI-101](../../BACKLOG.md#pbi-101-validate-apexlang-aware-test-selection-and-evidence-freshness), the [sprint plan](../../PLAN.md#sprint-e24---qualify-native-apexlang-processing-and-test-evidence), [NFR-5](../../docs/srs.md#quality-requirements-and-initial-release), and local [P8/P9/P15](../../RUPStrikesBack.patch/RUP_patch.md). The user instruction additionally owns screenshot/gallery, history/archive and final publication requirements. Design mechanisms are choices, not extra acceptance requirements.

## Mandatory acceptance

R97-1 — Native capture, stage, verify, release, package and deployment with attributable source/artifact contents. Pending native compatible toolchain and application.

R97-2 — Supported configuration/compiler prerequisites/source authority explained; classic evidence cited, incompatible/ambiguous inputs rejected. Initial version inventory retained in tests/prepared-database-inventory.log and tests/native-help-26.3.log; not qualified.

R98-1 — Equivalent supported application definitions/behavior after round trip; asset bytes and intended identities preserved. Pending real baseline, binary asset and target observations.

R98-2 — Add/edit/delete/rename/shared definitions, applicable translations/plugins/subscriptions, correct deletion/repeat export, detected dependency/mapping conflicts and stated historical gaps. Pending application applicability inventory and executions.

R101-1 — Relevant APEXlang additions/edits/deletions/shared-dependency changes select expected behavioral suites and invalidate evidence; unrelated changes retain permitted reuse. Pending native representation and prerequisite disposition.

R101-2 — Real failing and corrected Oracle outcomes propagate through CLI and existing authenticated PR verifier; compilation remains distinct from behavioral acceptance. Pending exported-source execution prerequisite and current-candidate qualification.

G1 — Required new unit/integration and scoped smoke/unit/integration regression with timestamped logs, source identity, isolation, cleanup and current-candidate evidence. Pending P15 design/preflight.

H1 — Actual major application interactions captured, legible at gallery/deck size, indexed against criteria/results/records, without sensitive content. Pending interactions; never substitute mock UI.

H2 — Offline relative-link gallery, thumbnails/full-resolution and previous/next navigation, rendered and link-checked. Pending captures.

H3 — Timestamped full accessible native history with paired readable conversation and separate tools, indexes and explicit coverage. Initial fallback and successful API snapshots retained in [chat](chat/index.md). Refresh before final response; final response requires a later continuation snapshot.

H4 — Demonstration, manual, matching Markdown/PPTX presentation, render/inspection, P8 audit, local commits, origin push and truthful closure. Pending. No acceptance or closure inferred from a subset of tests.

## Implementation choices and dependencies

Use an isolated qualification environment and one real application fixture with an accepted synthetic business-data baseline; select exact tool pins only after download/integrity inspection. Reuse E.21/E.22 verifier assets rather than introduce another authority. PBI-093–095 broader missing behavior needs the PLAN-required Product Owner disposition; the question is recorded in the chat. Installation inconvenience alone is not a blocker. Every unresolved criterion will receive attempted commands, observed failure, alternatives and required external change before stopping.
