# E.20 requirement-to-evidence checklist

## Mandatory acceptance

R1 — Three independently staged APEX UI and database features. Source: [PBI-088](../../BACKLOG.md#pbi-088-verify-multiple-feature-staging-with-ui-and-database-changes), first sentence and Test. Pending.

R2 — Declare exact pairwise disjoint table sets before feature work. Source: PBI-088, second sentence, and [PLAN E.20](../../PLAN.md#sprint-e20---verify-multiple-feature-staging-with-ui-and-database-changes). Pending design declaration.

R3 — Each feature has passing independent pipeline tests. Source: PBI-088, second sentence and Test. Pending real GitHub execution.

R4 — Preserve separate native staging directories and deliver A/C in one numbered native SQLcl release. Source: PBI-088, third sentence and Test. Pending.

R5 — Verify both selected database migrations and UI behavior, B excluded and preserved. Source: PBI-088 Test. Pending real target and browser observations.

R6 — Retain existing data and safe repeat deployment. Source: PBI-088 Test. Pending before/after observations and native repeat.

R7 — Smoke, unit and integration new-code and full regression gates. Source: PLAN E.20 Test/Regression. Pending six gates.

R8 — Documentation, live demonstration, presentation pair, audits, local commits and truthful closure. Source: manager phases 1–5, patch P8/P9, Product Owner execution instructions. Pending.

R9 — Readable application captures, indexed offline gallery and verified navigation/links. Source: Product Owner Application screenshots and Screenshot gallery sections. Pending.

R10 — Timestamped thread chat snapshots with readable Markdown/HTML and separate tools, coverage and index. Source: Product Owner Chat history archive section. In progress; no full-coverage claim.

R11 — Actual tool/project compatibility before each native lifecycle operation. Source: AGENTS SQLcl compatibility, SRS NFR-5. Pending executable check.

## Implementation choices and excluded scope

Feature identities, exact UI layouts, new fixture schema names and workflow layout are implementation choices; conflict detection, resolution, production readiness and three simultaneous human developers are not acceptance claims. The [setup](sprint_E.20_setup.md) records authority and baseline. The [design](sprint_E.20_design.md) will declare tables before changes. No simulation can discharge R1–R6.

## Design declaration

R2 is satisfied by the pre-implementation [design declaration](sprint_E.20_design.md#design) and [machine-readable declaration](../../sprint-work/E.20/declarations.json). A, B and C each own exactly one distinct table. R1 baseline construction is underway. Native baseline installation ran six changesets successfully, with three tables and three applications; [native output](tests/baseline-install.log). The first authenticated [baseline A capture](screenshots/baseline-a-a-result.png) shows its retained row and baseline label.

## PBI-088.1 verified contribution outcome

R1/R2/R3 pass for three independent author contributions: [declarations](../../sprint-work/E.20/declarations.json), actual [A](tests/browser-author-a-a.json), [B](tests/browser-author-b-b.json) and [C](tests/browser-author-c-c.json) UI results, native [A](tests/author-a-clone-stage.log)/[B](tests/author-b-clone-stage.log)/[C](tests/author-c-clone-stage.log) stage/verify outputs and successful pipeline run metadata [A](tests/pipeline-A-run.json)/[B](tests/pipeline-B-run.json)/[C](tests/pipeline-C-run.json). Each migration is nonempty and changes its single declared table. Hosted UI-source tests and actual prepared-host browser behavior have separate scopes. R4–R10 remain under verification; no parent completion is asserted.

## PBI-088.2 verified selected release

R4–R6 pass: the [numbered artifact](tests/e20-1.1.0.zip) preserves exact original A/C migration bytes recorded in [acceptance identities](tests/acceptance.json), excludes feature-b stage and retains its unchanged branch. [Actual native upgrade](tests/selected-deploy.log) runs both migrations and selected APEX updates. [Target assertion](tests/selected-assert.log), actual browser receipts for [A](tests/browser-selected-i-a.json), [B](tests/browser-selected-i-b.json), [C](tests/browser-selected-i-c.json), [zero-work repeat](tests/selected-repeat.log) and [repeat assertion](tests/repeat-assert.log) establish the observable result. Retained before/after/repeat row snapshots are byte-identical. All five completed gates pass; R7 full integration regression and R8 final handover remain pending. [Gallery/HTML review](tests/gallery-verification.md) records real navigation in native Chrome.
