# E.29 manual publication and document checks

The walkthrough is an execution review draft. [Switchable HTML](sprint_E.29_user_manual.html), [complete-source Markdown](sprint_E.29_user_manual.md), [standalone slide walkthrough](sprint_E.29_increment_demo.md) and [gallery](screenshots/index.html) link actual evidence and missing UI work. No screenshots are present; previous/next controls are disabled rather than a fictitious image-navigation success.

## Publication scope

Only the new `repo_interchange_e29/` subtree is prepared on the existing APEX_CICD gh-pages branch. E.27/E.28 pages are preserved. The published draft is labeled with unverified browser/graphical steps. Evidence links target the dedicated `e29-execution-evidence` progress branch in APEX_CICD, rather than nonexistent E.29 files on main. The root checkout's unrelated dirty work is preserved. Its active local PLAN/board are not replaced from a stale remote base. A branch publication is a resumable evidence delivery, not a lifecycle closure or main merge.

## Verification boundary

Static checks inspect relative file/fragment targets, both mode links/classes, JavaScript syntax, full SQL source synchronization and standalone embedded assets. HTTP verifies both published query URLs and the gallery are served, with response bytes matching prepared files. These checks do not prove browser mode switching, chapter position, copy controls, layout, image navigation or illustrated step execution. Those remain mandatory UI checks under R29-5; see [blocker audit](sprint_E.29_remaining_requirements.md). Exact static and HTTP receipts are retained under tests and linked in its inventory. Publication refs and response observations are appended after actual push/check.

## Observed publication — 2026-12-08

Origin evidence branch `e29-execution-evidence` initially points to **05c04878f93f625172a9d3a1c4dcc64dca86112e**, containing checkpoint1db0d8e7 and the corrected qualification/review draft. Origin gh-pages commit **e9b66d800a13810bfb28ea7afd7b27c63bd4b961** changes only the two E.29 HTML files. Native Pages build1442517275 reports built for that commit. The first HTTP request during building returned404; after the successful build, both [CLI](https://rstyczynski.github.io/APEX_CICD/repo_interchange_e29/?mode=cli) and [VS Code](https://rstyczynski.github.io/APEX_CICD/repo_interchange_e29/?mode=vscode), plus the gallery, return200 with bytes exactly matching the prepared files. [HTTP receipt](tests/pages-http-verified.json) preserves hashes and the visual-verification limit. Remote branch refs were read back. No main merge or sprint completion is claimed.

## Same-chat continuation publication

Origin progress branch advanced to **9571cd61** for the independently completed capture-navigation implementation and retry audit. Gh-pages **13488bb6ef089edf87c4c81486dcfe88d3697e95** changes only E.29's gallery HTML. Its native Pages build reports built. Both existing manual modes and the updated gallery return200 and exact prepared bytes; [continuation HTTP receipt](tests/pages-continuation-http.json) records hashes. This proves serving/identity, not actual image navigation: the real-capture registry is empty and visible acceptance remains blocked. No other sprint's page or root lifecycle field is published as part of this continuation.
