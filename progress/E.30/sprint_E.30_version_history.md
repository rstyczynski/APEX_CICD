## Version history

### 2.4.3 · Updated 2026-12-11 15:26 UTC+01:00

1. Normal setup from a fresh receiver automatically replaces an occupied E.30 target in the single-user Podman lab and recreates its SQLcl connection.
2. Keep the partner cherry-pick and the receiving team’s five-character World-name rule as separate semantic commits. Fast-forward both commits into develop. The first PR promotes them to release, where SQLcl builds the ZIP.
3. Confirm the released limit in APEX. The boundary SQL remains available for maintainer regression tests.
4. End the lab after the release PR merges, the ZIP is deployed, and the app passes the World entries test.

### 2.4.2 · Updated 2026-12-11 15:16 UTC+01:00

1. Explain how to resume the owning exercise after ORA-20401 or an unknown SQLcl connection. Stop the baseline step before download when the current exercise has no recorded target.

### 2.4.1 · Updated 2026-12-11 15:13 UTC+01:00

1. Added a protected-main note at the release promotion step. A PR merge is the only way to update main after initial branch creation.

### 2.4.0 · Updated 2026-12-11 15:05 UTC+01:00

1. Build, freeze and package on the practice release branch. The release-to-main PR reviews the generated files and ZIP checksum. Tag the approved main commit and deploy the same ZIP.
2. Require a pull request and the native receiving check to update main.

### 2.3.2 · Updated 2026-12-11 14:40 UTC+01:00

1. Local Podman provisioning and cleanup use the SYS credential in the latest dated database installation state file. A separately managed PDB keeps its hidden operator prompt.

### 2.3.1 · Updated 2026-12-11 14:37 UTC+01:00

1. Show how to find the running Podman lab’s SYS password file from a new terminal, including labs rebuilt into timestamped state directories. Use the same hidden provisioning prompt as E.29. [BUG-180](../../BUGS.md#bug-180--e30-sys-password-lookup-misses-rebuilt-labs)

### 2.3.0 · Updated 2026-12-11 13:15 UTC+01:00

1. Start E.30 in a new Bash terminal. Clone the receiver, create the E.30 app and install the same 1.1.4 baseline used in E.29 without a previous exercise directory or shell session. [FR-25](../../docs/srs.md#fr-25--start-each-foundation-lesson-in-a-new-terminal)

### 2.2.1 · Updated 2026-12-11 12:37 UTC+01:00

1. Put the complete verification SQL in its Chapter 4 Bash block. Chapter 2 now starts with the receiver clone. [BUG-179](../../BUGS.md#bug-179--e30-requires-a-separate-checkout-for-one-sql-file)
2. Kept copy confirmation and the code-block header from overlapping.

### 2.2.0 · Updated 2026-12-11 11:47 UTC+01:00

1. Moved length validation to **World entries**. Native release 1.3.1 uses the World entries guard when creating or renaming an entry.
2. Added an APEX demonstration in which a temporary five-character limit accepts `World` and refuses `World!`. The verification SQL also checks the default 80-character boundary and a refused rename. [BUG-178](../../BUGS.md#bug-178--e30-demonstrated-name-validation-after-the-entry-was-saved) · [Verification](tests/world-entry-validation.md)

### 2.1.4 · Updated 2026-12-11 11:25 UTC+01:00

1. Reused the E.29 Bash block for the prepared Mac’s saved `LAB_USER` password at the post-deployment greeting check. [BUG-177](../../BUGS.md#bug-177--e30-greeting-check-omits-the-prepared-lab-password-command)

### 2.1.3 · Updated 2026-12-11 11:20 UTC+01:00

1. Match the practice main commit to its merged release-to-main PR so an older PR record cannot block packaging. Point learners to the promotion step when main is still at its baseline. [BUG-176](../../BUGS.md#bug-176--e30-packaging-assumes-one-merged-promotion-pr-per-branch-pair) · [Verification](tests/packaging-resume.md#matching-the-current-main-commit)

### 2.1.2 · Updated 2026-12-11 11:03 UTC+01:00

1. Combined tag recovery and ZIP generation in one step. The block finds the merged release-to-main PR, checks its commit, and creates the local tag if needed. [Replay verification](tests/packaging-resume.md)

### 2.1.1 · Updated 2026-12-11 10:31 UTC+01:00

1. Preserved the original clone, fetch and branch-setup addresses for bookmarks and copied links.

### 2.1.0 · Updated 2026-12-11 10:22 UTC+01:00

1. Filled in the E.30 receiver and partner repositories, the source PR, and the fixed refs for the change and verification SQL.
2. Adopted E.29’s run-specific branches for the four E.30 PRs. Each learner starts at the same baseline and builds the ZIP from their own promoted main commit. [Replay verification](tests/known-repositories-replay.md)

### 2.0.0 · Updated 2026-12-11 00:10 UTC+01:00

1. Replaced the patch, minor, and migration itinerary with one partner change through a receiving feature PR and the develop, release, and main promotions.
2. Reused the E.29 1.1.4 baseline, tool checks, app, and cleanup. Added a 1.3.0 native package and a rolled-back SQL check for the 80/81-character boundary.
3. Kept the branching diagram and prior execution evidence, and refreshed the shared edition, mode links, copy controls, and footer to follow E.29.
4. Added the protected hosted replay, the downloadable release, and new VS Code captures from source inspection through release return and cleanup. [Verification](tests/name-limit-replay.md)

### 1.0.0 · Updated 2026-12-09 11:55 UTC+01:00

1. Linked both modes to the shared Foundation desktop and Podman prerequisites.
2. Added a shared read-only lab readiness check before authoring, deployment or migration provisioning.
