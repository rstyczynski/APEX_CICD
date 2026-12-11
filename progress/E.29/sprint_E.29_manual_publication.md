# E.29 manual publication and document checks

## 3.2.1 publication — 2026-12-11

Source `94d976205efa8aade0a37c40a37784f94a95b2dd` is tagged `training/e29/walkthrough-v3.2.1`. A fresh sparse checkout supplied the shared initialization and cleanup helpers. Live Podman qualification created and removed the spare E.29 target without a SYS password prompt and confirmed the existing training schema remained. The external route and E.30 credential callback were checked separately with test inputs. Chrome confirmed both modes served the exact Pages artifact, displayed the correct version and setup instructions, and preserved the legacy VS Code redirect. The replay covered the changed database administration steps. [BUG-182](../../BUGS.md#bug-182--e29-prompts-for-sys-on-the-local-podman-lab) · [Pages deployment](https://github.com/rstyczynski/APEX_CICD/actions/runs/48817205424)

## 3.2.0 publication — 2026-12-10

Source `0c5cec4a2d5f4003e26a61d46a21aec4984c32f8` is tagged `training/e29/walkthrough-v3.2.0`. A fresh GitHub sparse checkout supplied the initializer, workspace SQL, exercise SQL and cleanup. Pages deployed `681189b214254abc01ab4903a67de084e9516def`. Chrome verified the live CLI and VS Code modes, the two copied endpoint exports, the single copied initialization command, the prerequisites, and the pinned version and changelog. Workspace provisioning and both deployment paths passed local native verification. [FR-23 evidence](sprint_E.29_requirements_evidence.md#fr-23--select-the-oracle-service-for-the-e29-apex-lab) · [Pages deployment](https://github.com/rstyczynski/APEX_CICD/actions/runs/48596326173)

## 3.1.1 publication — 2026-12-10

Source `387558996ac67bd19655c9f7f090d9e38117d31e` is tagged `training/e29/walkthrough-v3.1.1`. A fresh GitHub sparse checkout supplied the setup and cleanup helpers. Pages deployed `60dc85d6890e7ba154addfc43b6fcef145edad11`. Chrome verified both modes show and copy the two exports before checkout, the version and changelog, the embedded images, and the prerequisite link with the other labs’ JSON block collapsed. [FR-23 evidence](sprint_E.29_requirements_evidence.md#fr-23--select-the-oracle-service-for-the-e29-apex-lab) · [Pages deployment](https://github.com/rstyczynski/APEX_CICD/actions/runs/48593253242)

The walkthrough is an execution review draft. [Switchable HTML](sprint_E.29_user_manual.html), [complete-source Markdown](sprint_E.29_user_manual.md), [standalone slide walkthrough](sprint_E.29_increment_demo.md) and [gallery](screenshots/index.html) link actual evidence and missing UI work. The current gallery contains actual native training-window captures, with dated navigation observations and explicit authenticated-app gaps.

## Publication scope

Only the new `repo_interchange_e29/` subtree is prepared on the existing APEX_CICD gh-pages branch. E.27/E.28 pages are preserved. The published draft distinguishes verified graphical repository/manual/gallery steps from pending authenticated application acceptance. Evidence links target the dedicated `e29-execution-evidence` progress branch in APEX_CICD, rather than nonexistent E.29 files on main. The root checkout's unrelated dirty work is preserved. Its active local PLAN/board are not replaced from a stale remote base. A branch publication is a resumable evidence delivery, not a lifecycle closure or main merge.

## Verification boundary

Static checks inspect relative file/fragment targets, both mode links/classes, JavaScript syntax, full SQL source synchronization and standalone embedded assets. HTTP verifies both published query URLs and the gallery are served, with response bytes matching prepared files. These checks do not prove browser mode switching, chapter position, copy controls, layout, image navigation or illustrated step execution. Those remain mandatory UI checks under R29-5; see [blocker audit](sprint_E.29_remaining_requirements.md). Exact static and HTTP receipts are retained under tests and linked in its inventory. Publication refs and response observations are appended after actual push/check.

## Observed publication — 2026-12-08

Origin evidence branch `e29-execution-evidence` initially points to **05c04878f93f625172a9d3a1c4dcc64dca86112e**, containing checkpoint1db0d8e7 and the corrected qualification/review draft. Origin gh-pages commit **e9b66d800a13810bfb28ea7afd7b27c63bd4b961** changes only the two E.29 HTML files. Native Pages build1442517275 reports built for that commit. The first HTTP request during building returned404; after the successful build, both [CLI](https://rstyczynski.github.io/APEX_CICD/repo_interchange_e29/?mode=cli) and [VS Code](https://rstyczynski.github.io/APEX_CICD/repo_interchange_e29/?mode=vscode), plus the gallery, return200 with bytes exactly matching the prepared files. [HTTP receipt](tests/pages-http-verified.json) preserves hashes and the visual-verification limit. Remote branch refs were read back. No main merge or sprint completion is claimed.

## Same-chat continuation publication

Origin progress branch advanced to **9571cd61** for the independently completed capture-navigation implementation and retry audit. Gh-pages **13488bb6ef089edf87c4c81486dcfe88d3697e95** changes only E.29's gallery HTML. Its native Pages build reports built. Both existing manual modes and the updated gallery return200 and exact prepared bytes; [continuation HTTP receipt](tests/pages-continuation-http.json) records hashes. This proves serving/identity, not actual image navigation: the real-capture registry is empty and visible acceptance remains blocked. No other sprint's page or root lifecycle field is published as part of this continuation.

## Sixteenth-continuation native UI and publication repair

Progress commit **1eb5b97d7a80a51775458be67e1f4e1b4f627e80** is published to origin/e29-execution-evidence. Native push reports a local remote-tracking-ref lock permission warning after upload; GitHub's git/ref API independently confirms the full remote SHA. No force push, main merge or unrelated working-tree change is made.

Gh-pages **84a0371e43ce6b3f719ce7fbeee46802b61c597b** publishes actual native captures and the illustrated manual. Both modes return exact prepared bytes and visibly retain chapter2 after selection. Public gallery navigation exposes a real preparation defect despite HTTP identity: a semicolon inside captured prose truncates the original data-rewrite match. **677c9119d1922421e490be25b36bebcd1b1d5469** bounds the replacement by the next declaration; generated Pages script syntax now joins the maintained static checks. Its native build succeeds, HTTP matches repaired bytes and actual native Chrome verifies viewer/next/full-size/last/previous recovery. [Initial HTTP identity](tests/pages-native-ui-publication-http.json), [recovered gallery bytes](tests/pages-gallery-recovery-http.json) and [visible execution](tests/manual-gallery-ui.md) preserve failure and repair separately.

Gh-pages **6f2168c** adds the actual recovery observation, bringing the gallery to29 captured interactions. Final build/ref/HTTP and visible boundary checks are retained below once observed. These commits change only repo_interchange_e29. Authenticated original/updated Home, greeting submission and running-app demonstration remain pending the mandatory user-operated password change. Publication does not establish sprint closure.

Final Pages **6f2168c5f5b758877052cce8a2964eb9ceda67b2** reports built. [Final29 HTTP](tests/pages-final29-http.json) confirms both mode URLs and gallery200/exact bytes. [Native final review](tests/native-ui-final29-review.json) and actual tool observations verify29/29 Next disabled and Previous28/29. The full tested public failure/recovery and final manual modes are preserved in the gallery and native execution record.

## Final accepted edition — current

Completed browser/material increment **50b5b830be552c2b9dad03c75360557ca31b2717** is published to origin/e29-execution-evidence. Pages **00b9b52d25534cfb4125cb8b7b42d8d78c67a589** changes only repo_interchange_e29: one manual, gallery and10 new actual application captures. Native Pages build reports built. [Final39 HTTP identity](tests/pages-final39-http.json) confirms both mode URLs, gallery and all39 registered images return200 and exactly match prepared files.

Native Chrome first visited during building and correctly showed the previous edition; it is not counted as final verification. After built status, cache-busted public CLI displays Verified execution and39 captures. The actual native mode menu selects VS Code, retains chapter9 in the URL and viewport, and shows its graphical route. The chapter heading stays below the sticky toolbar. The public gallery opens original Home30/39; Next reaches original history31/39; full-resolution opens actual2132×515 original-history.png. At39/39 Next is disabled; Previous returns World configuration38/39. These are visible UI results, separately from HTTP identity. No recursive self-capture is added.

The ordinary authenticated application journey is now complete, including exact new greeting ID21 and separate qualified views; [browser acceptance](tests/browser-acceptance.md) supersedes the earlier current-password-gate descriptions. Dated publication failures and repairs above remain historical. Both [CLI](https://rstyczynski.github.io/APEX_CICD/repo_interchange_e29/?mode=cli) and [VS Code](https://rstyczynski.github.io/APEX_CICD/repo_interchange_e29/?mode=vscode) links serve the single final edition.

## Tutorial 1.0.1 validation corrections — 2026-12-09

Product Owner review of the published CLI tutorial identified five presentation defects. The source and generated manual now introduce the learner’s task, explain the optional shortcut to instructor-deployed apps, and place the five package links in the chapters that use them. The review and deployment instructions still introduce the receiving pull request, the native check, the tag and the release. [BUG-106 through BUG-110](../../BUGS.md#bug-106--e29-introduction-exposes-design-and-acceptance-records) · [PBI-129](../../BACKLOG.md#pbi-129-replay-the-foundation-migration-across-partner-repositories) · [FR-15 and FR-17](../../docs/srs.md#fr-15--publish-foundation-manuals-to-github-pages)

### Prepublication verification

The Markdown expansion and Pandoc build passed. An HTML comparison against the live baseline found all 78 command and SQL blocks identical and every screenshot element identical. GitHub’s release API confirmed each of the five fixed tags and its existing ZIP, SOURCE_SHA and SHA256SUMS assets. Headless Chrome exercised both candidate modes. It followed the completed-app shortcut, loaded a chapter 9 screenshot, switched modes while preserving chapter 9, verified the package links and version footer, and copied a shell block to the clipboard.

This revision changes training text and navigation. The existing native verification, application replay, and database cleanup evidence covers the unchanged commands and packages. No new Oracle deployment or cleanup was run for this revision. [Post-closure replay](tests/post-closure-replay-2026-12-08.md) · [Package verification](tests/bug69-release-verification.json)

### Live publication verification

GitHub Pages built and deployed `eadb495b4ecc61e4829cf7c65550240eb22fd406`. Both public mode URLs returned HTTP 200 and matched the release candidate byte for byte. The deployed HTML SHA-256 is `1bc4a8a9fae5f0f5d7a1ecca9e045ab36960d8d2b6e541fd19fd02a42b1520cb`. Live Chrome repeated the shortcut, chapter 9 screenshot load, mode switch, package-link, clipboard and version-footer checks successfully in both modes. [Pages deployment](https://github.com/rstyczynski/APEX_CICD/actions/runs/48293051995) · [CLI](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=cli) · [VS Code](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=vscode)
