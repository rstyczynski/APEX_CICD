# E.27.1 demonstration walkthrough

Status: both graphical directions executed; final review and the earlier raw-tool privacy deviation are recorded in the handover. The [manual](user_manual.md) contains the complete graphical steps and exact SQL for both directions, with actual source/reception identities and observed recovery steps. [Requirements](requirements-evidence.md) own acceptance coverage; [handover](sprint_E.27.1_handover.md) owns review state. Open the [screenshot gallery](screenshots/index.html) beside the actual training VS Code window. Slides support the journey and do not substitute for operating it.

## Goal and starting state

Show a teammate how to transfer selected SQL changes between independently maintained Foundation lines using VS Code. Start fresh clones on local main at 1.x v1.1.0 and 2.x v2.0.0, with synthetic author identity and Git Graph Record Origin enabled. Use only synthetic training files and a prepared isolated window. No Oracle or APEX execution is promised in this replica.

## Stage 1. Prepare and inspect the baselines

Follow manual section 1. Clone each repository through Git: Clone, check out its release tag and recreate local main at that tag. Inspect original sql/format_message.sql in 1.x. Expected: no trim call and clean main. Requirements R1/R2. Captures 01–03 and 08.

## Stage 2. Make the one source fix

Follow manual section 2’s complete SQL. Edit the real formatter in VS Code, Save, inspect Source Control diff, stage and commit Fix greeting whitespace, then create e27-whitespace-fix. Expected: only the formatter return expression changes and the tag selects the new source commit. Requirements R2/R3. Capture 04 and tagged source history.

## Stage 3. Fetch, compare and receive the fix

In 2.x use Git Graph Repository Settings to add local 1.x as partner and fetch immediately. Inspect partner/main while receiving main remains at v2.0.0. Compare formatter before transfer. Right-click only the tagged source fix, choose Cherry Pick..., check Record Origin and confirm. Inspect receiving commit parent/trailer, then compare source and receiver again. Expected: one new receiving commit, source attribution, identical formatter and preserved line-specific API differences. Requirement R3. Captures 09–14 and [read-only receipt](tests/forward-observation.log).

## Stage 4. Create and receive the dependent reverse selection

Follow manual section 3: define limit, diagnostics, use limit, installer ordering, separate commits and exact e27-* tags. In 1.x fetch local 2.x as partner, compare all changes and inspect each selected commit. Cherry-pick only define-limit, use-limit and install-limit, in that order, each with Record Origin. Expected: three receiving commits, selected source attribution, identical selected files, diagnostics source-only and distinct APIs. Requirement R4. Actual execution completed: [source tags 23](screenshots/23-reverse-four-source-tags.png), [before comparison 29](screenshots/29-reverse-before-unobstructed-comparison.png), [three selection dialogs 33–35](screenshots/index.html#shot-33), [receiving origins 37–39](screenshots/index.html#shot-37), and [final comparison 40](screenshots/40-reverse-final-source-receiver-comparison.png). The [read-only Git receipt](tests/final-git-observation.log) confirms all stated Git outcomes.

## Stage 5. Show the limitation and recovery boundary

Show that fetching leaves files unchanged until a selected cherry-pick. Explain that missing SQL prerequisites prevent a working installation and diagnostics belongs only to 2.x. The E.27 manual contains historical Oracle evidence; this session’s Git replay does not rerun it. For conflict recovery use the available native Abort Cherry Pick control or the explicitly documented terminal fallback, then inspect history/clean files before retrying. Actual conflict recovery is unverified. Show the recorded UI-tool interruption as an automation limitation. Also show the real accidental folder rename and its native recovery (captures 18–19), detected before staging. Describe the misfocused unsaved formatter input and canceled commit, then the restored exact SQL and clean final working trees. These are observed operator/tooling errors, not invented Git product failures.

## Stage 6. Inspect delivery evidence

Open gallery overview, a full-resolution capture, previous/next navigation and associated requirement/evidence links. Open the [chat snapshot index](chat/index.html) and inspect separate conversation/tool views and their coverage. Inspect the final PowerPoint slide sequence once rendered. The desktop Chrome review verified file:// rendering, overview, next/previous and keyboard navigation, full-resolution opening and the linked final-Git log. The chat index opened paired conversation and separate collapsed tool views. Static validation checks every local image/evidence/navigation link. Slide validation and final visual audit are recorded in the verification report. Record actual Product Owner feedback in the handover record and close only after all accepted outcomes and audits pass.

## Current slide map

1. Cover. 2. Agenda. 3–4. Scope and native tool responsibilities. 5. Forward divider. 6. Baseline clones/tags. 7. Source edit and commit. 8. Partner fetch without applying changes. 9. Before-transfer formatter comparison. 10. Single forward cherry-pick with origin. 11. Receiving source trailer and exact one-commit outcome. 12. Reverse divider. 13. Ordered selection and diagnostics exclusion. 14. Four actual tagged source commits. 15. Three individual receiving selections. 16. Final source/receiver comparison. 17. Real editor error and recovery. 18. Verification divider. 19. Verified outcomes and historical Oracle boundary. 20. Closing questions.

The [PowerPoint deck](sprint_E.27.1_increment_demo.pptx) and walkthrough are the single presentation pair. Evidence references appear in slide footers and source notes. Each slide remains editable; screenshots are actual captures with native cropping for readable detail, not generated UI.
