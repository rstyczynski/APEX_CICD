# Actual native Chrome authentication observations

Source: PBI-129 Test, PLAN E.29 and the current requirement checklist require the actual page before/after, updated-control submission and exact persisted browser text. On this sixteenth continuation the Product Owner explicitly says Chrome needs no special isolation setup. Native `cua.getApp('com.google.Chrome')` succeeds at a blank training tab. Normal native address-bar navigation reaches prepared app829004's real login. The browser connector remains a separate earlier failure; it is no longer the sole current access condition.

## Actual sequence and boundaries

Captured the credential-free login window before entry. Used the existing LAB_USER credential through the approved read-only prepared-host exception, without printing its value or copying the record. Actual Sign In reaches **The password for this account must be changed.** The new/current/confirmation fields on that screen are empty. Captured this recovery state. No password change or account-policy modification was performed.

Checked the native Oracle workspace-user metadata read-only: both LAB_USER and existing Builder DEV_C are present in E1_DEV_C and unlocked. LAB_USER is neither administrator nor developer; DEV_C is the existing administrator/developer. A fresh app9999/session0 sign-in with the existing authorized DEV_C credential also reaches the mandatory password-change screen. No new account, grant, password reset, expiry-flag change or authentication substitute is introduced. This alternative does not establish that another account can presently enter the app. No cause such as expiry versus first-use is inferred from the message alone.

The requested page itself has not yet been observed after authentication, and no browser greeting has been submitted. Baseline829004's receiving page ZIP remains unapplied, preserving the required before state. Qualified829003's prior migration qualification is untouched. The changed browser availability is recorded separately from successful authentication.

## Capture provenance and readability

Both captures use native Chrome's application-window screenshot API with output suppressed while staging. Login is cropped from2562x1898 at(760,600,1800,1540) to1040x940, retaining the complete login card. The password-change recovery view is cropped at(600,240,2562,900) to1962x660, retaining the title, exact warning, synthetic user name, empty password fields and action. Browser address/session details are excluded from the retained images. Raw staged window captures/previews are temporary and are not gallery assets. Gallery/deck use only the inspected viewport crops. Captures record this actual continuation, not an earlier qualifying deployment.

## Required continuation

A password change is a user-operated security step under the computer-use policy. The agent must not enter a new credential, change it through SQL, clear the mandatory flag or create a substitute account to bypass this gate. Existing native controls expose no documented takeover API; no fabricated takeover call is claimed. After independent gallery/manual work is complete, leave the intended user's real password-change screen ready and ask the user to complete it directly without sending credentials to chat. Resume the actual before capture, native page deployment and exact browser greeting only after access is restored.

## Current read-only state on the twentieth continuation

The latest explicit continuation returns control for a bounded read-only application check; it is not treated as proof that the password was changed. After reloading the documented CUA interface, native Chrome getAXState with output suppressed still observes the actual warning **The password for this account must be changed**, the **Change Password** heading, current/new/confirmation labels and **Apply Changes**. Only those relevant nonsecret labels are returned; session-bearing address details and secure field values are not emitted. No click, form input, credential change or target mutation occurs. This freshly establishes that authenticated Home remains unavailable behind the actual gate. The existing recovery screenshot remains dated as its original capture; it is not relabeled as this new observation. The native activity is closed, and the user must again complete the credential entry, confirmation and submission directly. No documented takeover API is exposed and no fictional takeover call is claimed.
