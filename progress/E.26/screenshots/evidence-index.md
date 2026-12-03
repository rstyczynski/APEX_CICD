# E.26 screenshot evidence index

Actual Chrome viewport/content captures while inspecting the fresh E.26 native logs, followed by actual PowerPoint slide-content captures in execution order. These are log-inspection screenshots taken after command execution, not live CLI or application-deployment captures. Native Terminal capture was denied by the computer-use tool. Browser chrome and unrelated tabs are cropped away. No mock application UI is used. No combined deployment occurred.

[Gallery](index.html), [requirements](../requirements-evidence.md), [native result record](../sprint_E.26_tests.md).

## 1. Combined verification in APEXlang mode

[01-combined-apexlang-verification.png](01-combined-apexlang-verification.png) — Fresh native output reports one error: ApexChangelogFilesValid, f812103/ missing. Source/staged APEXlang payloads match.

Requirements R1/R2/R6. [Exact execution record](../tests/combined-apexlang-verify.log). Captured during actual log inspection after execution or actual native presentation review, as described above.

## 2. Combined verification in Classic mode

[02-combined-classic-verification.png](02-combined-classic-verification.png) — After the native mode change, verification still reports one error: missing e24-qualify.sql.

Requirements R1/R2/R6. [Exact execution record](../tests/combined-classic-verify.log). Captured during actual log inspection after execution or actual native presentation review, as described above.

## 3. Native restage warns to remove Classic content

[03-native-restage-warning.png](03-native-restage-warning.png) — Native stage completes with a legacy-source/stage removal warning, and subsequent verification still reports one error.

Requirements R1/R2/R6. [Exact execution record](../tests/restage-apexlang.log). Captured during actual log inspection after execution or actual native presentation review, as described above.

## 4. Native PowerPoint diagnostic-slide review (revision2)

[04-powerpoint-slide-9.png](04-powerpoint-slide-9.png) — The then-current 16-slide revision2 opens in PowerPoint. Slide 9 retains a readable native-error detail and honest unresolved-result caption.

Requirements P9/presentation review. [Exact execution record](../tests/presentation-review.json). Captured during actual log inspection after execution or actual native presentation review, as described above.

## 5. Native PowerPoint closing-slide review (revision2)

[05-powerpoint-slide-16.png](05-powerpoint-slide-16.png) — Revision2 closing slide16 records the Product Owner decision to retain the exact criterion and states that the tested composition remains unaccepted.

Requirements P9/presentation review. [Exact execution record](../tests/presentation-review.json). Captured during actual log inspection after execution or actual native presentation review, as described above.

## 6. Historical native PowerPoint recovery-slide review (revision3)

[06-powerpoint-slide-13-revision-3.png](06-powerpoint-slide-13-revision-3.png) — Revision3 has18 slides. Slide13 records the additional SQL output-mode experiments and their failed outcomes.

Requirements P9/presentation review. [Exact execution record](../tests/presentation-review.json). Captured during actual log inspection after execution or actual native presentation review, as described above.

## 7. Historical native PowerPoint closing-slide review (revision3)

[07-powerpoint-slide-18-revision-3.png](07-powerpoint-slide-18-revision-3.png) — Revision3 closing slide18 retains the exact criterion and unresolved acceptance boundary.

Requirements P9/presentation review. [Exact execution record](../tests/presentation-review.json). Captured during actual log inspection after execution or actual native presentation review, as described above.

## 8. Accepted unsupported-outcome review (revision5)

[08-powerpoint-slide-16-accepted-closure.png](08-powerpoint-slide-16-accepted-closure.png) — Current slide16 records PBI-104 and E.26 Done by explicit Product Owner acceptance, with native qualification limits retained.

Requirements P9/presentation review. [Exact execution record](../sprint_E.26_closure.md). Captured during actual log inspection after execution or actual native presentation review, as described above.

## 9. Accepted sprint closing review (revision5)

[09-powerpoint-slide-18-accepted-closure.png](09-powerpoint-slide-18-accepted-closure.png) — Current closing slide18 records the accepted unsupported answer and unavailable mixed capability.

Requirements P9/presentation review. [Exact execution record](../sprint_E.26_closure.md). Captured during actual log inspection after execution or actual native presentation review, as described above.
