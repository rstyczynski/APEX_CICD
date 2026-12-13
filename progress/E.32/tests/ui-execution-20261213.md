# Actual UI observations — 13 December 2026 continuation

## Safari report and print preview

Using supported `mcp__cua_repl.js`, an isolated Safari window was opened with `super+n`. Its observed window identity ended `6F0E0B57-8B43-4102-B4C1-342BA3A5FE2F`. Navigating to the actual `native-20261213T144323888738Z/valid-e29.html` report showed Foundation check, the recorded timestamp, READY, selected Java21/SQLcl25.4.1 builds and all nineteen readiness outcomes. This was historical report rendering, not a fresh database test.

The application-window screenshot [03-compatible-report-safari.png](../screenshots/03-compatible-report-safari.png) was captured directly with `safari.getScreenshot({emit:false})` and inspected. It is legible, includes the report identity/result/print control and excludes unrelated windows.

A fresh accessibility read followed by clicking the observed Print / Save PDF button opened the actual native A4 print sheet, with All6 Pages and page previews. [04-report-native-print-preview.png](../screenshots/04-report-native-print-preview.png) captures that sheet directly. The preview is readable at full resolution; its page thumbnails are context for pagination, not a substitute for inspection of saved pages. The physical printer was offline; no physical print was attempted or required for this PDF route.

The PDF action opened Save. Entering a destination did not produce the intended path; an observed name field contained appended path text. A subsequent interaction returned a different, unrelated browser window. No capture of that unrelated window was saved and no further action was taken there. The intended `tests/e32-compatible-report.pdf` does not exist. Saving and inspecting PDF remains unverified.

## Independent browser fallback

`cua.createBrowserTab('iab', ...screenshots/index.html...)` returned exactly `The browser access host is unavailable`.

Native `cua.getApp('com.google.Chrome')` subsequently succeeded. A separate new task window rendered the E.32 gallery and the actual compatible report. Clicking its Print / Save PDF opened the native print dialog and PDF action opened Save. After setting a simple filename and clicking Save, the report returned, but no PDF was found under the sprint evidence directory or isolated training directory. No successful saved-PDF claim is made.

`cua.getApp('com.microsoft.VSCode')` then timed out after30 seconds and reset the CUA kernel. This remains an actual terminal-UI access failure; native CLI functional receipts do not substitute for the pending integrated-terminal interactions.

## Proof boundaries

R7/R10 now have actual report-rendering and print-preview captures. Gallery navigation, archive navigation, terminal standard/compatible/refusal-recovery UI, saved PDF inspection and release/handover remain pending unless later sections below record their actual outcomes. No all-pass UI receipt is created from this partial record. The supported history archive retains exact call arguments and chronology; unreviewed browser response units are explicitly withheld for privacy rather than serializing unrelated window metadata.


## Later verified outcomes

Native Chrome successfully opened the updated four-capture gallery. Thumbnail3 selected #capture-2; Next selected #capture-3; Previous returned to #capture-2; Full resolution loaded the actual2772×1898 report PNG. [Capture05](../screenshots/05-gallery-report-navigation.png) shows the legible rendered scenario. An initial stale element-ID click failed, then the current state supplied fresh indices and the links worked.

The current continuation's conversation snapshot153558375954Z opened locally, showing actual role-labeled text and coverage limits. Tool activity navigation opened the separate tool HTML; accessibility omitted its descendants, so the actual screenshot supplied coordinates for the first collapsed exec call. It expanded successfully to readable command text. Index returned to local chat/index.html. [Capture06](../screenshots/06-readable-chat-conversation.png) and [capture07](../screenshots/07-readable-tool-activity.png) preserve these observed states.

