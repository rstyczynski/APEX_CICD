# E.28 handover

## Delivered increment

PBI-131's two receiving paths execute through real GitHub PRs targeting main, with native Oracle checks and receiving review. Forward merged at 6e5e7df1081daec31c39366f269b23051a4ab051 after actual same-PR refusal/recovery. Reverse merged at 0dc0cacedfc8e866f3137202046385497d8f244b, selecting the three dependencies and excluding diagnostics. The subsequent 2.x source-development main is 9971d53829dc527239db8087344ea24dde02a0cc. [Transfer identities](tests/transfers.json), [requirements](sprint_E.28_requirements_evidence.md) and [test results](sprint_E.28_tests.md) provide acceptance evidence.

## Materials

Use the [single switchable manual](sprint_E.28_user_manual.html?mode=cli), [Markdown walkthrough](sprint_E.28_increment_demo.md), [matching presentation](sprint_E.28_increment_demo.pptx), [offline screenshot gallery](screenshots/index.html), [publication record](sprint_E.28_publication.md), [documentation audit](sprint_E.28_documentation_audit.md) and [chat archive index](chat/index.html). The gallery supplies execution-order thumbnails, previous/next and full-resolution views with requirement/evidence links. Captures contain actual isolated application windows, with no mock execution evidence.

## Preflight, rehearsal and live actions

During execution the developer opened the actual forward PR diff/checks, observed native required-check refusal and restored candidate, and completed its native merge. The continuation independently verified its merged state. The reverse PR was created from its recorded receiver base, displayed live with exactly three files/commits, reviewed after local/hosted Oracle checks, and merged through the native browser controls. Captures 18–22 record readiness and both merges; 16–17 record the earlier enforced refusal state.

VS Code Git Graph performed actual forward branch creation/checkout and one attributed cherry-pick on a local rehearsal branch, then the complete reverse branch creation/checkout and three ordered attributed picks on rehearsal/name-limit-vscode. Independent Git checks verify both outcomes, unchanged local main and exact selected tree equality. Captures 12–15 and 23–25 preserve the actions. These separate replays do not create extra remote receiving merges.

The final manual's five CLI command blocks replay successfully in fresh disposable exercise clones: [receipt](tests/manual-final-cli-rehearsal.log). The offline manual renders in Chrome, both mode instructions appear, and switching at shared reverse chapter 4 retains that chapter after smooth scrolling was removed. Captures 26–27 preserve the corrected round trip. One old browser tab remained blank; opening the identical local file in a fresh tab rendered it correctly. This was an observed recovery, with no unsupported root-cause claim. Offline gallery Next to capture 25 and Previous to capture 24 were exercised; the image was inspected at gallery size and can open full resolution. Local link checks cover all assets/evidence and anchors.

All 15 final slides were rendered and individually inspected at 1280×720. The reverse graph on slide 13 was reframed after readability review, then inspected again; the final Questions slide and identities were checked. [Finalizer receipt](tests/deck-validation-final-v2.json) covers package, layout, fonts, native bullets and first-party import. There are no native charts or chart workbooks to preserve. Editable commands use Courier, and agenda/section dividers/closing slide remain synchronized with the walkthrough.

## Decision and limits

The developer and documentor responsibilities are performed serially by Codex under the Product Owner's explicit end-to-end YOLO delegation. Technical outcomes and documentation can be self-approved once the final audit and publication checks pass. No independent-person approval, Product Owner attendance, satisfaction, reaction or feedback is invented. No additional human acceptance gate is introduced in YOLO mode. Subsequent user questions remain welcome.

The delivered scope is the Foundation plain SQL teaching simulation. Production SQLcl PROJECT/APEX deployment and the E.29/E.30 journeys remain later work. Accessible conversation snapshots explicitly exclude unavailable/truncated history, internal reasoning and later writer-buffered messages. The archive is not claimed complete.

## Final documentor disposition

All ordered gates, live artifact/receiving observations, offline navigation and final publication checks passed. The [final audit](sprint_E.28_documentation_audit.md#final-acceptance-audit) and [documentation validation](sprint_E.28_documentation.md) support delegated YOLO acceptance. [Closure](sprint_E.28_closure.md) records Done for E.28/PBI-131. The next continuation captures later user feedback and refreshes the archive; no unobserved reaction is recorded.
