# E.31 actual browser interactions

## Native fallback

The IAB browser host again returned unavailable after continuation. Native Chrome app control successfully opened an isolated Incognito task window. Initial existing-window accessibility state is explicitly redacted from the versioned transcript; no unrelated window was captured. Native focus sometimes returned to the original browser window. The task window was selected through the native Window menu using observed labels; fresh accessibility state grounded subsequent controls. No shell browser automation or mocked UI was used.

## Alpha start

Opened the real alpha endpoint at http://127.0.0.1:38080/ords/apex_admin. Oracle APEX Administration Services rendered the Username/Password fields and Sign In to Administration control. An early capture-command search landed in the username field while DevTools was still opening; it was cleared before capture and never submitted. This was capture preparation, not an APEX login failure. Used the native DevTools Capture screenshot command in an undocked capture window, saving the actual browser viewport directly to the sprint folder. The browser address bar/session token and desktop are absent from the image. No credential was entered or captured. This establishes rendered sign-in-page access, not authenticated browser login.

Capture time: 2026-12-12T23:23:41.090422+00:00. Source: corrected candidate 039605493c3614f089c338c2602a81589952825f, while the full native replay continued. SQL/private-account checks remain independent functional evidence in the current A3 log. Earlier unavailable captures remain historical gaps; this image is not backdated to those interactions.

## Gallery first render

Opened the offline screenshot gallery in the isolated native Chrome task window. Its overview, first image, caption and navigation rendered legibly. gallery-overview.png records this early one-image state, rather than a later final-gallery claim.

## Alpha authenticated

Entered ADMIN and the current private cached APEX administrator password into alpha's actual localhost sign-in form and clicked Sign In to Administration. The resulting authenticated Administration Services route displayed Manage Requests, Manage Instance, Manage Workspaces, Monitor Activity and workspace counts. Accessibility readback showed admin/internal and Oracle APEX 24.2.0. Captured the actual resulting viewport as alpha-administration-authenticated.png; password entry was never captured. Native SQL and separate private account checks remain the functional source for accounts beyond this browser login.

## Beta start

Navigated to the independent beta endpoint http://127.0.0.1:38081/ords/apex_admin. The real APEX 26.1 sign-in layout rendered with blank fields. beta-administration-start.png records this starting state.

## Beta authenticated

Entered ADMIN and beta's current private cached APEX administrator password into its localhost form and submitted Sign In to Administration. Verified the authenticated administration-services route, management controls, workspace summary, admin/internal and Oracle APEX 26.1.0 by fresh accessibility readback. beta-administration-authenticated.png directly captures the browser viewport including the version footer. Both alpha and beta are fresh handover targets prepared after the completed formal cleanup replay; they are not represented as the pre-cleanup retained data.

Native capture preparation occasionally exceeded the provider's per-call MRTR limit, resetting its kernel. Rebound native app control and used smaller sequential calls with fresh accessibility observations. These were automation recovery events, not application login failures. Earlier uncaptured interactions remain gaps in capture-gap.md. No network/HAR data was exported.

## Offline navigation

In the final five-image gallery, clicked beta's thumbnail and observed #capture-5, Previous to #capture-4, Next to #capture-5, Full resolution to the actual 2908×1656 PNG, browser Back, then Associated execution evidence to browser-interactions.html#beta-authenticated. All destinations opened. Opened chat/index.html, clicked the latest HTML snapshot (20261213T000936473893Z), observed readable User/Assistant headings and linked separate Tool activity, then opened Tool activity successfully. Structural local-link checks supplement these actual clicks.

## Prerequisites local preview

Opened the isolated Pages preview in actual native Chrome. Fresh accessibility readback exposed the destructive warning before the initialization listing, explicit second-stack preservation and ports, private-cache instructions, error/recovery guidance and version history. Captured prerequisites-local-preview.png; inspected at 1264×720, with readable desktop typography and navigation. This image still shows the truthful draft banner before release. It is not evidence that a clean operating-system setup or every platform installation step was replayed. Native e31lab high-port variants were executed in A3; generic protected Foundation defaults were not re-executed. The page has selectable code listings, not copy buttons; Bash syntax and exact SQL/source matching are separately checked.

## Live prerequisites

Opened the actual published https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/ in native Chrome. Followed local Podman lab to #apex-lab-setup and captured its real viewport. At1264×720 the default deletion warning and guarded clone/sparse/install block are readable. The release page has no draft banner. Scrolled the actual HTML content to the bottom: footer link text was only1.3.0. Clicked it and observed the matching GitHub prerequisites-version-history.md#130, rendered heading1.3.0 and timestamp2026-12-13 01:15 UTC+01:00. Went Back, scrolled up, clicked Back to training index, observed Foundation index, clicked Prerequisites and returned to the live edition. These were actual UI actions, separate from byte matching and link parsing. No clipboard button exists on this shared page; no clipboard execution is claimed.
