# Code startup investigation — 13 December 2026

The PO requested investigation of why Code does not start. This is a recovery investigation, not acceptance of the missing integrated-terminal journeys.

## Observations and bounded diagnosis

* Installed application: `/Applications/Visual Studio Code.app`, version1.150.0. Its actual executable is `Contents/MacOS/Code`; an earlier diagnostic assumption of `MacOS/Electron` was incorrect.
* The surviving main PID57981 started at14:58:19 local time with the sprint-owned `/private/tmp/e32-vscode-profile` and `/private/tmp/e32-vscode-extensions`. Before the latest Finder reopen, no Code renderer existed. Code was already running, without a renderer hosting an editor window; failure to start the process was not established.
* Current main.log records normal startup, successful update checks and the former extension host PID57990 exiting with code0 at16:56:14. No current fatal startup error or new crash report was found. Old normal-profile extension/network errors are not established causes for the isolated process.
* A three-second native `/usr/bin/sample 57981` diagnostic showed the main thread waiting in the normal macOS application event loop. This does not establish a deadlock or prove all app behavior healthy. Raw diagnostic remains outside versioned evidence because it contains unnecessary machine detail.
* The isolated profile Backups contained no files/nonempty backup payloads. No user process was killed, profile deleted, settings reset or application reinstalled. These checks do not prove all possible unsaved state absent.
* Native Finder accessibility returned successfully. Dock attachment failed with timeoutReached; Dock has no ordinary editor window, so that failure does not establish a system-wide accessibility outage. Code attachment by bundle ID and application path still timed out.

## Recovery action and result

Supported CUA Finder actions: select official application using Go to Folder (`super+shift+g`, existing exact app path, Return), then `super+o`. The Finder state read returned unchanged Applications selection. A subsequent scoped process check found new Code renderer PID10035, extension host10037 and supporting processes under the same main PID57981. The new `window2/renderer.log` starts17:12:30 local time, records local extension-host startup, agent-host protocol initialization and workbench activity. At17:13 the renderer was sleeping with1.2%CPU and the main process0.0%CPU. The log also contains nonfatal MCP receipt policy-context-unavailable errors; causation of the attachment timeout is not established.

This confirms the reopen request created a fresh editor renderer without a restart or reinstall. It does not prove a visibly responsive editor: CUA attachment still timed out after reopening, so no window screenshot, terminal interaction or UI acceptance pass is claimed. The PO was asked whether the window is visible/responsive. Underlying reason the earlier window disappeared, and the remaining Code-specific automation attachment failure, remain unresolved.

## Reproduction and evidence

Exact successful read-only diagnostics include `ps -axo pid=,ppid=,comm= | rg 'Visual Studio Code|Code Helper'`, `ps -p 57981,10035 -o pid=,state=,%cpu=,etime=,comm=`, and inspection of `/private/tmp/e32-vscode-profile/logs/20261213T145819/main.log` and `window2/renderer.log`. Full accessible call/response chronology is preserved in the [chat archive](../chat/index.md), with explicit whole-result privacy omissions for unreviewed native windows. No unrelated Finder/sidebar or personal browser capture is used as evidence.

The [remaining acceptance audit](../sprint_E.32_acceptance_remaining.md) remains in force. Supported usable editor control is still needed for terminal_standard, terminal_compatible and refusal_recovery. The clean macOS learner desktop is a separate unmet environment prerequisite. The existing functional tests/browser observations cannot replace either.

## Confirmed recovery

After the initial post-reopen attachment timeouts, the next supported `cua.getApp('com.microsoft.VSCode')` returned the actual Welcome window successfully in0.5324 seconds. The PO independently confirmed “Yes, visible and responsive.” The manager opened Code's integrated Bash terminal with `ctrl+shift+grave`, maximized it and executed `printf 'E32_CODE_RECOVERY_OK\\n'`; the expected marker and returned prompt were visibly present. [Capture13](../screenshots/13-code-recovered-terminal.png) records this state. No reinstall, process termination or profile reset was needed.

The observed failure state was a live main process without an editor renderer. A Finder Open request created a new renderer, and attachment later recovered. This is a verified recovery sequence; the cause of the earlier window disappearance or transient post-reopen attachment delay is still unknown. Earlier paragraphs describe the diagnostic stages, not the current access state. Supported Code control is now restored; the sprint's real UI checks resume independently of the remaining clean-desktop prerequisite.
