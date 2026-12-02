# E.23 increment demonstration — APEXlang research

## Goal and starting state

The Product Owner will inspect the actual [investigation](../../docs/apexlang-investigation.md), relate published support to all twelve accepted use cases and decide whether a later qualification experiment merits authorization. [PBI-096](../../BACKLOG.md#pbi-096-investigate-apexlang-cicd-against-current-sqlcl-project-use-cases) owns research acceptance. This walkthrough matches the [22-slide presentation](sprint_E.23_increment_demo.pptx). The [manual](user_manual.md), [handover](sprint_E.23_handover.md), [source ledger](sources.md), [gallery](screenshots/index.html) and [chat archive](chat/index.md) provide operating reference and evidence.

Start with the APEX_CICD checkout containing this sprint’s delivery. No database or credentials are required. The `code` command must be on PATH for the copyable file-viewing sequence. A browser opens local HTML without a server or external assets. Internet access is needed only for current Oracle pages; retained captures and source observations remain available offline. This is a document demonstration, so database provisioning, source export, compile, stage, package and deployment do not apply. Nothing in this walkthrough changes the application.

The supported review variations are offline report/gallery inspection and online source inspection. Neither variation is a runtime qualification of APEXlang. The starting state contains a dated report and evidence, not a converted application.

## Stage 1 — Open the real deliverable

Slides 1–7 establish the question, research scope and architecture before the walkthrough. Git owns accepted source history. SQLcl PROJECT owns export/stage/verification/release/artifact/deployment. The APEXlang compiler processes definitions and MMD; the APEX runtime executes behavior. GitHub Actions sequences visible workflow steps, utPLSQL checks API/data behavior and browser checks assess UI behavior. These responsibilities are retained design constraints, not new implementation delivered in E.23.

Run the following in one terminal from any directory inside the checkout. The first command discovers the repository root. The remaining commands open files for reading and make no application changes.

```bash
cd "$(git rev-parse --show-toplevel)"
code docs/apexlang-investigation.md
code progress/E.23/research.html
code progress/E.23/requirements-evidence.md
```

In VS Code, preview the Markdown report. Use Reveal in Finder or the file explorer on `research.html`, then open that file in your browser. Expect the report title, date, linked acceptance sources, Finding and section navigation. The browser’s address must end in `progress/E.23/research.html`. Read the bounded recommendation beneath Finding. Compare [capture 03](screenshots/03-research-start.png). This demonstrates R4/R5, not a runtime application feature.

## Stage 2 — Inspect a source and its limitation

Slides 8–10. In the report’s Finding, follow SQLcl 26.2 release notes. Expect Oracle’s New Features section naming PROJECT APEXlang support. Inspect [capture 01](screenshots/01-oracle-project-support.png) and S1 in the [source ledger](sources.md#s1--sqlcl-262-release-notes). Return to the report. Review prerequisites: initial APEX/client support, later PROJECT integration, selected-file import and translations have different version boundaries. The recorded project versions remain historical evidence rather than a fresh runtime inspection.

Open the linked changelog and select 26.2.2. Expect the static-file corruption fix under Issues Fixed, as in [capture 02](screenshots/02-static-file-fix.png). This is a documented vendor defect/fix, with no claim of local reproduction. Review 26.3.1 layout corrections and the version-specific import-offset concern. These facts explain why a future exact-build qualification must cover assets and identities. R1/R3/R4 apply.

For offline review, use the gallery’s first two images and the source ledger. If Oracle is unavailable, state that live source refresh is unavailable and use the explicitly dated observations. Do not silently replace a dated observation with a current product-support guarantee.

## Stage 3 — Inspect the lifecycle

Slide 11. Return to the local report and click Lifecycle. Expect a visible Native PROJECT lifecycle heading, then init/config, export, stage, verify, release, gen-artifact and deploy. Read each native responsibility and its project qualification boundary. Follow the PROJECT reference if online. [Capture 05](screenshots/05-lifecycle-navigation-final.png) records the corrected heading alignment.

Pay particular attention to Q1/Q2: published integration does not expose exact format-selection and compilation/artifact details in the sources reviewed here. These are explicit unknowns. No configuration key or runnable SQLcl command is guessed. Check R3 against the [requirements checklist](requirements-evidence.md).

## Stage 4 — Walk every actor goal

Slides 12–16. Click Use cases. Expect the visible Use-case assessment heading and actor context. Scroll through UC-1, UC-2 and UC-3 (Foundation, configuration, greetings/history), then UC-4/5/6 (reviewed delivery, recovery, reproduction), UC-7/8/9 (integration, onboarding, reservation/task preparation), and UC-10/11/12 (capture, delivery verification, initial source baseline). Each entry describes published relevance, project implication and a remaining check. Compare the SRS goal and success criterion through the SRS link. [Capture 04](screenshots/04-use-case-navigation-final.png) supports this interaction.

All twelve entries are mandatory mapping coverage under PBI-096. None is marked as a behavioral APEXlang test pass. Show UC-9 explicitly: finer source files do not establish atomic component reservation. Show UC-3: compiling source does not prove retained greeting/history values. These limitations keep the research interpretation aligned with accepted requirements. R2 applies.

## Stage 5 — Review gaps and recommendation

Slides 17–21. Click Questions and read Q1 through Q6. Configuration and compilation semantics precede capture fidelity, identity/data, same-app collaboration and measurements. Follow Recommendation. Expect a separately authorized native-PROJECT qualification experiment, preserving current delivery responsibilities and NFR-5. [Capture 06](screenshots/06-qualification-questions-final.png) and [capture 07](screenshots/07-recommendation.png) show actual inspection.

No local runtime experiment failed or passed in E.23. The source reference’s import-option naming inconsistency needs exact-build clarification. The reported static-file defect is Oracle’s historical finding. Recovered evidence-tool failures are described in [implementation](sprint_E.23_implementation.md), without suggesting application damage. PBI-096 completes research; PBI-093/094/095 remain separate Proposed items. No new qualification PBI or sprint is scheduled. R4 applies.

## Stage 6 — Inspect evidence and handover

Slide 22 closes with questions and priorities. Open the [gallery](screenshots/index.html) directly in a browser. Select a thumbnail, read the caption and observed outcome, click Next and Previous, and open the full-resolution image. Expect local links and actual PNGs without external requests. The index connects each interaction to R1–R5 and the [review record](sprint_E.23_tests.md). Readable full-size images carry evidence; thumbnails are navigation aids.

Open the [chat index](chat/index.html). Select a timestamp/thread snapshot, read the User/Assistant conversation and use Tool activity to inspect associated calls/results. Coverage, truncation and media limitations are explicit. HTML shows recorded commands as escaped content. The final message after the latest export will require capture on the next continuation. R5/R6 apply.

Inspect [test/review results](sprint_E.23_tests.md), [audit](sprint_E.23_documentation_audit.md) and [closure](sprint_E.23_closure.md) for final checks, commit and lifecycle evidence. Discussion should decide whether and when to authorize the bounded experiment. The YOLO handover decision concerns the verified research only. No Product Owner reaction or production acceptance is inferred from silence.
