# E.23 screenshot evidence index

Captures preserve actual UI observations. Original window captures remain available beside the focused crops. Crops remove unrelated browser tabs and enlarge relevant evidence. No mock application UI is used.

[Offline gallery](index.html) · [Research](../../../docs/apexlang-investigation.md) · [Functional/review record](../sprint_E.23_tests.md)

## Execution sequence

### 1. Oracle documents native PROJECT support

Action: Opened SQLcl 26.2 release notes in native Chrome. Observed: The New Features section explicitly announces APEXlang applications in SQLcl Projects. This verifies published support, not project qualification. Requirement: PBI-096 / R1 / R3. [Full image](01-oracle-project-support.png); [review record](../sprint_E.23_tests.md).

### 2. Inspect the static-file export fix

Action: Opened the changelog and clicked the 26.2.2 anchor. Observed: The Issues Fixed section identifies corrupted static files in PROJECT APEXlang export. No defect was reproduced locally. Requirement: PBI-096 / R1 / R4. [Full image](02-static-file-fix.png); [review record](../sprint_E.23_tests.md).

### 3. Open the delivered investigation

Action: Opened research.html directly from the checkout in Chrome. Observed: The actual report shows the date, requirement authority, source links and bounded recommendation. Requirement: PBI-096 / R4 / R5. [Full image](03-research-start.png); [review record](../sprint_E.23_tests.md).

### 4. Navigate the use-case assessment

Action: Clicked Use cases in the local report navigation. Observed: The actor and use-case mapping is visible. Initial anchor alignment hid its section heading, corrected and recaptured during review. Requirement: PBI-096 / R2 / R5. [Full image](04-use-case-navigation-final.png); [review record](../sprint_E.23_tests.md).

### 5. Navigate native lifecycle ownership

Action: Clicked Lifecycle in the delivered report. Observed: Native responsibilities and configuration/compilation gaps are visible. Anchor heading alignment is corrected in the final view. Requirement: PBI-096 / R3 / R5. [Full image](05-lifecycle-navigation-final.png); [review record](../sprint_E.23_tests.md).

### 6. Inspect unresolved qualification questions

Action: Clicked Questions in the delivered report. Observed: Q1–Q6 separate unresolved configuration, packaging, fidelity, identity, collaboration and measurement needs. No runtime result is implied. Requirement: PBI-096 / R4 / R5. [Full image](06-qualification-questions-final.png); [review record](../sprint_E.23_tests.md).

### 7. Read the bounded recommendation

Action: Clicked Recommendation after reviewing lifecycle and use-case findings. Observed: The report recommends a separate qualification experiment and retains adoption and product acceptance decisions. Requirement: PBI-096 / R4 / R5. [Full image](07-recommendation.png); [review record](../sprint_E.23_tests.md).

### 8. Verify gallery navigation

Action: Opened the offline gallery, selected capture 1, clicked Next then Previous and opened the full-resolution image. Observed: Browser state confirmed capture-1, capture-2, return to capture-1 and the actual PNG, then returned to the overview. This capture records the six-image gallery before adding the last two observations. Requirement: R5 / screenshot gallery. [Full image](08-gallery-navigation.png); [review record](../sprint_E.23_tests.md).
