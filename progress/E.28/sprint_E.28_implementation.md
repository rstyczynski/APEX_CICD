# E.28 implementation

## Current increment

[PBI-131](../../BACKLOG.md#pbi-131-validate-partner-sql-transfers-through-receiving-pull-requests) is under construction under the [accepted design](sprint_E.28_design.md). The [requirements checklist](sprint_E.28_requirements_evidence.md) owns acceptance tracking. The first [receiving PR](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/1) contains exactly the original whitespace correction, attributed through Git's `-x` trailer. It targets the prepared 2.x main. No merge is claimed.

GitHub Actions runs the PR's native temporary merge candidate, recording its identity and testing its Oracle contracts. `sprint-work/E.28/receiving.yml` is the retained workflow source. SQL files remain the E.27 fixture simulation, without SQLcl PROJECT processing. `verify_fixture.py` independently installs exact fixture source in a unique, unauthenticated schema on the existing Oracle container, executes common, line and transfer assertions, and unconditionally drops only its owned schema and temporary container files. A first local run executed the assertions but missed DBMS_OUTPUT after changing PDB; issuing SET SERVEROUTPUT ON after ALTER SESSION restored observation and the repeat passed. This was an evidence collection defect, not evidence that the first run failed its SQL assertions.

`tests/foundation_prs.py` fills UT-131/IT-131 skeletons: real Git selection and ancestry, negative source/candidate/check identities before database work, native PR/check/merge identity and exact patch equality, followed by isolated Oracle checks. IT-131 requires actual completed transfer records and is not yet runnable to acceptance.

## Material decisions

Reuse verified pre-transfer Git histories in sprint-owned private labs. Source 1.x starts at 1c12d62, receiver 2.x at c590048, followed by explicit CI setup commits. Required PR checks are configured through native branch protection. Both protection requests returned HTTP 403, requiring GitHub Pro or public visibility; the alternative native ruleset request returned the same restriction. A narrowly scoped Product Owner question asks whether to publish the audited synthetic labs or enable Pro. There is no custom merge gate, waived criterion or assumed permission.

Native browser connector creation fails with “The browser access host is unavailable.” Native Chrome application access succeeds, so actual PR diff screenshots are available. Captures contain only the isolated intended window. The unavailable convenience connector is no longer treated as a UI blocker.

## User documentation

The [manual](sprint_E.28_user_manual.md) and [demonstration](sprint_E.28_increment_demo.md) are being prepared. Prerequisites: Git, authenticated GitHub CLI, approved account capability for native check enforcement, named Podman connection apex-cicd with apex-db, Python and SQLPlus inside that container. All fixture data is synthetic; this does not qualify production release behavior. Exact verified commands and outputs will be consolidated there; unverified paths remain explicitly pending.

## Rebuilding the checkpoint materials

From the repository root, `build_user_manual.py` invokes Pandoc using the E.28-local CSS/copy/mode assets. `build_gallery.py` creates thumbnails and relative navigation from the actual capture index. `prepare_presentation_assets.py` crops the reviewed originals for readable slides while retaining full captures. `build_presentation.mjs` uses the installed first-party Artifact Tool runtime and PRESENTATION_SKILL_DIR/RUNTIME_PYTHON/RUNTIME_NODE_MODULES supplied by that environment. It renders all slides, exports editable PPTX and runs the finalizer. A finalizer output filename must be new for another review. The verified 15-slide pair and validation receipts are retained; runtime/build intermediates are disposable scratch. `prepare_pages.py` prepares only the checkpoint lesson/gallery in a separate gh-pages clone, rewriting evidence links to the repository. None of these helpers replaces native GitHub workflow sequencing or merge enforcement.

## Preserved scope

The root checkout began with extensive uncommitted changes across other sprints and shared documents. They remain intact. E.28's own checkpoints are committed separately. The [scope snapshot](sprint_E.28_scope.md) preserves the exact current working E.28 plan without silently publishing a partial lifecycle baseline from unrelated prior edits.