The PDF search located the run-created e32-compatible-report.pdf in the earlier default E.31 screenshots directory. It was moved into [E.32 tests](e32-compatible-report.pdf). Native pdfinfo identifies Chrome Helper/Quartz, A4, six pages, creation13 December2026 16:39:19 CET. Poppler26.12.0 rendered all six pages to disposable .local-apex/e32/pdf; each was visually inspected at1100px. All report sections and long wrapped paths are readable; the final retrieval guidance contains no credential value. Text extraction omits rasterized proportional text, so visual page inspection supplies the layout evidence. No PDF was fabricated or regenerated outside the actual browser print operation.

Opening the isolated training README with the supported vscode://file protocol produced an Open Visual Studio Code.app confirmation. Accepting opened the application route, but getApp('com.microsoft.VSCode') again timed out30 seconds and reset the kernel. This tested supported alternative did not restore terminal UI. No Terminal restriction was bypassed.

The final seven-capture gallery was reloaded and its report thumbnail, Next, Previous and Full resolution paths passed again. The saved PDF was opened in Chrome; after dismissing its nonbinding annotation help, the actual viewer showed page1 of6 at100%, with Foundation check and READY. [Capture08](../screenshots/08-saved-report-pdf.png) records this visible saved outcome.

The final eight-capture gallery passed thumbnail8 → #capture-7, Next wraparound → #capture-0, Previous wraparound → #capture-7 and Full resolution → actual2908×1898 capture08. No further gallery content change is planned for this checkpoint.

## Remaining independent-environment audit

The installed VirtualBox CLI's first read-only VM inventory failed inside the sandbox with NS_ERROR_SOCKET_FAIL. The approved escalated read succeeded and listed one existing CentOS8 VM; no available clean macOS desktop was identified. That unrelated guest was not changed. The native GitHub Actions macOS runner already used for API permission tests is not a GUI learner desktop with no prepared tools. A Linux Podman guest cannot establish the macOS desktop criterion. No clean macOS restore image or separate accessible macOS desktop is supplied. Installing a VM manager alone would not prove or supply that required environment; replacing the prepared host would destroy unrelated settings and workloads outside this sprint's scope.

The changed evidence-only delivery check now reaches the explicit false terminal_standard observation, rather than a missing file: see delivery-seventh.log. HTML, print, gallery_navigation and archive_navigation are true with their bounded observations; terminal_standard, terminal_compatible and refusal_recovery remain false. Core functional source is unchanged, so its current formal A2/native/hosted results remain source-bound evidence and excluded regression is not rerun.


## Local prerequisites and historical report

The actual source-draft prerequisites HTML opened locally in Chrome; local Podman route navigation selected #apex-lab-setup. Capture09 records the adjacent access instructions after a deliberate upward scroll, not a claimed setup outcome. Browser Find selected the macOS section and capture10 shows its draft/publication boundary and native bootstrap instructions. Scrolling to the end showed the footer containing only linked2.1.0; capture11 records it. The draft's GitHub main changelog destination remains a future coordinated publication check; no matching live2.1.0 claim is made. The shared source has no mode switch or clipboard control to exercise; these controls are not invented. Full lesson replay/copy execution still depends on the integrated terminal and clean desktop.

The exact previously regenerated `native-20261213T144323888738Z/regenerated.html` opened in Chrome. It visibly showed Foundation saved snapshot, the original E.28 timestamp, READY and “Historical snapshot: no checks rerun; this is not current readiness.” Capture12 records this distinction. Stage F historical rendering is now observed; the separate genuine print/PDF check remains on the compatible E.29 report. No second print is claimed or needed for the identical report template.

Final12-entry navigation recheck: first navigation attempt returned the user-changed guard. A fresh state query showed the same task-owned historical-report page. Retrying after that supported refresh opened the final gallery. Next from capture11 selected #capture-11; Next wrapped to #capture-0; Previous returned to #capture-11; Full resolution opened the actual2908×1898 capture12. No unobserved thumbnail or evidence-document navigation is inferred. Static checks separately resolve all image/evidence links. This later actual recheck closes the specifically pending gallery12 navigation observation in review6, without altering that original review text.
