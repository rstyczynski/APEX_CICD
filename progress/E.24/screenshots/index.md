# E.24 screenshot evidence

[Offline gallery](index.html) · [Requirements](../requirements-evidence.md#mandatory-acceptance) · [Test record](../sprint_E.24_tests.md)

Actual native Chrome application-window captures were cropped to the application viewport, removing tabs/address/bookmarks. Original window buffers remain temporary outside checkout. Captures are chronological and preserve actual input/results. No generated or recreated UI is used. Baseline captures precede APEXlang reconstruction and do not prove its success.

## 1. Baseline sign-in

[Capture](01-login.png) · [Execution record](../tests/native-baseline-import.log) · [R98-1 / runtime baseline](../requirements-evidence.md#mandatory-acceptance)

The imported historical E.6 application presents its real login page in isolated E24PDB. No credentials are visible.

## 2. Authenticated baseline

[Capture](02-baseline-home.png) · [Execution record](../tests/native-application-permissions.log) · [R98-1 / runtime baseline](../requirements-evidence.md#mandatory-acceptance)

E24_USER signs in and reaches country, request-key and greeting-text controls. This is the pre-round-trip baseline.

## 3. Baseline request input

[Capture](03-baseline-input.png) · [Execution record](../tests/native-baseline-runtime-check.log) · [R98-1 / runtime baseline](../requirements-evidence.md#mandatory-acceptance)

Operator enters PL, request key E24-BASELINE-UI and text APEXlang baseline before submission.

## 4. Baseline successful submission

[Capture](04-baseline-success.png) · [Execution record](../tests/native-baseline-runtime-check.log) · [R98-1 / runtime baseline](../requirements-evidence.md#mandatory-acceptance)

The actual application reports Greeting request saved. Oracle assertions separately verify Hello APEXlang baseline and exactly one request/audit pair.

## 5. Duplicate request refused

[Capture](05-baseline-duplicate.png) · [Execution record](../tests/native-baseline-runtime-check.log) · [R98-1 / runtime baseline](../requirements-evidence.md#mandatory-acceptance)

Submitting the same request again produces ORA-20403. The database retains exactly one matching request/audit pair. Change the request key before retrying.

## 6. Reconstructed target login

[Capture](06-target-login.png) · [Execution record](../tests/native-browser-database-check.log) · [R98-1 / runtime baseline](../requirements-evidence.md#mandatory-acceptance)

Native mapped reconstruction presents the real login page.

## 7. Reconstructed target authenticated

[Capture](07-target-home.png) · [Execution record](../tests/native-browser-database-check.log) · [R98-1 / runtime baseline](../requirements-evidence.md#mandatory-acceptance)

E24_USER reaches the reconstructed native form.

## 8. Reconstructed request input

[Capture](08-target-input.png) · [Execution record](../tests/native-browser-database-check.log) · [R98-1 / runtime baseline](../requirements-evidence.md#mandatory-acceptance)

PL / E24-ROUNDTRIP-UI-01 / APEXlang reconstructed UI entered before submit.

## 9. Reconstructed successful request

[Capture](09-target-success.png) · [Execution record](../tests/native-browser-database-check.log) · [R98-1 / runtime baseline](../requirements-evidence.md#mandatory-acceptance)

Visible Greeting request saved; separate SQL proves exactly one matching pair.

## 10. Reconstructed duplicate refused

[Capture](10-target-duplicate.png) · [Execution record](../tests/native-browser-database-check.log) · [R98-1 / runtime baseline](../requirements-evidence.md#mandatory-acceptance)

Second submit visibly reports ORA-20403; SQL verifies no duplicate pair.

## 11. Country-denial input

[Capture](11-target-denied-input.png) · [Execution record](../tests/native-browser-database-check.log) · [R98-1 / runtime baseline](../requirements-evidence.md#mandatory-acceptance)

DE and a distinct denied request key entered before submit.

## 12. Reconstructed country denial

[Capture](12-target-denied.png) · [Execution record](../tests/native-browser-database-check.log) · [R98-1 / runtime baseline](../requirements-evidence.md#mandatory-acceptance)

Visible ORA-20402; SQL verifies zero request/audit rows for denied key.

## Capture limitations

Direct native Terminal access is denied by Computer Use policy, so CLI interactions retain exact logs without recreated terminal images. The browser connector host was unavailable, but native Chrome access works and is used for real application interactions. Screenshot-only observations never replace Oracle functional checks.
