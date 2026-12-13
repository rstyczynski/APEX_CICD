# E.32 source input provenance

The active PLAN carried two legacy bug links that did not resolve in the isolated/main bug register. These are verbatim prose excerpts (relative link destinations adjusted for this evidence directory) read from the original Product Owner working checkout /Users/rstyczynski/projects/APEX_CICD/BUGS.md on 13 December 2026, SHA256 e5e30f8dbbb115d3a83d29e814550b10ac5a94cb6323f97099430efefbc87b49. That dirty checkout contains duplicate legacy identifiers; main has a different BUG-186. This bounded snapshot preserves the actual assigned tool-cache/working-directory inputs without renumbering or rewriting prior sprint defects. Historical proposed fixes below are provenance, not the current E.32 learner configuration policy; E.32 uses private home selections.

## BUG-186 — E.30 assumes the default tool cache exists in the Bash terminal

- **Originating sprint** [E.30](../../PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Item** PBI-130, CLI and VS Code tool setup
- **Severity** high
- **Status** fixed locally
- **Discovered** 2026-12-11, learner replay
- **Symptom and cause.** The macOS setup assumed that the pinned clients lived under `~/apex-cicd-training-progress`. On the prepared host the files live under `~/projects/APEX_CICD`. The integrated Bash session reported a wrong Java build, missing SQLcl and a mismatched `JAVA_HOME`.
- **Fix.** Check both candidate caches for executable clients before setting `JAVA_HOME` and `PATH`. Keep the override for custom tool installations. E.30 changelog (original working-checkout reference: `progress/E.30/sprint_E.30_version_history.md#version-history`; not supplied by the isolated baseline)
- **Verification.** Replayed the corrected block and `check-tools.sh` from Bash with a fresh environment and with the stale default paths. Replay and publication status (original working-checkout reference: `progress/E.30/tests/self-contained-baseline-replay.md`; not supplied by the isolated baseline)

## BUG-187 — E.30 local setup assumes Bash starts in the source checkout

- **Originating sprint** [E.30](../../PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases)
- **Item** PBI-130, local preview in CLI and VS Code modes
- **Severity** high
- **Status** fixed locally
- **Discovered** 2026-12-11, learner replay
- **Symptom and cause.** A learner who pastes Step 2 into a new Bash session at `~` gets `No such file or directory`. The relative path assumes a checkout is already the current directory.
- **Fix.** Prompt for the existing source checkout, resolve its Git root and change into that directory before sourcing the local helper. E.30 changelog (original working-checkout reference: `progress/E.30/sprint_E.30_version_history.md#version-history`; not supplied by the isolated baseline)
- **Verification.** Replay from the home directory (original working-checkout reference: `progress/E.30/tests/self-contained-baseline-replay.md#step-2-from-the-home-directory`; not supplied by the isolated baseline)
