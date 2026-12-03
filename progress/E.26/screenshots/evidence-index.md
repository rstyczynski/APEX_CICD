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

## 4. Native PowerPoint diagnostic-slide review

[04-powerpoint-slide-9.png](04-powerpoint-slide-9.png) — The actual final deck opens in PowerPoint. Slide 9 retains a readable native-error detail and honest unresolved-result caption.

Requirements P9/presentation review. [Exact execution record](../tests/presentation-review.json). Captured during actual log inspection after execution or actual native presentation review, as described above.

## 5. Native PowerPoint closing-slide review

[05-powerpoint-slide-16.png](05-powerpoint-slide-16.png) — The final slide records the Product Owner decision to retain the exact criterion and states that the tested composition remains unaccepted.

Requirements P9/presentation review. [Exact execution record](../tests/presentation-review.json). Captured during actual log inspection after execution or actual native presentation review, as described above.
