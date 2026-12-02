# Sprint E.23 — Research delivery record

## PBI-096

The [investigation](../../docs/apexlang-investigation.md) and [source ledger](sources.md) review ten Oracle documentation/release/expert sources on 2026-12-02. They map all twelve SRS use cases and native init/config, export, stage, verify, release, gen-artifact and deploy, with explicit prerequisites, documented support, project inference and qualification questions. Published PROJECT integration justifies further evaluation. Exact format configuration and artifact/compilation semantics remain unresolved in the inspected sources.

The report preserves native responsibilities and current toolchain policy. It proposes a later experiment, without creating a root PBI, assigning a later sprint or changing adopted technology. Research completion is distinct from application qualification. [Requirements checklist](requirements-evidence.md) and [test/review results](sprint_E.23_tests.md) own outcome verification.

## Implementation boundary

Production construction is not applicable under PLAN/P1. No SQLcl command, database connection, package install, source conversion, workflow modification or application deployment runs. Only project research, reciprocal links, sprint tracking and evidence tooling change. Helpers render the actual delivered research into an offline reading view/gallery and slides, read native session history and check links. They do not orchestrate a product pipeline.

Initial uncommitted PBI-093/PBI-095 proposals remain preserved. They are outside the assigned work and remain Proposed. PBI-094 also remains separate Proposed work. Initial E.23 planning/research content is retained and refined with verified sources. No remote sprint implementation exists, so APEX_CICD_E.23 is not needed. Final publication is the expressly authorized APEX_CICD progress-repository push.

## Recovery observations

The first supported chat API read failed inside the filesystem sandbox during native state initialization. Approved execution outside that sandbox succeeded. The first HTML render used the default Python, which lacked the Markdown module. Rendering uses the existing bundled marked parser, without installing packages. Browser-host inventory was unavailable; native Chrome successfully opened and captured the actual sources. These are recovered evidence-tool issues, not Oracle product failures.

## YOLO decisions

Research unknowns are explicit findings, not blockers to desk-research acceptance. Local PPTX is required by P9 in the repository, so the presentation skill uses local Artifact Tool authoring. Slide/source screenshots depict actual inspection and do not imply runtime execution. Each capture’s index describes its action and limitation. [Handover](sprint_E.23_handover.md) records the artifact demonstration and review decision.

The deck finalizer initially lacked its runtime module-path environment. Supplying the installed RUNTIME_NODE_MODULES path recovered first-party import verification without changing the deck. All 22 renderer previews were inspected individually. Optional native PowerPoint inspection did not reach the deck: the file chooser resolved the known path but returned to its root entry after attempts to open it. No PowerPoint rendering or master-edit propagation claim is made. Supported Artifact Tool import, package/layout checks and individual full-slide renders supply the required deck verification.
