## Version history

### 4.0.1 · Updated 2026-12-11 23:32 UTC+01:00

1. Allocate a separate training schema, APEX app, saved connection, and deployment mapping for each fresh run. The new receiver tag keeps the existing native baseline and SQLcl build. [BUG-189](../../BUGS.md#bug-189--e30-fresh-runs-compete-for-one-training-schema)

### 4.0.0 · Updated 2026-12-11 22:50 UTC+01:00

1. Make E.30 terminal-only. Remove the editor walkthrough, mode selector and E.30 VS Code link from the training index. Keep the existing terminal workflow and pinned SQLcl build.

### 3.1.0 · Updated 2026-12-11 21:04 UTC+01:00

1. Replayed E.30 in Oracle SQL Developer for VS Code 25.4.1 and added the actual extension, connection, PROJECT and SQL Worksheet captures to the VS Code walkthrough.
2. Used the extension’s connected SQLcl panel for the baseline, stage, verify, freeze, ZIP and deployment steps. Used SQL Worksheet for the greeting query, policy override and boundary verification.
3. Published the v4 receiver tag on SQLcl 25.4.2 and passed the hosted receiving check against the partner change. [Qualification](tests/sqlcl-25.4.2-qualification.md)

### 3.0.0 · Updated 2026-12-11 20:24 UTC+01:00

1. Moved new E.30 exercises to the v4 receiver baseline and SQLcl 25.4.2.0 build 25.4.2.37.1654. The learner and the receiving workflow use the build bundled with Oracle SQL Developer for VS Code 25.4.1. [Native qualification](tests/sqlcl-25.4.2-qualification.md)

### 2.5.0 · Updated 2026-12-11 19:45 UTC+01:00

1. Rebuilt the VS Code route around a temporary Dark Modern profile, built-in Git and Source Control Graph. Added captures of the receiver clone, baseline, partner diff, branch creation, cherry-pick and source attribution.
2. Added the actual feature, release, main and return PR views in the VS Code integrated browser, alongside instructions for reviewing and merging each PR.
3. Illustrated native setup, baseline deployment, stage and verify, the frozen changelog and ZIP, main tag checkout, deployment, return ancestry and cleanup in the VS Code window. [VS Code replay](tests/vscode-release-rehearsal.md)

### 2.4.3 · Updated 2026-12-11 18:58 UTC+01:00

1. After the release-to-main PR merges, fetch practice main and create the tag with Git. Resume at checkout if the tag already exists. [BUG-185](../../BUGS.md#bug-185--e30-tagging-repeats-the-release-to-main-review)
2. Compare the ZIP with the reviewed checksum directly before native deployment.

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
