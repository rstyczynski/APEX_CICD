# E.29 screenshot evidence index

[Requirements](../sprint_E.29_requirements_evidence.md) own mandatory acceptance. [HTML gallery](index.html) is the local navigation entry. No images have been captured; these are gaps, not completed interactions.

## 1. Baseline running application

R29-2/R29-5: intended Home state with Create greeting and original Greeting history. Installed target metadata is verified in [before-state observation](../tests/qualified-before.log); this does not prove browser rendering. Browser host unavailable; native Chrome/Safari returned cgWindowNotFound and VS Code control timed out. A later Chrome retry returned the same error. No screenshot is available.

## 2. Source and receiving review

R29-1/R29-5: intended actual GitHub/VS Code source selection, receiving diff, failed check/refused merge, recovery and current reviewed merge. [Review receipt](../tests/page-pr-reviewed.json), [review text](../tests/page-review.md) and [refused merge](../tests/blocked-merge.log) preserve functional/API observations; no graphical execution is claimed.

## 3. Deployed Home and persisted greeting

R29-2/R29-5: updated control, submission success and refreshed exact Greeting history require live browser observation/capture. Pending UI access; no screenshot or mock substitutes.

## 4. Separate component windows and recovery

R29-3/R29-4/R29-5: installed component versions, mixed state, unaffected activity, interruption and recovery need readable application/consumer views. Actual SQL/native observations are linked in the test record; they do not supply missing app-window captures.

## 5. Manual/gallery and presentation inspection

R29-5/R29-6: actual mode switching, chapter retention, thumbnail/previous/next/full-size gallery navigation and rendered final slide inspection remain required. Empty gallery controls are disabled and cannot establish navigation across captured evidence.

## Continuation and gallery preparation

The same-chat retry archives the preceding incomplete attempt and current request immediately. Fresh Chrome and built-in browser calls still report host unavailable. Target829003 passes a fresh read-only preservation check; no greeting is resubmitted.

The offline gallery now implements grouped thumbnail selection, previous/next navigation, direct capture links, full-resolution access and associated requirement/evidence captions. Its real-capture registry `captures.json` remains empty; static HTML/JavaScript checks do not qualify image-navigation acceptance. Add only actual reviewed captures with id, filename, scenario, caption, observed result, requirement IDs, capture time and labeled relative evidence links, then run `build_gallery.py` from the sprint folder or root path. The builder checks real image/evidence existence and embeds local data without fetch/server dependencies. It does not generate application images. Native slide renders belong in the chat/presentation records, not this application evidence gallery.
