
## BUG-180 — E.30 SYS password lookup misses rebuilt labs

- **Item** PBI-130 and FR-25, CLI and VS Code provisioning
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-11, learner replay in a new terminal
- **Symptom and cause.** The lookup assumed the default platform state directory when the earlier shell variable was absent. Podman rebuilds put the active file in a dated state directory.
- **Fix.** Use the explicitly selected state directory when set. In a new shell, discover default and rebuilt locations and ask the learner to select the running lab when more than one file exists. Show only `ORACLE_PASSWORD`.
- **Verification.** Ran the exact rendered Bash block with synthetic files in fresh Bash, including no file, a single rebuild, multiple rebuilds, an explicit override and an empty selection.
