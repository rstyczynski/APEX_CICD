# Transfer and run the Hello/World partner update

**Verified execution: native delivery, separate migration windows and exact browser greeting.** This lesson continues the [E.28 receiving-PR manual](https://rstyczynski.github.io/APEX_CICD/repo_interchange_e28/) and the [E.27/E.27.1 transfer lesson](https://rstyczynski.github.io/APEX_CICD/repo_interchange/). It carries the real project [Hello/World application](../../apex/f810001/install.sql) through a partner page transfer, native receiving release and separate Hello/World migration windows. [PBI-129](../../BACKLOG.md#pbi-129-replay-the-foundation-migration-across-partner-repositories) and [PLAN E.29](../../PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app) own acceptance. [Design](sprint_E.29_design.md) owns implementation choices. [Tests](sprint_E.29_tests.md) and [requirements](sprint_E.29_requirements_evidence.md) distinguish real observations from pending work.

Switch between [CLI](sprint_E.29_user_manual.html?mode=cli) and [VS Code](sprint_E.29_user_manual.html?mode=vscode) at shared checkpoints. Use the [demonstration](sprint_E.29_increment_demo.md), [handover](sprint_E.29_handover.md), [screenshot gallery](screenshots/index.html) and [chat archive](chat/index.html). The gallery contains39 actual captures, including the original/updated Home, one submit/success, exact refreshed greeting and migrated versions/configuration/original history. The [authenticated execution record](tests/browser-acceptance.md) and independent SQL logs qualify the application behavior. The user completed the earlier password change and updated the existing local record; no agent credential change or authentication bypass occurred. The receiving graphical replay is [executed and independently verified](tests/vscode-graphical-replay.md).

The already-qualified829003 migration must remain preserved. Chapters1–8 document its complete original procedure; do not rerun their write-bearing commands on that completed target. The separate real baseline829004 retains the completed controlled browser case.

::: {.cli}

**Current continuation:** use [chapter9 in CLI mode](sprint_E.29_user_manual.html?mode=cli#resume-the-prepared-before-and-after-browser-case).

:::

::: {.vscode}

**Current continuation:** use [chapter9 in VS Code mode](sprint_E.29_user_manual.html?mode=vscode#resume-the-prepared-before-and-after-browser-case).

:::

## 1. Prepare the exact application and toolchain

The receiver is [APEX_CICD_E.29](https://github.com/rstyczynski/APEX_CICD_E.29); the partner is [APEX_CICD_E.29_Foundation_2x](https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x). Both are public synthetic training repositories. Progress stays in APEX_CICD. The E.28 handoff was 1.x main `0dc0cacedfc8e866f3137202046385497d8f244b` and 2.x main `9971d53829dc527239db8087344ea24dde02a0cc`. The new native source derives from the actual root app/schema, rather than relabeling E.28's plain SQL fixture as a deployed APEX app.

This replay uses the prepared Oracle 23.26.3/APEX 24.2 host, Java 21 and qualified SQLcl **25.4.1.0, build 25.4.1.022.0618**. The selected Git state's `.dbtools/project.config.json` must agree with the executing release. Read the actual release/build before every native operation. A newer executable or manually edited version field does not qualify it. [Oracle PROJECT documentation](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.4/sqcug/project.html) defines native export, stage, verify, release, packaging and deployment. Use slashless staging branches because this pinned client has an observed slash-path verification defect.

The original app's E1 release-authority initialization hook and VERIFIER-only restriction were removed only in the isolated copy. The task owns E29_AUTHOR, target E29_QUALIFIED and app 829003 in the existing E1_DEV_C workspace. Earlier installations remain intact. The original app's displayed build label, whole PROJECT artifact version and independently installed component contract versions are separate identities. Inspect the component registry for Hello/World 1.1.0 or 2.0.0.

### Explain the single-invocation helper

`sprint-work/E.29/native.py` performs one visible SQLcl invocation. It verifies the pinned executable and native metadata, reads transient role credentials from the operator-supplied `E29_TRANSIENT_INPUT` outside the checkout, creates a private temporary script/home, connects the selected role, runs the displayed SQL and saves redacted stdout/stderr. Native error diagnostics, nonzero summaries and timeouts refuse acceptance even when SQLcl itself exits zero. It removes its temporary files. It does not sequence a release or replace SQLcl PROJECT. Positional `--sql-argument` values go to SQLcl's native script parameters. The prepared host's transient file is not a new-host provisioning guide or production credential store. GitHub jobs use declared repository secrets and RUNNER_TEMP instead.

Set `E29_TRANSIENT_INPUT` to the operator-provided private task input, and `E29_MAPPING` to the nonsecret native mapping file for the isolated target. Do not copy passwords into commands, screenshots, logs or this repository. A fresh migration replay requires a fresh owned baseline target; the state checks intentionally reject rerunning a completed cutover on the existing migrated target. Preserve the current target for inspection.

::: {.cli}

### Acquire disposable review clones

Run in the APEX_CICD progress checkout. These commands create new scratch clones without resetting a public main or an existing working tree.

```bash
E29_PROGRESS=$(git rev-parse --show-toplevel)
E29_WORK=$(mktemp -d "${TMPDIR:-/tmp}/e29-lesson.XXXXXX")
git clone https://github.com/rstyczynski/APEX_CICD_E.29.git "$E29_WORK/1x"
git clone https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git "$E29_WORK/2x"
code "$E29_WORK/1x"
```

The native invocations below assume you remain at `E29_PROGRESS`; `E29_WORK/1x` and `2x` select the reviewed application checkout. The `code` command and GitHub CLI must be available. Existing task execution used the same repositories in disposable local clones; fresh local review clones do not reproduce database provisioning.

:::

::: {.vscode}

### Open isolated training windows

Use **Git: Clone**, enter the receiving URL, choose a new exercise folder and select **Open in New Window**. Keep the synthetic training repository visible and navigate directly to its folder when a native destination picker opens. The verified receiving replay uses VS Code's built-in **Source Control → Graph**; no extension installation or new sign-in is required. The `code` command is the documented file/folder viewer. The [native execution record](tests/vscode-graphical-replay.md) separates graphical operations from independent read-only Git verification.

![Actual Git Clone URL input; the separate training clone preserves main.](screenshots/vscode-clone-url.png)

![Actual clone completion offers Open in New Window.](screenshots/vscode-clone-completed.png)

:::

**Checkpoint:** source capture and delivery use the selected state's qualified native client. Fetching a partner history changes no target application.

## 2. Select the actual Home-page change

Source 2.x commit `87fca0f` changes the Home title to **Hello/World - partner update** and the submit control from **Create greeting** to **Save partner greeting**. The classic source and readable YAML change together. The underlying Save greeting snapshot PL/SQL process still calls `lab_runtime.record_greeting` and writes the actual immutable Greeting history. Review that process, rather than assuming a button-label change proves persistence.

::: {.cli}

### Replay selection from the recorded receiving main

The sprint PR has already merged. This local replay starts at the historical receiving main baseline `263e004` and creates a separate exercise branch. It does not reset or republish main.

```bash
git -C "$E29_WORK/1x" remote add partner https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git
git -C "$E29_WORK/1x" fetch --no-tags origin tag training/e29/page-base
git -C "$E29_WORK/1x" fetch --no-tags partner main
git -C "$E29_WORK/1x" fetch --no-tags partner tag training/e29/page
git -C "$E29_WORK/1x" switch -c rehearse-page training/e29/page-base
git -C "$E29_WORK/1x" cherry-pick -x training/e29/page
git -C "$E29_WORK/1x" diff training/e29/page-base HEAD -- src
git -C "$E29_WORK/1x" log -1 --format=full
```

:::

::: {.vscode}

### Select and attribute the same source in Source Control Graph

Run **Git: Add Remote**, enter the partner URL and name it **partner**, then run **Git: Fetch From All Remotes**. In Source Control Graph locate historical receiving main `263e004`; use its context menu **Copy Commit Hash** to verify the identity, then **Create Branch** named **rehearse-page-gui**. Filter Graph to partner/main, locate source `87fca0f`, verify its full hash and choose **Cherry Pick**.

The observed native cherry-pick did not add an origin trailer. Run **Git: Commit Staged (Amend)**. In the native COMMIT_EDITMSG editor enter the complete message below, then choose its visible **Commit** control. This amends only the new local rehearsal pick. It is the tested attribution step, rather than an unobserved Record Origin option.

```text
feat: show the partner Home update and Save partner greeting control

(cherry picked from commit 87fca0fc9af49cdb1b736f529183117b80a00724)
```

![Actual native amendment records the complete source trailer before Commit.](screenshots/13-vscode-source-trailer.png)

Filter Graph explicitly to **rehearse-page-gui**; Auto can include incoming origin/main history as well. Expand the new pick and inspect both changed files. Open the readable page comparison against its parent; collapse unchanged regions to see both title and submit-label changes together. Expand the persistence process when reviewing its unchanged behavior. The [independent receipt](tests/vscode-replay-verified.json) verifies the resulting `b2cad6b` source tree equals accepted receiving pick `268088c`, its parent is `263e004`, its full source trailer is present, main is preserved and the working tree is clean. The local branch is retained without publication.

![Actual native Graph shows the rehearsal pick, its two files and receiving baseline lineage.](screenshots/vscode-attributed-replay-lineage.png)

![Actual read-only comparison shows the two Home changes at readable zoom.](screenshots/vscode-replay-page-diff.png)

:::

**Checkpoint:** the real attributed receiving pick is `268088c`. [Receiving PR #1](https://github.com/rstyczynski/APEX_CICD_E.29/pull/1) contains the selected Home change and native receiving delivery corrections. The source trailer and [review receipt](tests/page-pr-reviewed.json) identify the source, base, head and tested candidate. A local replay establishes selection only.

## 3. Review the current candidate and native refusal/recovery

GitHub Actions checks the temporary proposed merge with a fresh Oracle service, pinned SQLcl download/checksum and a real connection for native filter validation. The check tests native source/distribution correspondence and snapshots. Actual APEX deployment, persisted greeting behavior and maintenance traffic have separate local Oracle/browser evidence. Native branch protection requires **receiving-native**, including administrators and an up-to-date candidate. Developer and receiving-maintainer responsibilities run serially under delegated YOLO authority; no independent-person approval is claimed.

::: {.cli}

### Inspect the actual PR and check records

```bash
gh pr view 1 --repo rstyczynski/APEX_CICD_E.29
gh pr diff 1 --repo rstyczynski/APEX_CICD_E.29
gh pr checks 1 --repo rstyczynski/APEX_CICD_E.29
gh run view 47939948631 --repo rstyczynski/APEX_CICD_E.29 --log
```

:::

::: {.vscode}

### Inspect review and enforcement in GitHub

Open [PR #1](https://github.com/rstyczynski/APEX_CICD_E.29/pull/1) directly in Chrome, as in the actual native browser review. Inspect **Commits**, **Files changed**, the developer scenarios and refreshed maintainer review. In **Checks**, inspect the native log's tested candidate and client/build. Return to the merge area and compare the retained failed and recovered states. Current green checks cannot reconstruct the missing graphical capture of the earlier refusal. The [native browser review](tests/github-native-review.md) records inspection of the actual merged PR, source trailer, diff and historical failed/passing jobs.

![Actual merged receiving PR preserves the source and receiving pick identities.](screenshots/receiving-pr-overview.png)

![Actual failed native run shows the missing active connection.](screenshots/receiving-native-connection-error.png)

![Actual corrected receiving-native job succeeds with zero native verification errors.](screenshots/receiving-native-success.png)

:::

**Checkpoint:** run **47939735172** failed because native filter verification had no database connection. GitHub refused the merge on this same PR. The corrected connection and native mapping candidate passed **47939948631**, then review refreshed before merge. [Refused merge](tests/blocked-merge.log), [review](tests/page-review.md), [failed run](tests/hosted-47939735172.log) and [corrected run](tests/hosted-47939948631.log) preserve the observations. The mapping fix makes the modifiable native installer consume DEFAULTS_FILE, following [Oracle's target-mapping procedure](https://www.oracle.com/a/tech/docs/apex-lifecycle-management-v3.pdf). The source merged first; [PR #2](https://github.com/rstyczynski/APEX_CICD_E.29/pull/2) then froze native release metadata on main.

## 4. Deploy the reviewed page and verify its greeting

The unchanged-page baseline is partner release **v1.1.3**, artifact **e29-1.1.3.zip**. The receiving page is main tag **v1.2.0**, artifact **e29-1.2.0.zip**. [Before artifact](tests/qualified-baseline-artifact.json) and [page artifact](tests/page-artifact.json) verify their complete native dist inventories/bytes against their immutable source commits. The package versions differ from component contracts. Both initial component contracts are 1.1.0.

::: {.cli}

### Acquire the frozen artifacts

```bash
git -C "$E29_WORK/1x" switch --detach v1.2.0
git -C "$E29_WORK/2x" switch --detach v1.1.3
mkdir -p "$E29_WORK/1x/artifact" "$E29_WORK/2x/artifact"
gh release download v1.2.0 --repo rstyczynski/APEX_CICD_E.29 --dir "$E29_WORK/1x/artifact"
gh release download v1.1.3 --repo rstyczynski/APEX_CICD_E.29_Foundation_2x --dir "$E29_WORK/2x/artifact"
```

Read SOURCE_SHA and verify SHA256SUMS in each artifact folder. Native packaging stays in PROJECT, rather than rebuilding an archive with a shell tar/zip command.

:::

::: {.vscode}

### Inspect the exact tag and artifact

Use the status-bar **Checkout Branch/Tag** picker to select **v1.2.0** in 1.x; the actual receiving tag resolves to `d3fd318`. Select **v1.1.3** in the partner clone for the original baseline. The separate Git: Checkout to (Detached) branch picker did not expose tags in this session. Follow the repository's **Releases** link, download its native ZIP, SOURCE_SHA and SHA256SUMS into that clone's artifact folder, and compare the source SHA with the tag's commit. Use VS Code's Explorer to inspect the recorded artifact receipt. Native SQLcl operations below still require SQLcl; VS Code does not replace that tool. Its integrated terminal is an explicit CLI boundary, and any claimed graphical-only replay must disclose it.

![Actual receiving release tag resolves to d3fd318.](screenshots/vscode-release-tag.png)

![Actual tagged PROJECT metadata pins SQLcl25.4.1.0 and native release1.2.0.](screenshots/vscode-release-metadata.png)

:::

### Explain native deployment before invoking it

The complete generic deployment SQL is shown below. SQLcl substitutes its two native script arguments: the mapping path and native ZIP path. The native installer reads the mapping with its declared Liquibase defaults-file option; native APEX_APPLICATION_INSTALL performs workspace/schema/application/alias remapping. PROJECT owns extraction, changelog execution and packaging semantics. The script does not reset data or manually execute migration fragments. Stop on failure and inspect the native log and actual target. An apparently successful migration log did not qualify the first unmapped target, so the independent inventory is required.

{{SQL:native-deploy.sql}}

::: {.cli}

### Deploy the baseline only on the prepared replay target

The operator supplies E29_MAPPING and transient connection inputs. A new-host or fresh-target setup is outside the already prepared host's demonstrated coverage. These are native operations with real effects; inspect state before replaying them on an already migrated installation.

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/native-deploy.sql "$E29_WORK/before-deploy.log" --role target --sql-argument "$E29_MAPPING" --sql-argument artifact/e29-1.1.3.zip
```

Open the target before updating it. Then deploy the selected receiving page:

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/native-deploy.sql "$E29_WORK/page-deploy.log" --role target --sql-argument "$E29_MAPPING" --sql-argument artifact/e29-1.2.0.zip
```

:::

::: {.vscode}

### Run native deployment without concealing its boundary

Inspect the complete SQL above in VS Code. In the isolated integrated terminal, run the same single-invocation native command with the selected tag, mapping and ZIP. Keep credentials outside the checkout and never display the private input file. Inspect the native log in an editor, then open the actual target application in a dedicated browser window. This terminal step remains a SQLcl operation.

:::

### Prepare distinct browser input without changing defaults

The following real inserts prepare optional choices, not a greeting submission. Defaults stay unchanged. Run once on the owned replay target and retain its output; an existing choice means inspect the prior run rather than inserting another copy.

{{SQL:prepare-browser-choices.sql}}

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/prepare-browser-choices.sql "$E29_WORK/browser-choices.log" --role target
```

### Shared browser checkpoint — verified controlled replay

The full before/deploy/after/one-submit/refresh sequence is executed on separate app829004 in chapter9 as detailed below. Its original Home shows **Create greeting**. After receiving v1.2.0, the browser title is **Hello/World - partner update** and the actual control is **Save partner greeting**. Selecting **Hello E29** and **World review**, submitting once and reloading Greeting history produces exact **Hello E29 World review**, actual greeting ID21, exactly once beside original ID1. The breadcrumb H1 remains unchanged. [Actual browser/native record](tests/browser-acceptance.md) and [independent readback](tests/visual-browser-readback.log) preserve the result.

Qualified829003 remains the migration evidence target; it is not reset or given another browser greeting for this replay. Native before/after inventories support metadata/data checks but do not replace the actual browser observation. Both targets are already exercised: do not replay completed write-bearing steps merely to refresh evidence. Chapter9 provides the complete controlled sequence, actual captures and read-only recheck.

## 5. Preserve the baseline and upgrade the real Foundation

The [E.14 journey](../E.14/sprint_E.14_increment_demo.md) supplied the separate-window/recovery scenario. E.29 uses the actual app schema and independently produced native releases. The bridge's legacy and template paths call the actual lab_runtime persistence API, retain configuration and identify successful consumer requests. Per-consumer maintenance rejects the migrating consumer while the other can write and read back committed greetings. The finite workload below is an experiment, not an unlimited availability guarantee or production fencing qualification.

### Establish the actual 1.1 contract boundary

The accepted baseline is the corrected partner **v1.1.3**. The first 1.1.2/target-829002 migration attempt only characterized caller switches and did not perform the inherited Foundation schema/API transition. It cannot qualify R29-3/4. The corrected target 829003 starts with a real arbitrary-text legacy overload and no Foundation 2 schema/template implementation. The complete baseline bridge is:

{{PROJECT_SQL:legacy-baseline.sql}}

The following observation and absence checks establish both legacy callers, exact arbitrary text and the missing new schema/API. They also prepare distinct Hola/Mundo entries for the later structured-parameter probe, without changing defaults.

{{SQL:qualified-baseline-observe.sql}}

{{SQL:qualified-api-absence.sql}}

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/qualified-baseline-observe.sql "$E29_WORK/legacy-boundary.log" --role target
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/qualified-api-absence.sql "$E29_WORK/new-contract-absence.log" --role target
```

### Explain the preservation capture

On the fresh isolated baseline, this SQL copies the complete existing history and both configuration rows for later equality checks. It does not reset or delete earlier data. Existing E29_PRESERVED tables mean the capture already ran; stop and inspect rather than overwriting them.

{{SQL:preserve-before-migration.sql}}

Run once before the windows on the prepared baseline:

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/preserve-before-migration.sql "$E29_WORK/preserved-baseline.log" --role target
```

The actual capture retained four original rows and both default configurations: [execution record](tests/qualified-preserve-before.log). Source and target application IDs, installed contracts and native ZIP identities must agree with the selected experiment before continuing.

### Explain the native Foundation 2 expansion

Partner tag **v2.0.1**, **e29-foundation-2.0.1.zip**, supplies the actual Foundation 2 schema and API. Its [artifact receipt](tests/foundation-artifact.json) matches every native dist file and byte to the tag. Full changed-source verification precedes freezing against the previous baseline; frozen structure/snapshot validation uses the recorded accepted-source branch. These corrective experimental tags live on disclosed branches of the same named partner repository. The page receiving PR still targets main, and the independent Hello/World releases retain their reviewed main lineage.

Native PROJECT installs a new JSON-backed representation, a native insert trigger and the real template/structured-entry-parameter writer. Legacy callers remain unchanged. The backfill fills only missing representation rows, then activates Foundation 2.0.0. It preserves the transferred Home page rather than reimporting an older page. The complete domain SQL and backfill are:

{{PROJECT_SQL:foundation-v2.sql}}

{{PROJECT_SQL:foundation-backfill.sql}}

This separate connection exercises both old callers during actual expansion. Each pair commits and reads back its exact text. The final observation checks original history and both representations, with both consumers still at 1.1.0.

{{SQL:qualified-foundation-traffic.sql}}

{{SQL:qualified-foundation-observe.sql}}

::: {.cli}

### Deliver the schema/API transition through PROJECT

```bash
git -C "$E29_WORK/2x" switch --detach v2.0.1
mkdir -p "$E29_WORK/2x/artifact/foundation"
gh release download v2.0.1 --repo rstyczynski/APEX_CICD_E.29_Foundation_2x --dir "$E29_WORK/2x/artifact/foundation"
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/qualified-foundation-traffic.sql "$E29_WORK/foundation-legacy-traffic.log" --role target &
E29_TRAFFIC_PID=$!
python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/native-deploy.sql "$E29_WORK/foundation-deploy.log" --role target --sql-argument "$E29_MAPPING" --sql-argument artifact/foundation/e29-foundation-2.0.1.zip
wait "$E29_TRAFFIC_PID"
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/qualified-foundation-observe.sql "$E29_WORK/foundation-observe.log" --role target
```

:::

::: {.vscode}

### Inspect the real schema and contract change

Inspect partner tag **v2.0.1** in Source Control Graph and open its native table, trigger, package and custom-backfill files in Explorer. Compare the new JSON representation and typed API to the earlier 1.1.3 source. Download/verify the selected artifact, then execute the same explicit native SQLcl operations in the isolated integrated terminal. Read the actual legacy traffic and equality observation. The graphical view still requires execution and application-window captures.

:::

**Checkpoint:** [actual qualification](tests/qualified-foundation-observe.log) shows Foundation 2.0.0, both consumers still 1.1.0, 84 matching greeting/representation rows and all 80 legacy requests. The native update summary describes only the selected artifact's changelog inventory. It is not a complete count of the compound target's already applied inputs. No direct SQL substitutes for PROJECT deployment, and no new technology or custom deployment control plane is used.

## 6. Migrate Hello while World remains active

The 1.x native **v2.0.0** release supplies Hello's template-API procedure and guarded cutover DML. Its source first enters main through [PR #3](https://github.com/rstyczynski/APEX_CICD_E.29/pull/3), then [PR #4](https://github.com/rstyczynski/APEX_CICD_E.29/pull/4) records the native release. A premature branch-only release failed final source-diff verification and was rejected. Removing one generated terminal blank line fixed a separate whitespace check, followed by fresh local/hosted native verification. Neither failure is counted as a pass.

### Explain the Hello window

The start SQL requires Hello at 1.1.0 with maintenance off, commits only Hello's maintenance flag and proves the real Hello consumer rejects with -20201. The other consumer's traffic runs in a separate connection for 100 committed write/readback pairs, with timestamps and bounded pacing. This supports an observed overlap claim only when those timestamps intersect the recorded window/deployment.

{{SQL:hello-window-start.sql}}

{{SQL:traffic-during-hello.sql}}

The interrupted child session below changes version and writes a partial journal entry without committing, prints a known marker, then deliberately exits with rollback. Its exit belongs only to that child SQLcl invocation. Do not paste it into a working interactive session. An arbitrary failure does not qualify the recovery scenario; require its marker and the independent rollback assertions.

{{SQL:hello-interrupt.sql}}

{{SQL:hello-recovery.sql}}

After the first 100 pairs complete, a separate 40-call stream spans native package application. Each call records the migrating component's maintenance/version, allowing the evidence to distinguish samples before and after cutover.

{{SQL:traffic-native-hello.sql}}

### Explain the native Hello cutover

PROJECT deploys the complete independently released ZIP. Its new procedure calls the template API, and the complete cutover DML below requires the prepared maintenance state, records Hello 2.0.0 and clears only Hello maintenance. Native DDL commits implicitly. This experiment's interruption is deliberately in the preceding uncommitted version/journal transaction; it makes no claim that Oracle DDL or a full APEX import is atomic.

{{PROJECT_SQL:hello-cutover.sql}}

::: {.cli}

### Execute the Hello sequence visibly

Download the native 1.x v2.0.0 release into its own folder so its SOURCE_SHA/SHA256SUMS do not overwrite the page release's records. Inspect both before continuing. The exact native deployment SQL is in chapter 4. Use a fresh baseline target, not the already completed target.

```bash
git -C "$E29_WORK/1x" switch --detach v2.0.0
mkdir -p "$E29_WORK/1x/artifact/hello"
gh release download v2.0.0 --repo rstyczynski/APEX_CICD_E.29 --dir "$E29_WORK/1x/artifact/hello"
```

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/hello-window-start.sql "$E29_WORK/hello-start.log" --role target
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/traffic-during-hello.sql "$E29_WORK/world-traffic.log" --role target &
E29_TRAFFIC_PID=$!
```

Run the interruption in its separate child invocation, require its expected marker, then run recovery verification:

```bash
if python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/hello-interrupt.sql "$E29_WORK/hello-interruption.log" --role target; then
  printf 'Unexpected successful interruption command\n'
  false
else
  rg --fixed-strings E29_EXPECTED_HELLO_INTERRUPTION "$E29_WORK/hello-interruption.log"
fi
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/hello-recovery.sql "$E29_WORK/hello-recovery.log" --role target
wait "$E29_TRAFFIC_PID"
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/traffic-native-hello.sql "$E29_WORK/world-native-traffic.log" --role target &
E29_TRAFFIC_PID=$!
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/native-deploy.sql "$E29_WORK/hello-deploy.log" --role target --sql-argument "$E29_MAPPING" --sql-argument artifact/hello/e29-hello-2.0.0.zip
wait "$E29_TRAFFIC_PID"
```

:::

::: {.vscode}

### Follow the same window and native operations

Open each SQL file in the isolated editor before running it. Use the integrated terminal for the explicit native start, separate traffic connection, interrupted child, recovery check and PROJECT deploy above. Inspect the version/journal results and time-stamped World readbacks in separate editor tabs. Keep the actual application visible in its dedicated browser window for the shared checkpoint. Do not describe a CLI terminal invocation as an unperformed graphical SQLcl control.

:::

### Shared mixed-version checkpoint

After Hello deploys, verify Hello 2.0.0 and World 1.1.0 together, then invoke/read both actual consumers. Hello must record the template path and World the legacy path, with the same configured greeting.

{{SQL:mixed-version.sql}}

Run the mixed-version check before opening the World window:

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/mixed-version.sql "$E29_WORK/mixed-version.log" --role target
```

[Functional test record](sprint_E.29_tests.md) owns the actual results and overlap evidence. Update the gallery with real readable captures when window access returns.

### Verify real structured parameters after Hello moves

This probe uses the newly migrated Hello contract with distinct active entry IDs. It must persist **Hola Mundo** and the actual JSON entry parameters, while an unknown template must reject without inserting a greeting. World remains on its legacy implementation until chapter 7. A mere version-label switch cannot satisfy these assertions.

{{SQL:qualified-typed-params.sql}}

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/1x" progress/E.29/tests/qualified-typed-params.sql "$E29_WORK/structured-parameters.log" --role target
```

## 7. Migrate World while Hello remains active

The partner's independently produced **v2.0.0** supplies **e29-world-2.0.0.zip**, with its own immutable [artifact receipt](tests/world-artifact.json). It shares the accepted baseline history, so native changesets do not recreate or overwrite existing data. World changes to the template API while Hello's earlier installed release remains in place. Record both input repositories and hashes; identical version strings do not mean identical archives.

### Explain the second window and recovery

The following SQL repeats the same bounded scenario for World. The unaffected Hello consumer now uses its installed template implementation throughout its write/readback traffic. Recovery must preserve the already completed Hello 2.0.0 state as well as roll back World's partial route/journal transaction.

{{SQL:world-window-start.sql}}

{{SQL:traffic-during-world.sql}}

{{SQL:world-interrupt.sql}}

{{SQL:world-recovery.sql}}

The second native-application observation stream uses the same measurement with distinct request IDs:

{{SQL:traffic-native-world.sql}}

The complete native World cutover is:

{{PROJECT_SQL:world-cutover.sql}}

::: {.cli}

### Execute the second native window

Select/download the independently produced World input, then run its displayed SQL in the same order. Keep the traffic in its own connection. Both tags say v2.0.0, so verify the repository, archive name and SOURCE_SHA before invoking PROJECT.

```bash
git -C "$E29_WORK/2x" switch --detach v2.0.0
mkdir -p "$E29_WORK/2x/artifact/world"
gh release download v2.0.0 --repo rstyczynski/APEX_CICD_E.29_Foundation_2x --dir "$E29_WORK/2x/artifact/world"
python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/world-window-start.sql "$E29_WORK/world-start.log" --role target
python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/traffic-during-world.sql "$E29_WORK/hello-traffic.log" --role target &
E29_TRAFFIC_PID=$!
if python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/world-interrupt.sql "$E29_WORK/world-interruption.log" --role target; then
  printf 'Unexpected successful interruption command\n'
  false
else
  rg --fixed-strings E29_EXPECTED_WORLD_INTERRUPTION "$E29_WORK/world-interruption.log"
fi
python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/world-recovery.sql "$E29_WORK/world-recovery.log" --role target
wait "$E29_TRAFFIC_PID"
python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/traffic-native-world.sql "$E29_WORK/hello-native-traffic.log" --role target &
E29_TRAFFIC_PID=$!
python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/native-deploy.sql "$E29_WORK/world-deploy.log" --role target --sql-argument "$E29_MAPPING" --sql-argument artifact/world/e29-world-2.0.0.zip
wait "$E29_TRAFFIC_PID"
```

:::

::: {.vscode}

### Inspect independent World delivery

Open the partner v2.0.0 tag and its native distribution in the second training window. Inspect the actual World procedure and cutover SQL. Execute the explicit SQLcl operations through the same terminal boundary. Compare the installed Hello source/state before and after World's deployment, then inspect the actual app's component versions and retained history. Preserve captures of the actual intermediate and recovered states, rather than substituting an empty editor or terminal for application evidence.

:::

**Checkpoint:** both consumers must end at 2.0.0 with maintenance off. The final state is the union of the two independently installed native inputs, not evidence that one old repository tree describes every subsequently installed component.

## 8. Verify preservation, exact requests and handoff

### Explain the final assertions

This complete SQL checks both installed consumer versions, every retained original history row, both configurations in both directions, request-to-history text/identity and all 100 unaffected requests per window. It exercises both upgraded consumers and rejects a duplicate request without adding history. These checks cover successful consumer requests up to this execution boundary. A later browser greeting has its own before/after count and new ID evidence; it must not be retroactively treated as one of the consumer workload IDs.

{{SQL:qualified-final-preservation.sql}}

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/qualified-final-preservation.sql "$E29_WORK/final-preservation.log" --role target
```

Require E29_EXACTLY_ONCE_PRESERVED_HISTORY_CONFIGURATION_PASS. Stop and diagnose any missing marker or mismatch before claiming the migration succeeded.

The [test record](sprint_E.29_tests.md), [requirement checklist](sprint_E.29_requirements_evidence.md), [handover](sprint_E.29_handover.md) and [archive](chat/index.html) retain actual observations and gaps. Native/SQL evidence is supported by the later actual [authenticated browser execution](tests/browser-acceptance.md) and [graphical source replay](tests/vscode-graphical-replay.md). The gallery retains actual interactions, dated failures and recovery without substituting screenshots for functional checks.

Continue to the [E.30 preparation lesson](https://rstyczynski.github.io/APEX_CICD/training/e30/) with the receiving main/tag/artifact and both independent component releases recorded in the handover. E.30 owns its branch/promotion workflow; this lesson does not activate that sprint or qualify production readiness.

## 9. Resume the prepared before and after browser case

This current continuation preserves the already qualified migration app829003. It uses a separate real baseline **829004 / E29_VISUAL / E29-VISUAL** for the controlled original-page capture. The [native baseline receipt](tests/visual-baseline-artifact.json), [deployment](tests/visual-baseline-deploy.log) and [final observation](tests/visual-baseline-final-observe.log) prove that partner v1.1.3 is actually installed: original **Create greeting**, title **APEX Delivery Laboratory**, all three contracts1.1.0 and one Hello World row. The controlled replay is now executed: original Home/history were captured before native v1.2.0 deployment; one browser submission produced greeting21 and exact refreshed text. Do not deploy or resubmit solely to repeat these completed observations. The [acceptance record](tests/browser-acceptance.md) and [final audit](sprint_E.29_remaining_requirements.md) own observed scope.

The prepared operator input outside checkout now includes **visual_target**, bound to E29_VISUAL. Keep E29_TRANSIENT_INPUT operator-provided and private. The nonsecret `progress/E.29/tests/visual-mapping.properties` maps source829001 to target829004 in E1_DEV_C. Use that role/mapping together; the qualified target's existing `target` role is a different connection. Do not create another account, reset a schema or rerun the qualifying migration merely to continue the UI case. The new baseline and receiving cache checkouts are disposable; their immutable source/tag/archive receipts are authoritative.

### Explain the prepared-state and preservation checks

The following read-only SQL verifies app identity, original button, contract versions, one seeded greeting and absence of the new Foundation schema. It refuses a mismatched/currently upgraded target. It is the actual executed input for [final baseline observation](tests/visual-baseline-final-observe.log).

{{SQL:visual-baseline-observe.sql}}

The original visual history/configuration copies already exist. The complete executed snapshot SQL is shown for inspection; **do not run it again** on this prepared target. These are test baselines for equality checks, not replacement application history or delivery objects.

{{SQL:visual-preserve-before.sql}}

Optional Hello E29 / World review entries already exist as IDs2/2 on829004, with defaults unchanged and zero matching greetings. [Actual preparation](tests/visual-browser-choices.log) used the complete source displayed in chapter4. Do not insert them again. Qualified829003 instead uses IDs21/21; do not mix the targets.

::: {.cli}

### Acquire the exact receiving input in a new review folder

The byte comparator inventories every native dist file and compares its bytes to the immutable tag; it does not repackage or deploy anything. The actual prepared receiver has the same v1.2.0 source/artifact in [its receipt](tests/visual-page-artifact.json). These commands establish a fresh named shell session for the conditional operation below. GitHub CLI, the code command and the qualified native toolchain from chapter1 must be available.

```bash
E29_PROGRESS=$(git rev-parse --show-toplevel)
E29_UI_WORK=$(mktemp -d "${TMPDIR:-/tmp}/e29-ui.XXXXXX")
git clone --branch v1.2.0 --single-branch https://github.com/rstyczynski/APEX_CICD_E.29.git "$E29_UI_WORK/1x"
mkdir -p "$E29_UI_WORK/1x/artifact"
gh release download v1.2.0 --repo rstyczynski/APEX_CICD_E.29 --dir "$E29_UI_WORK/1x/artifact"
python3 sprint-work/E.29/verify_artifact.py "$E29_UI_WORK/1x" v1.2.0 "$E29_UI_WORK/1x/artifact/e29-1.2.0.zip" "$E29_UI_WORK/page-artifact.json"
code "$E29_UI_WORK/1x"
```

Expect a complete inventory/byte-match PASS for main tag d3fd318357f26f078c11818c3c9d1e81889a68aa. Acquisition changes no target. Keep this shell's E29_UI_WORK for the later native invocation; remain in E29_PROGRESS.

:::

::: {.vscode}

### Inspect the receiving tag in the isolated training window

Use Git: Clone for the same receiving URL into a new exercise folder and select **v1.2.0** through the status-bar Checkout Branch/Tag picker. Download its native ZIP, SOURCE_SHA and SHA256SUMS into that clone's artifact folder. Inspect the actual source/diff and recorded byte receipt. SQLcl operations below remain an explicit native CLI boundary in the integrated terminal; use the complete named-shell acquisition block when its variables are needed. The receiving graphical selection/tag route is verified in the native execution record; the authenticated application steps below were subsequently executed on829004 and are recorded with actual captures and exact readback.

:::

### Shared checkpoint: capture the real original page first

Open [prepared Home829004](http://127.0.0.1:8080/ords/f?p=829004:1) in an isolated browser and authenticate with the operator-provided existing workspace user when needed. Capture its actual application viewport with **Create greeting** and the original Greeting history before any receiving deployment. Preserve legible readable controls/results and exclude unrelated content, credentials and tokens. Label the actual capture time as this controlled replay. The initial qualifying deployment has no retroactive screenshot. The earlier mandatory password-change gate was resolved directly by the user. Ordinary sign-in then succeeded. Actual before-state captures now exist; the retained target is already updated and contains the one submitted browser greeting.

### Actual login and recovery checkpoint

The [actual authentication record](tests/native-browser-authentication.md) records the sixteenth-continuation native Chrome sign-in attempts. The existing LAB_USER and authorized Builder DEV_C initially reached the required password-change gate. These dated captures record that starting/recovery state; later authenticated captures below record Home and the actual greeting. A password change requires the user's direct operation. Keep new credentials out of chat and captures, and resume the original-page capture only after that step succeeds. No account flag, authentication scheme or credential is changed by the agent.

![Actual app829004 login before credential entry. Evidence: native-browser-authentication.md; R29-2/R29-5 starting state only.](screenshots/00-login-start.png)

![Actual LAB_USER sign-in reaches mandatory password change. Empty fields and exact warning are preserved; no new credential is entered. Evidence: native-browser-authentication.md.](screenshots/01-password-change-required.png)

### Explain the conditional native page update

**Executed controlled replay:** after the actual before-state capture, SQLcl PROJECT alone deploys the independently released receiving ZIP. The complete small SQL below uses native positional arguments for the declared mapping and ZIP; its installer remaps the actual APEX application. The single-invocation helper verifies selected metadata/release/build and supplies the private **visual_target** connection. Stop on any refusal and inspect the actual target rather than continuing on process exit alone.

{{SQL:native-deploy.sql}}

The post-deployment assertion reads the real app owner, page title and button label, refusing a wrong mapping or missing update. It passed after the controlled native deployment; the original before-state is retained in snapshots and screenshots.

{{SQL:visual-page-after.sql}}

::: {.cli}

### Apply only after the actual before-state capture

In the named shell above, with operator-provided E29_TRANSIENT_INPUT still set, run the exact native delivery then its independent metadata observation. The source SQL is fully displayed above; the first command changes only the prepared visual target under its explicit connection/mapping.

```bash
python3 sprint-work/E.29/native.py "$E29_UI_WORK/1x" progress/E.29/tests/native-deploy.sql "$E29_UI_WORK/visual-page-deploy.log" --role visual_target --sql-argument "$E29_PROGRESS/progress/E.29/tests/visual-mapping.properties" --sql-argument artifact/e29-1.2.0.zip
python3 sprint-work/E.29/native.py "$E29_UI_WORK/1x" progress/E.29/tests/visual-page-after.sql "$E29_UI_WORK/visual-page-after.log" --role visual_target
```

Expect the native deployment success and E29_VISUAL_AFTER_PAGE_NATIVE_METADATA_PASS, then confirm the visible controls in the actual browser. These actual results passed in the controlled replay; retain them rather than redeploying for a timestamp.

:::

::: {.vscode}

### Run the visible native operation through its stated boundary

After the same real before-state capture, inspect the displayed complete native/observation SQL in the isolated editor. Use the integrated terminal for the exact visual_target/mapping/ZIP invocations above. Open the redacted outputs in the editor, then refresh the real browser page. Keep target829004 distinct from the qualified829003; native metadata does not replace the required visible after-state.

:::

### Shared checkpoint: submit once and refresh exact persisted history

Refresh Home829004. Verify **Hello/World - partner update** and **Save partner greeting**, select **Hello E29 / World review** (IDs2/2), and submit exactly once. Capture the action's visible outcome. Open Greeting history and refresh it without resubmitting. Verify exact **Hello E29 World review**, the new greeting ID and one new matching row. Capture the readable result. A failed/missing/doubled action must be recorded truthfully and investigated, not deleted or presented as a passing case.

The following complete read-only SQL independently checks exactly one matching greeting, two total history rows and full preservation of the original row/configuration copies. It passed after the actual single browser submission/refresh. SQL supports the browser observation; it cannot substitute for it.

{{SQL:visual-browser-readback.sql}}

::: {.cli}

### Verify the browser's persisted result independently

After the actual browser step, use the same named shell and prepared visual connection. The assertion displays greeting IDs/text and refuses duplication or lost originals.

```bash
python3 sprint-work/E.29/native.py "$E29_UI_WORK/1x" progress/E.29/tests/visual-browser-readback.sql "$E29_UI_WORK/visual-browser-readback.log" --role visual_target
```

Expect E29_VISUAL_SINGLE_BROWSER_GREETING_AND_PRESERVATION_PASS only after the real action.

:::

::: {.vscode}

### Read the independent persisted-result assertion

Inspect the full SQL above and its precise count/equality conditions, then run that single native assertion in the isolated integrated terminal. Compare its new greeting ID/text to the refreshed browser report. Preserve captures of actual application content rather than replacing them with a terminal screenshot.

:::

Finally inspect migrated829003's actual installed versions and retained original history without rerunning its completed write-bearing SQL. Register the real captures and evidence in the gallery, test visible navigation and both manual modes, update/inspect the presentation and deliver the live demonstration. The new visual baseline does not replay or replace the already qualified component windows. [Handover](sprint_E.29_handover.md) and [checklist](sprint_E.29_requirements_evidence.md) own acceptance and closure.

### Actual controlled-replay results

[Original Home](screenshots/original-home.png) and [original history](screenshots/original-history.png) precede native receiving deployment. The browser page title becomes Hello/World - partner update and the actual control becomes Save partner greeting; the breadcrumb H1 remains APEX Delivery Laboratory.

![Actual updated control and distinct inputs before the single submit.](screenshots/greeting-inputs.png)

![Actual single-submit success message.](screenshots/greeting-submitted.png)

![Actual refreshed browser history: new ID21 exact text once and retained original ID1.](screenshots/greeting-history-refreshed.png)

[Independent readback](tests/visual-browser-readback.log) confirms two total rows, exactly one Hello E29 World review and full original row/configuration preservation. The generated ID21 is observed, not an expectation that it must be2. [Migrated contracts](screenshots/qualified-components.png), [Hello settings](screenshots/qualified-hello-config.png), [World settings](screenshots/qualified-world-config.png) and [original IDs1–4](screenshots/qualified-original-history.png) are actual authenticated829003 views.

### Explain the final read-only configuration equality check

This read-only script displays installed versions, maintenance flags and both configurations, then compares each complete configuration in both directions against its preserved original. It creates no greeting, changes no contract and stops on a mismatch. Existing native/Oracle qualification logs retain the actual window/coexistence/interruption/no-op behavior; no successful request IDs are repeated.

{{SQL:final-qualified-config-readonly.sql}}

```bash
python3 sprint-work/E.29/native.py "$E29_WORK/2x" progress/E.29/tests/final-qualified-config-readonly.sql "$E29_WORK/final-qualified-config-readonly.log" --role target
```

Require E29_FINAL_CONFIG_EQUALITY_READONLY_PASS. The [actual result](tests/final-qualified-config-readonly.log) passes. An initial read-only display query used consumer instead of the real component column; the diagnostic guard refused it, its source/log remain retained, and the corrected script passes. No data-bearing operation was involved in that correction.
