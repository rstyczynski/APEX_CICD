# E.25 screenshot evidence index

Actual native Chrome application-window captures, cropped to viewport/content to remove browser chrome and transient session tokens. Captures document observed UI only; linked native/Oracle checks establish function. Source metadata and exact chronology are in the chat tool timeline. [Gallery](index.html), [requirements](../requirements-evidence.md), [story selection](../story-selection.md).

## 1. Connection failure

[e25-00-connection-error.png](e25-00-connection-error.png) — Owned ORDS clone initially returns HTTP 571. Native log identifies a missing wallet password secret.
Requirement/story: S5 / R102. [Execution/functional record](../tests/ords-private-wallet-repair.log).

## 2. Recovered application login

[e25-01-recovered-login.png](e25-01-recovered-login.png) — Native secret setup repairs the owned pool and the real application login renders. No credentials entered in this capture.
Requirement/story: S5 / R102. [Execution/functional record](../tests/ords-private-wallet-repair.log).

## 3. Baseline authenticated form

[e25-02-baseline-form.png](e25-02-baseline-form.png) — E24_USER reaches the owned E25PDB greeting form before replay deployment. E24 names identify the reused fixture.
Requirement/story: S2 / R102. [Execution/functional record](../tests/owned-pdb-clone.log).

## 4. Private developer login

[e25-03-builder-login.png](e25-03-builder-login.png) — Actual App Builder workspace sign-in starting state for the owned clone. No credential values captured.
Requirement/story: S1/S5 / R102. [Execution/functional record](../tests/builder-user-provision.log).

## 5. Same logical application

[e25-04-builder-application.png](e25-04-builder-application.png) — App Builder lists application 812103 and its existing pages in E24_TARGET_APP on the isolated E.25 endpoint.
Requirement/story: R99/R100. [Execution/functional record](../mixed-staging-result.md).

## 6. Classic author starting state

[e25-05-builder-start.png](e25-05-builder-start.png) — Page Designer shows the baseline Secure greetings title before the classic Hello contribution.
Requirement/story: R99 / S1. [Execution/functional record](../tests/mixed-classic-export.log).

## 7. Classic Hello title edit

[e25-06-builder-title-edit.png](e25-06-builder-title-edit.png) — The developer changes the title to E25 Hello classic contribution. The field clips its final characters visually; native captured source retains the exact full value.
Requirement/story: R99 / S1. [Execution/functional record](../tests/mixed-native-limitation.json).

## 8. Classic edit saved

[e25-07-builder-saved.png](e25-07-builder-saved.png) — Native Changes saved notification and edited title. Subsequent classic PROJECT capture and independent stage/verify retain this contribution.
Requirement/story: R99 / S1. [Execution/functional record](../tests/mixed-classic-stage-verify.log).
