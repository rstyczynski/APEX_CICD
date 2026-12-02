# E.22 failures and recovery

## Expected test-first red

The new version and manifest functions initially failed because their implementation files did not exist. [Initial red](test_run_initial_red.log) preserves both failures. The specified implementation then passed A2. This was an intentional test-first state, not a flaky runtime failure.

## Sandbox write/history access

Initial .agents adapter writes returned Operation not permitted. Approved escalation performed the required bounded local adapter writes, after which all policy tests pass. Initial native history read could not initialize SQLite state under the sandbox. Approved local-state access succeeded through the same read-only app-server API; both snapshots retain truthful method/coverage. No canonical submodule files changed.

## UI access and framing

Browser integration returned The browser access host is unavailable. Native Chrome access recovered the live workflow/document views and direct window screenshots. Terminal selection returned Computer Use is not allowed to use the app com.apple.Terminal for safety reasons. No bypass or mock terminal screen was used. Exact CLI runs remain in logs and readable tool history. This capture gap is explicitly permitted to be recorded by the user instructions.

The first report captures showed only part of the two-version document. Later captures explicitly identify which heading/digest remains above or below the viewport. Only crops with sufficient relevant text are reused on slides. The original framing attempts remain indexed, without claiming their unseen content was visible. The minus key name initially failed with keyNotFound; the documented-style minus keysym worked. No product defect or saved-data loss resulted.

## Rehearsal install invocation

The first complete walkthrough attempt failed at npm ci --prefix on the disposable candidate directory with EUSAGE: Missing candidate@0.2.1 from lock file. The unchanged package/lock were inspected and remain consistent. Running npm ci from the clone working directory succeeded with all 10 dependencies installed. The maintained walkthrough uses that supported invocation and a disposable download cache. The first log remains historical; the corrected guarded rehearsal must complete before handover. This is an observed invocation difference on npm11.17.0, not a proven package-lock defect or native test failure.
