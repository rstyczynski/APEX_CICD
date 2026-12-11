# Sprint E.30 complete demonstration walkthrough

## Current demo · World entries accepts World and refuses World!

First show the [release-branch ZIP build](sprint_E.30_user_manual.html#generate-the-native-zip-on-release) and the pull request that brings the generated files and checksum to main.

Start in a disposable E.30 exercise with [native release 1.3.1 deployed](sprint_E.30_user_manual.html#deploy-to-the-baseline-app). In the APEX app, save a default **Hello World** greeting and verify that the original greeting is still in history.

1. Follow [See the rejection in World entries](sprint_E.30_user_manual.html#see-the-rejection-in-world-entries) to set the five-character demo limit. In **World entries**, select **Create**, enter `World!` in **Entry Text** and `Y` in **Active**, then submit the form. Show the **World name exceeds the configured character limit** message while the form is open.
2. Change `World!` to `World` in the same form and submit again. Show the saved entry in the list. The Home page dropdown selects an existing entry.
3. Remove the demo override using the linked walkthrough, then run [Verify the boundary and the configurable limit](sprint_E.30_user_manual.html#verify-the-boundary-and-the-configurable-limit). The SQL checks that 80 saves and 81 is rejected at the default limit. With a temporary limit of five, it checks that `World` saves and `World!` is refused on both create and rename. It rolls back the SQL test entries and the override.

![World entries shows the length error for World!.](world-entry-rejected.png)

## Earlier demonstration and slide map

### Goal and real starting state

PBI-130 demonstrates a selected partner change moving through reviewed develop, release and tagged main to a real native deployment and running app. Both public sprint repositories began README-only, then received explicit native and fixture provenance, identical tagged baseline branches, attributed transfers and checked promotions. This entry point contains the full operating instructions and SQL source below; the reader need not assemble a procedure from raw logs or slide notes.

Open the paired [31-slide editable presentation](sprint_E.30_increment_demo.pptx). The [handover](sprint_E.30_handover.md) records the actual developer-led demonstration and YOLO decision. The [gallery](screenshots/index.html), [requirements](sprint_E.30_requirements_evidence.md) and [chat archive](chat/index.html) retain evidence and coverage limits. Safe read-only inspection uses the retained completed targets. Fresh deployment/recovery variations use separate owned targets and the exact one-time sequence in the full reference.

## Presenter stages and slide map

1. Slides1–4: explain the promised PBI-130 outcome, agenda, inputs/outputs and native technology responsibilities.
2. Slides5–7: acquire the actual repository, inspect v1.0.0 and the branch/return model.
3. Slides8–12: inspect the original red feature/refused merge and correction on the same PR, linked receiving PRs in both directions, prerequisite order and excluded diagnostic. The retained failure remains visible even though the live original PR is now green/merged.
4. Slides13–16: walk the pinned SQLcl native export/stage/verify/release/ZIP sequence, frozen-candidate/protected-branch failures and supported repairs, separate checked promotions, exact tag/tree/ZIP identity.
5. Slides17–20: explain the real original control/row, native update, single actual browser save and refreshed exact persisted result. On the completed app inspect the report without submitting again.
6. Slide21: inspect the next native feature, checked minor promotion, actual80/81 guard and preserved data after the released patch returned to development.
7. Slides22–27: follow the fresh migration baseline, Foundation expansion, sequential Hello/World interruption/recovery with unaffected traffic, visible components/configurations/original histories and zero-changeset native repeat. Each supported old/mixed/new/window/recovery path has its explicit source and expected result below.
8. Slides28–31: inspect the current manual, evidence, finite limits, PBI-130 outcome and closing questions. No new backlog item or unreceived Product Owner reaction is invented.

## Preflight, rehearsal and safe repeat

The prepared host supplies loopback Oracle/APEX, authenticated LAB_USER access, qualified SQLcl/Java and private role input outside the checkout. The source/tag/artifact and native boundary/preservation checks pass in the linked test record. Every below command marked one-time needs its fresh empty clone or owned target. The successful browser greeting and fixed request IDs already exist; do not replay them on the retained targets. Actual browser/VS Code observations, local mode switching and gallery navigation were exercised. All31 slides are rendered and individually inspected; the final package receipt and audit record any repaired titles/framing.

## Complete shared operating journey

# Partner branches and releases {#partner-branches-receiving-reviews-and-native-releases}

**Tutorial lifecycle:** Create the isolated training target during setup and remove it with the final cleanup commands after use. On 2026-12-08 the previously retained tutorial targets were removed by Product Owner instruction. Screenshots and earlier observed IDs describe historical runs; rerun setup and deployment before using their application links. Shared workspace and login accounts remain.

Execution edition for Sprint E.30. The final acceptance state is recorded in the [handover](sprint_E.30_handover.md), with the [requirement checklist](sprint_E.30_requirements_evidence.md) and [test record](sprint_E.30_tests.md). Read [E.28 receiving review](https://rstyczynski.github.io/APEX_CICD/training/foundation/receiving-pull-requests/?mode=cli), then [E.29 application and migration](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=cli), then this lesson. Return to the [Foundation training index](../../docs/training/index.html).

::: {.cli}

[Previous lesson · E.29 APEX page transfer and migration (CLI)](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=cli)

:::

::: {.vscode}

[Previous lesson · E.29 APEX page transfer and migration (VS Code)](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/?mode=vscode)

:::

## Understand the Git and GitHub features in this lesson

<div id="model" class="chapter-anchor-alias" aria-hidden="true"></div>

A branch names a Git commit. A feature branch gives a selected change its own history while `develop` collects tested changes. `release` holds the candidate being qualified for delivery. `main` records the delivered history. Here both `develop` and `release` originally point at the same `v1.0.0` baseline as `main`. The complete branch relationships appear in the [branching overview](branching-model.png).

A pull request asks the receiving maintainer to compare and integrate two branches. GitHub Actions runs visible checks on its proposed merge. A failed required check disables normal merging. Correcting the source branch updates that same PR and schedules fresh checks. This lesson first exposes a missing whitespace correction, observes a real Oracle failure and refused merge, then corrects and revalidates the original feature PR. See the [PR workflow](pr-workflow.png).

Cherry-picking selects commits without taking every change from the partner branch. The `-x` attribution records the source commit. A prerequisite must precede its dependent formatter. Our reverse transfer selects the shared limit, the formatter that calls it and the installation-order correction. The partner diagnostic remains excluded. Each receiving PR links its original so the reviewer can compare intent, selected order, the actual receiving diff and its own fixture results. [E.28](https://rstyczynski.github.io/APEX_CICD/training/foundation/receiving-pull-requests/#receiving-pr-introduction) introduces receiving reviews in more detail.

A tag identifies the delivered commit after validation on `main`. Git history proves ancestry and source identity. The package checksum identifies actual ZIP bytes. SQLcl PROJECT exports database source, stages and verifies it, freezes the native release, generates its ZIP and deploys it. Those responsibilities remain in their native tools. A passing SQL fixture proves its Oracle assertions; the native package, running app and preservation checks provide separate evidence.

Training tags `v1.0.0`, `v1.0.1` and `v1.1.0` are repository versions. Native SQLcl package versions are respectively the E.29 seed `1.2.0`, patch `1.2.1` and minor `1.3.0`. Foundation API contracts `1.1.0` and `2.0.0` describe the migration experiment. The running app's original displayed build string `1.0.1` is another identifier. Match each to its recorded source and purpose rather than assuming these numbers are interchangeable.

## Prepare one isolated training workspace

Complete the [Foundation prerequisites](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/) in either mode. Use its [local APEX lab setup](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/#apex-lab-setup) before native maintainer or browser work. The project metadata must match the pinned SQLcl release before every native operation. Automated setup pins the download URL and SHA-256 in the repository workflow.

::: {.vscode}

Follow the [shared illustrated empty-profile setup](https://rstyczynski.github.io/APEX_CICD/training/foundation/receiving-pull-requests/?mode=vscode#prepare-vs-code-for-the-exercises). Create an empty profile named **E30 Training**, or use **Profiles: New Window with Temporary Profile** for one isolated run. Open a temporary training folder outside any existing repository. This lesson uses VS Code's built-in terminal, so it requires no additional extension. Keep unrelated windows, settings and accounts out of captures.

Open the Command Palette with **Cmd+Shift+P** on macOS, or **Ctrl+Shift+P** on Windows/Linux. Select **Preferences: Color Theme**, type **Dark Modern** and confirm that entry.

![Select Dark Modern in the isolated training profile.](screenshots/vscode-dark-modern-selection.png)

Open the Command Palette again and select **Terminal: Create New Terminal**.

![Create the integrated terminal with its exact command.](screenshots/vscode-create-terminal-command.png)

If VS Code asks to trust the folder, confirm only the empty folder you created for this synthetic exercise. Do not select a parent folder containing other work. Maximize the terminal with its **Maximize Panel** control if the output is too small. The trust prompt and selected folder are part of the actual execution record.

![Trust only the owned empty training folder.](screenshots/vscode-owned-workspace-trust.png)

Use this integrated terminal as **Terminal A** for repository inspection. If it is not running Bash, use **Terminal: Create New Terminal (With Profile)** and select a Bash-compatible profile. Commands shown with GitHub CLI use your existing authorized sign-in; keep credentials out of the terminal and screenshots.

:::

::: {.cli}

Open a Bash terminal in a new empty training directory. Keep this as **Terminal A** throughout the repository-inspection journey. Use a separate **Terminal B** in the APEX_CICD progress checkout for native SQLcl operations. The two shells have different working directories.

:::

## Acquire the actual repositories and inspect the baseline

<div id="baseline" class="chapter-anchor-alias" aria-hidden="true"></div>

### Explain acquisition before running it

The first block sends Git and GitHub CLI output directly to this terminal’s scrollback. This keeps the later history, diffs and checks moving through a pasted block. If a pager is already open from an earlier attempt, press **q** before pasting. `git clone` copies the real hosted repository and history into `foundation1`. This is an inspection checkout, separate from the disposable implementer checkouts recorded in the evidence. It does not create a new PR or deploy anything.

```bash
set -e
export GIT_PAGER=cat GH_PAGER=cat
git clone https://github.com/rstyczynski/APEX_CICD_E.30.git foundation1
cd foundation1
git fetch origin --tags
git rev-parse 'v1.0.0^{commit}'
git log --oneline -7 origin/develop
```

::: {.vscode}

Enter the acquisition command in the integrated terminal and wait for receiving/resolving objects to finish. Then enter the directory and inspect the tag and history.

![The actual primary repository clone completes in VS Code.](screenshots/vscode-real-primary-clone.png)

![The tagged baseline and original feature/develop/release/main chain.](screenshots/vscode-baseline-and-main-history.png)

:::

The [primary `v1.0.0`](https://github.com/rstyczynski/APEX_CICD_E.30/tree/v1.0.0) and [partner `v1.0.0`](https://github.com/rstyczynski/APEX_CICD_E.30_Foundation_2x/tree/v1.0.0) tags identify the starting commits in their respective repositories. Branch tips can move as new commits are added. See the [baseline receipt](tests/hosted-baseline.json) for the exact commits.

**Checkpoint:** identify each repository’s baseline tag and distinguish a fixed tag from a moving branch name. Keep the published baseline tags as recorded.

## Inspect the original feature and the refusal/revalidation loop

### Explain the original change and its checks

Primary [PR1](https://github.com/rstyczynski/APEX_CICD_E.30/pull/1) targets `develop` from `feature-trim-name`. The first commit adds a regression assertion while the old formatter still returns untrimmed text. Oracle reports `ORA-20210: whitespace regression`. GitHub disables merging, and the normal CLI merge command is refused by required-check policy. The correction changes `p_name` to `trim(p_name)` on the same PR; its new candidate passes before integration.

![The real required failure disables the merge control.](screenshots/feature-pr-required-check-failing.png)

### Explain the inspection commands

`gh pr view` reads the actual PR and its branch identities. `gh pr checks` reads the latest checks, so it now shows the corrected passing result. The [first failure log](tests/feature-first-failure.log) and [refused merge](tests/feature-refused-merge.log) preserve the earlier failed state. The live PR is not expected to remain red after its repair.

```bash
gh pr view 1 -R rstyczynski/APEX_CICD_E.30 --json state,url,baseRefName,headRefName --jq '[.state,.url,.headRefName,.baseRefName][]'
gh pr checks 1 -R rstyczynski/APEX_CICD_E.30
```

::: {.vscode}

Run those commands in the same integrated terminal. Read the source and base branches, then the passing check. Open the PR link in the browser to inspect its changed files and history.

![VS Code shows the real original PR and its corrected passing check.](screenshots/vscode-original-pr-and-passing-check.png)

:::

The maintainer then checks the integrated `develop` revision, rather than relying solely on the feature head. Run `48046396963` qualifies that initial integration. Later native integration checks are recorded alongside their current PRs.

**Checkpoint:** explain why the original red result, the corrected source head and the tested integrated revision are different pieces of evidence. A successful command exit alone is insufficient.

## Map partner tags to avoid name collisions {#map-partner-tags}

A release tag belongs to its repository. In E.30, the primary and partner repositories both publish `v1.0.0`, and the two tags point to different commits. A Git clone stores tags from all remotes in the same local `refs/tags/` namespace. When fetching from a partner, use a distinct local name for a tag you need from that repository.

Use Terminal A in the primary clone, where the baseline step already fetched its `v1.0.0` from `origin`. If the `partner` remote already exists, confirm its URL with `git remote -v` and start with the tag listing.

Git fetch reads each refspec as `source:destination`. The source is in the partner repository. The destination is in your local clone.

- **Branches.** `+refs/heads/*:refs/remotes/partner/*` updates your `partner/*` remote-tracking branches. The leading `+` lets those tracking refs follow a branch the partner has rewritten.
- **Release tag.** `refs/tags/v1.0.0:refs/tags/partner/v1.0.0` maps **their published `v1.0.0` to your local `partner/v1.0.0`**. Your clone keeps the primary tag as `v1.0.0`, and both repositories keep publishing their tags as `v1.0.0`.

```{#inspect-partner-tags .bash}
git remote add partner https://github.com/rstyczynski/APEX_CICD_E.30_Foundation_2x.git
git ls-remote --tags --refs partner
git fetch partner '+refs/heads/*:refs/remotes/partner/*' 'refs/tags/v1.0.0:refs/tags/partner/v1.0.0'
git tag --list v1.0.0 partner/v1.0.0
```

The last command lists both local names. Git can also follow other tags on fetched history under their original names.

::: {.vscode}

Run the commands in the integrated terminal. The tag listing shows the remote name before fetch and both distinct local names after fetch.

![The VS Code terminal shows the partner refspec and the two distinct local tags.](screenshots/vscode-partner-tags.png)

:::

## Follow both linked transfers and their selected order

<div id="partner" class="chapter-anchor-alias" aria-hidden="true"></div>

### Explain fetching and attribution

Complete [Map partner tags to avoid name collisions](#map-partner-tags) in the primary clone before inspecting the transfers.

Fetch `training/e30/receive-name-limit-base` from `origin` and use it as the fixed starting point. The tag identifies the feature PR #1 merge that preceded the receiving changes. The range lists the three SQL commits up to the fetched `origin/receive-name-limit` branch tip, even after PR #3 merged them into `develop`. [Receiving base verification](sprint_E.30_tests.md#receiving-base-verification){#find-receiving-base}.

```bash
git fetch origin tag training/e30/receive-name-limit-base
git log --reverse --format='%h %s%n%b' training/e30/receive-name-limit-base..origin/receive-name-limit -- sql
git ls-tree -r --name-only origin/develop -- sql
# Show the full receiving PR diffs in both directions.
gh pr diff 1 -R rstyczynski/APEX_CICD_E.30_Foundation_2x
gh pr diff 3 -R rstyczynski/APEX_CICD_E.30
```

::: {.vscode}

Run the receiving-history and file-list commands in the same integrated terminal. Read the prerequisite before its dependent formatter. Finish by inspecting both receiving PR diffs for unintended files. The source-attribution lines retain the upstream E.28 and E.30 chain.

![The VS Code terminal shows the tagged base, all three ordered picks and a receiving SQL inventory without diagnostics.](screenshots/vscode-tagged-selected-sql.png)

:::

The forward transfer links the [primary source PR #1](https://github.com/rstyczynski/APEX_CICD_E.30/pull/1) to the [partner receiving PR #1](https://github.com/rstyczynski/APEX_CICD_E.30_Foundation_2x/pull/1). The reverse transfer links the [partner source PR #2](https://github.com/rstyczynski/APEX_CICD_E.30_Foundation_2x/pull/2) to the [primary receiving PR #3](https://github.com/rstyczynski/APEX_CICD_E.30/pull/3). Read the reverse selection in dependency order: the shared limit prerequisite, the formatter that enforces the limit, then the installer-order correction. The unrelated `sql/partner_diagnostic.sql` remains on the partner side. [Transfer verification](sprint_E.30_tests.md#receiving-base-verification) records the source and receiving commit IDs.

The initial companion seed accidentally used the 1.x fixture API. Its early line1 successes do not prove a 2.x contract. Partner [PR3](https://github.com/rstyczynski/APEX_CICD_E.30_Foundation_2x/pull/3) restores the authoritative E.28 `template_write` API and invalid-template rejection, retaining the selected formatter/limit. Its fresh real Oracle results and [local line2 receipt](tests/local-line2-receiving.log) establish the corrected receiving contract. This correction preserves the historical seed and records its limit rather than rewriting the tag.

**Checkpoint:** the receiver's own correct contract, selected diff, prerequisite order and passing checks are all present. A source-repository success cannot stand in for the receiving check.

## Promote a patch through release to tagged main

<div id="patch" class="chapter-anchor-alias" aria-hidden="true"></div>

The primary path uses separately checked PRs: feature **1**, `develop` to `release` **2**, original `release` to `main` **4**, native release preparation **5**, and checked native `release` to `main` **6**. The native preparation exports the selected trim function, stages it, verifies it and freezes package `1.2.1`. Both required Actions jobs pass before the resulting main commit receives tag `v1.0.1`.

![Native release preparation exposes its separate required checks.](screenshots/native-release-preparation-pr.png)

[Published patch](https://github.com/rstyczynski/APEX_CICD_E.30/releases/tag/v1.0.1) supplies `e30-patch-1.2.1.zip`, `SOURCE_SHA` and `SHA256SUMS`. The [byte receipt](tests/patch-artifact.json) proves every one of its 47 native distribution files matches the tagged main commit. The ZIP is the actual tested/deployed artifact. A filename or a tag alone would not prove that identity.

### Explain source and artifact inspection

These commands read the immutable tag and current PR outcomes. They do not recreate or force-push any release. The evidence appendix below contains the exact native SQL used to produce the package and deploy it.

```bash
git fetch origin --tags
git rev-parse 'v1.0.1^{commit}'
gh pr checks 5 -R rstyczynski/APEX_CICD_E.30
gh pr checks 6 -R rstyczynski/APEX_CICD_E.30
gh release view v1.0.1 -R rstyczynski/APEX_CICD_E.30
```

::: {.vscode}

Run the tag and checks inspection commands in the integrated terminal. The capture shows the actual released patch tag, successful native/fixture jobs and published release metadata; it is a later read-only inspection of those completed operations.

![The actual patch tag and checked release in the isolated VS Code terminal.](screenshots/vscode-patch-inspection.png)

:::

Native CI restages a frozen candidate through SQLcl PROJECT before its stage-diff verification. It requires the source and tool metadata to remain unchanged by qualification. The original frozen distribution supplies the artifact; regenerated CI qualification files are discarded. Native staging uses an unprotected temporary branch name because SQLcl correctly refuses staging on its protected `main` name. GitHub branch protection and SQLcl metadata protections remain enabled.

## Observe the actual application and saved greeting

<div id="deployment" class="chapter-anchor-alias" aria-hidden="true"></div>

The prepared E.30 application is [830001, E30-PATCH](http://127.0.0.1:8080/ords/f?p=830001:1). It is reachable only on the prepared local host. On a fresh target, sign in as `LAB_USER` with the password you set in the shared prerequisites. For a retained target, use its assigned training login. Do not capture the password or session-bearing browser address bar. This guide's application images retain only the application viewport.

Before the update, the actual legacy deployment shows **Create greeting**, configured defaults and a sole history row **ID1 / Hello World**.

![Original native baseline control before update.](screenshots/application-original-create-greeting.png)

![Original single-row history.](screenshots/application-original-history.png)

After native deployment of the validated patch candidate, the actual page title becomes **Hello/World - partner update** and the control becomes **Save partner greeting**. The breadcrumb heading remains APEX Delivery Laboratory.

![The transferred control after native deployment.](screenshots/application-updated-save-partner-greeting.png)

For the first execution only, choose **Hello E30** and **World release**, then click **Save partner greeting once**. Those entries have actual IDs21/21 on this prepared target. The optional choices leave the configured defaults unchanged. An existing completed target already contains the result: do not submit it again merely to repeat this walkthrough.

![Select the prepared release inputs before the single save.](screenshots/application-release-inputs-before-save.png)

![The actual success reports the exact saved greeting.](screenshots/application-release-greeting-saved.png)

Open **Main Navigation**, choose **Greeting history** and refresh the report without resubmitting the form. It shows **ID21 / Hello E30 World release** exactly once beside original **ID1 / Hello World**. The [independent SQL assertion](tests/patch-browser-readback.log) checks exactly two rows, full original-row equality, both unchanged configurations, transferred control metadata and the native formatter result.

![Refresh shows the persisted greeting beside the original row.](screenshots/application-release-history-refreshed.png)

**Checkpoint:** distinguish UI success, fresh report readback and independent database assertions. Keep actual generated IDs separate from the input entry IDs.

## Return the released state before the next native feature

The direct `main` return PR7 fails because the inherited verification job tries to stage on a branch called `main`. The correction creates **sync-released-patch** from `develop`, merges the exact released main history and stages its identical CI candidate on **native-review-candidate**. Replacement [PR8](https://github.com/rstyczynski/APEX_CICD_E.30/pull/8) passes both checks. PR7 remains closed as superseded; its failure remains evidence. No check or protection is bypassed.

### Explain ancestry verification

A successful `merge-base --is-ancestor` returns zero without output. It proves the delivered patch is in the development history. `git log` makes the intervening merge visible. The next native feature starts from that verified development revision.

```bash
git fetch origin --tags
git merge-base --is-ancestor v1.0.1 origin/develop
git log --oneline -7 origin/develop
```

::: {.vscode}

Run the ancestry and history commands in the integrated terminal. Inspect the released-history merge before the new native feature and its integration.

![The real development history includes the released patch before new native development.](screenshots/vscode-released-history-returned-to-develop.png)

:::

## Validate the native minor candidate

<div id="minor" class="chapter-anchor-alias" aria-hidden="true"></div>

The next actual branch **feature-native-name-limit** starts after PR8. SQLcl exports `GREETING_LIMIT` and the dependent `FORMAT_MESSAGE`, stages against current `develop`, verifies the source/distribution and freezes native package **1.3.0**. Its [feature PR9](https://github.com/rstyczynski/APEX_CICD_E.30/pull/9) passes separate fixture and native checks. A fresh integrated `develop` run precedes the checked release and main promotion chain in the [hosted receipt](tests/hosted-evidence.json).

The actual native candidate deployment applies the prerequisite before the formatter. [Native boundary assertions](tests/minor-readback.log) require **80 characters accepted**, **81 rejected with -20106**, the trim result and unchanged original/browser histories and configurations. These are native deployed functions, separate from the receiving fixture's assertions. The checked chain is [feature PR #9](https://github.com/rstyczynski/APEX_CICD_E.30/pull/9), [release PR #10](https://github.com/rstyczynski/APEX_CICD_E.30/pull/10), [main promotion PR #11](https://github.com/rstyczynski/APEX_CICD_E.30/pull/11) and [return to develop PR #12](https://github.com/rstyczynski/APEX_CICD_E.30/pull/12). The published [`v1.1.0` release](https://github.com/rstyczynski/APEX_CICD_E.30/releases/tag/v1.1.0) identifies the promoted main revision. The independently downloaded [published ZIP receipt](tests/published-minor-artifact.json) records the exact source commit and SHA-256 checksum and verifies that all 51 files match the tag.

**Checkpoint:** verify the final minor tag on main, its tested tree, every ZIP byte and its deployed boundary/readback result before declaring release completion. The native package version remains distinct from repository tag `v1.1.0`.

### Explain the final promotion and development inspection

These commands read the current successful checks and require the delivered minor to be an ancestor of development. They preserve all refs and application data. A subsequent local branch was created at this development revision and independently checked against both released tags.

```bash
git fetch origin --tags
gh pr checks 11 -R rstyczynski/APEX_CICD_E.30
gh pr checks 12 -R rstyczynski/APEX_CICD_E.30
git merge-base --is-ancestor v1.0.1 origin/develop
git merge-base --is-ancestor v1.1.0 origin/develop
git log --oneline -6 origin/develop
```

::: {.vscode}

Enter the final inspection commands in the same terminal. Both ancestry commands return zero; both PRs show two successful checks. Read the actual minor tag and final return at the head of development.

![The actual minor promotion, return and both ancestry checks pass.](screenshots/vscode-final-minor-and-ancestry.png)

:::

## Regress the independent Foundation and consumer migration

This separate prepared target is [830002, E30-MIGRATION](http://127.0.0.1:8080/ords/f?p=830002:1). It begins from the byte-verified E.29 legacy `v1.1.3` package with Foundation/Hello/World1.1.0, four original rows including arbitrary legacy text, both configurations preserved, and the new schema/API absent. It does not reuse the completed E.29 target or replay its fixed request IDs there.

The preserved screenshots and counts below describe the original regression. For a fresh run, the maintainer setup downloads its BUG-69 successor packages. The new legacy archive retains arbitrary-text writes, and the corrected Foundation and consumer packages associate each successful request with its own generated greeting ID. The component contract versions and migration-window checks are the same.

SQLcl deploys the original independently produced Foundation2.0.1, Hello2.0.0 and World2.0.0 native packages, each checked against its own source tag. Foundation expansion runs with80 successful legacy operations and yields84 matching history/representation rows while both callers remain old. The structured-parameter probe renders **Hola Mundo**, preserves its typed representation and rejects an unknown template without a write.

Hello and World use separate maintenance windows. Each affected caller refuses requests during its window. An interrupted child transaction rolls back its partial version/journal, then native deployment recovers it. The unaffected caller completes100 writes/readbacks per window plus40 writes overlapping native deployment. In each overlap, six observations occur during maintenance and34 after recovery. Hello2/World1 mixed operation passes between windows. These are finite workloads with timestamps, not an unlimited availability guarantee.

The final assertion verifies Foundation/Hello/World2.0.0, clear maintenance, exact full original-history/configuration equality, request-to-history equality and duplicate refusal. It finds **369 history rows**, **369 detail rows** and **368 successful request IDs**. Repeating native World deployment executes **zero changesets**, and the same counts and retained originals pass again. [Fresh final assertions](tests/migration-final-preservation.log) and [repeat](tests/migration-repeat-preservation.log) retain the results.

![Fresh migrated component versions.](screenshots/migration-installed-components-readable.png)

![Preserved Hello configuration.](screenshots/migration-preserved-hello-config.png)

![Preserved World configuration.](screenshots/migration-preserved-world-config.png)

In the running app, open **Installed components**, inspect both configuration reports and open **Greeting history**. To see the original rows, click **Greeting Id** then **Sort Ascending**. Read the original IDs1–4, including **Legacy E29 arbitrary text**. These inspections create no new greetings.

![Original IDs1–4 in the actual ascending migrated history.](screenshots/migration-original-history.png)

**Checkpoint:** the application, native deployment journals and exact data assertions agree. Historical E.29 results remain context; the E.30 logs describe this fresh target and workload.

## Recover from the observed failures

When a required check is red, leave merging disabled, read its actual log, correct the source and revalidate the changed candidate. The original feature's whitespace error proves the Oracle assertion can fail. The later frozen-release check initially looked only at `next`; native restaging restores that coverage. The return-path check preserves SQLcl's protected-branch refusal and moves qualification to a disposable candidate branch with the same commit, rather than weakening the protected-branch configuration.

The local fixture retry initially reused nested container copies, so its expected diagnostic marker remained absent. Fresh per-run container directories and enabling server output after the container switch make the executed 2.x contract explicit. SQL exceptions remain fatal. The initial companion 1.x fixture interpretation is invalidated and corrected in partner PR3. A reused old fixed-ID preservation script also correctly refused a duplicate on the already completed E.29 target; the fresh E.30 migration uses its own owned target and invokes its final writes once.

The `help project` convenience call opened SQLcl's help pager and reached its bounded timeout. Oracle's [PROJECT command reference](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.4/sqcug/project.html) and successful native invocations supplied the supported syntax. That help timeout neither proves a deployment failure nor waives a native check.

## Cleanup and the retained handover

<div id="cleanup" class="chapter-anchor-alias" aria-hidden="true"></div>

Close browser report tabs without another form submission. In VS Code, keep Terminal B open through [target cleanup](#run-target-cleanup) after each fresh native replay. When finished, close the integrated terminals with their trash controls. Open the Command Palette and choose **Workspaces: Close Workspace**. Close its Welcome tab if it opens. Do not drop shared schemas, remove the retained credential record or clean another sprint's artifacts. The clone is disposable only after you confirm it has no unpushed work; deleting it is unnecessary for this lesson.

::: {.vscode}

![Closing the terminal preserves the owned training folder.](screenshots/vscode-terminal-closed.png)

![Choose the actual Workspaces: Close Workspace command.](screenshots/vscode-close-workspace-command.png)

![The isolated window has no open folder or terminal after cleanup.](screenshots/vscode-workspace-closed.png)

:::

The [offline gallery](screenshots/index.html) links observations to requirements and execution records. The [conversation archive](chat/index.html) preserves accessible actual requests/responses and separate tools with explicit cutoff/truncation limits. The [demonstration](sprint_E.30_increment_demo.md) and matching deck present the same journey. [SRS](../../docs/srs.md) owns acceptance, [architecture](../../docs/architecture.md) owns technology responsibilities, and [PLAN](../../PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases) owns sprint scope.

## Maintainer native sequence and complete SQL source

::: {.vscode}

Keep Terminal A in `foundation1`. In the same VS Code window, open the Command Palette and choose **Terminal: Create New Terminal (With Profile)**. Select Bash and use the new terminal as **Terminal B**. Use **Terminal: Rename** to label it `E30 Native` if both terminals are listed as Bash. An untouched full or sparse APEX_CICD progress checkout can be used here.

:::

In Terminal B, identify the APEX_CICD progress checkout before creating any replay files. Paste the block, then enter the absolute checkout path at the prompt. You can use the setup checkout created in the Foundation prerequisites. Its default path is `$HOME/apex-cicd-training-progress`. Enter the expanded path.

```bash
read -r -p 'Absolute path to the APEX_CICD progress checkout: ' E30_PROGRESS_CHECKOUT
```

The next block checks the origin and prints the expected project name. If it refuses the path, select the progress checkout in Terminal B.

Use **Terminal B in the APEX_CICD progress checkout** for the native operations below. Begin with repository discovery rather than a hard-coded home path. If this is the sparse progress checkout acquired in E.29, expand it to include the E.30 helpers and SQL inputs before continuing; the file checks below verify that acquisition. The fresh replay creates a private directory outside the progress checkout for role inputs and logs. Never copy that file or the retained e1 record into scratch, logs, screenshots or GitHub jobs. GitHub uses its declared repository secret and generated `RUNNER_TEMP` files instead.

```bash
set -e
E30_ROOT="$(git -C "${E30_PROGRESS_CHECKOUT:?Select the APEX_CICD progress checkout}" rev-parse --show-toplevel)"
E30_ORIGIN="$(git -C "$E30_ROOT" remote get-url origin)"
case "${E30_ORIGIN%.git}" in
  https://github.com/rstyczynski/APEX_CICD|git@github.com:rstyczynski/APEX_CICD) printf '%s\n' 'Verified APEX_CICD progress checkout' ;;
  *) printf '%s\n' 'Open the APEX_CICD progress checkout in Terminal B' >&2; exit 1 ;;
esac
cd "$E30_ROOT"
if test "$(git config --bool core.sparseCheckout)" = true; then
  if test "$(git config --bool core.sparseCheckoutCone)" = true; then
    git sparse-checkout add sprint-work/E.29 sprint-work/E.30 progress/E.29/tests progress/E.30/tests docs/training/scripts
  else
    git sparse-checkout add '/sprint-work/E.29/' '/sprint-work/E.30/' '/progress/E.29/tests/' '/progress/E.30/tests/' '/docs/training/scripts/'
  fi
fi
test -f sprint-work/E.29/prepare_replay.py
test -f sprint-work/E.30/native.py
test -f progress/E.29/tests/qualified-foundation-traffic.sql
test -f progress/E.30/tests/deploy.sql
test -f docs/training/scripts/cleanup_target.py
E30_RUN="$(mktemp -d "${TMPDIR:-/tmp}/e30-lesson.XXXXXX")"
chmod 700 "$E30_RUN"
mkdir "$E30_RUN/logs"
printf '%s\n' "$E30_ROOT" > "$E30_RUN/progress-root"
```

With the tool cache path exported in Terminal B, check the lab from the progress checkout before provisioning any target.

```bash
bash docs/training/scripts/setup-apex-lab.sh --check
```

Continue when you see `APEX_TRAINING_LAB_READY`. If the check refuses, use the [shared lab readiness instructions](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/#apex-lab-check). Each native route creates its own private role input.

The one-invocation helper verifies SQLcl's actual release/build and `.dbtools` metadata, opens one private SQLcl script/home, connects the selected role, executes the displayed SQL and records redacted output. It refuses native diagnostics and removes its transient files. It does not sequence a delivery pipeline. GitHub Actions shows job/step dependencies and SQLcl PROJECT performs the native operations. The following source is synchronized with the executed files. Existing completed targets should use the read-only inspection commands, not repeat one-time seeds or fixed request IDs.

## Provision a local Podman authoring clone

For the runnable export, stage, verify, release and package sequence, follow the [local authoring replay](sprint_E.30_author_replay.html). It uses app 830003 and its own temporary clone. Complete its cleanup before starting either deployment route below so the Oracle Free lab can reuse capacity.

For the complete reproducible command order, follow the [local authoring replay](sprint_E.30_author_replay.html). It includes source commits before native staging and final cleanup.

The authoring replay provisioner creates a disposable E30_AUTHOR_REPLAY schema
and app 830003 in the existing E1_DEV_C workspace on apex-cicd/apex-db. It
leaves the original E29_AUTHOR account intact. It clones the immutable native
baseline, verifies the release ZIP, selects the new schema in project metadata
without changing the SQLcl pin, and deploys through native SQLcl PROJECT. It
then verifies a real connection as the generated author account.

The provisioner generates the password itself. Its clone-local
`.tutorial-local/role-input.json` is mode 0600 under a mode-0700 directory and
excluded through that clone's `.git/info/exclude`; it must never be committed.
This clone-local transient input location is explicitly authorized by the
Product Owner and is not the retired `.local-apex` settings/credential store.
The script prints paths and nonsecret identity results, never the password.
It refuses schema/application collisions rather than resetting an account.
The complete provisioning SQL is the existing E.29 `provision` function; the
one-invocation deploy wrapper and connection check are native SQLcl calls.

The provisioner executes this complete platform-provisioning SQL using its fixed replay schema/application, existing workspace and generated password. Braced names are substitutions made in memory; no password is supplied in the terminal. The preflight rejects existing users/apps before creation.

```sql
set echo off verify off heading off feedback off
whenever sqlerror exit failure rollback
alter session set container=FREEPDB1;
declare
    matches number;
begin
    select count(*) into matches from dba_users where username = '{schema}';
    if matches <> 0 then raise_application_error(-20401, 'Training schema already exists'); end if;
    select count(*) into matches from apex_applications where application_id = {app_id};
    if matches <> 0 then raise_application_error(-20402, 'Training application already exists'); end if;
    select count(*) into matches from apex_workspaces where workspace = '{workspace}';
    if matches <> 1 then raise_application_error(-20403, 'Expected training workspace unavailable'); end if;
end;
/
create user {schema} identified by "{password}" quota 200m on users;
grant create session, create table, create view, create sequence, create procedure,
      create trigger, create type, create synonym to {schema};
grant execute on sys.dbms_lock to {schema};
begin apex_instance_admin.add_schema(p_workspace => '{workspace}', p_schema => '{schema}'); end;
/
prompt FRESH_TRAINING_TARGET_PREPARED
exit
```

The deploy wrapper then executes the native package installation, followed by the identity check below. The helper supplies the nonsecret mapping and verified ZIP as positional arguments.

```sql
set define on
define DEFAULTS_FILE = '&1'
project deploy -file &2
```

```sql
set serveroutput on
begin
  if user <> 'E30_AUTHOR_REPLAY' then
    raise_application_error(-20460, 'Wrong author schema');
  end if;
  dbms_output.put_line('E30_AUTHOR_CONNECTION_PASS');
end;
/
select application_id,owner from apex_applications where application_id=830003;
```

The companion’s preparation block invokes this provisioner once and sets the exact role input it generated. The companion uses `E30_AUTHOR_REPLAY` for native export. It also supplies the matching cleanup command after both authoring archives have been verified.

## Prepare the recorded native inputs on this prepared host

Use Terminal B in the APEX_CICD progress checkout after the shared lab readiness check above. Complete one route and clean up its app and schema before provisioning the other. If APEX import reports ORA-12954, stop and retain the failing log. Clean up only the owned fresh target, then use an authorized lab with sufficient capacity for a new replay.

The acquisition block creates the scratch checkout used in the original authoring examples and separate checkouts at the corrected patch, minor, baseline and migration tags. GitHub release downloads contain the native ZIP, checksum and source marker. The verifier checks the complete ZIP inventory and bytes against the tag. Run this in a fresh progress checkout, with project setup and no existing scratch clones or downloaded copies at these paths.

```bash
E30_ROOT="$(git rev-parse --show-toplevel)"
cd "$E30_ROOT"
mkdir -p .local-apex
mkdir .local-apex/e30
printf '%s\n' "$E30_RUN" > .local-apex/e30/.e30-replay-owner
mkdir .local-apex/e30/downloaded
git clone https://github.com/rstyczynski/APEX_CICD_E.30.git .local-apex/e30/foundation1
git clone https://github.com/rstyczynski/APEX_CICD_E.30_Foundation_2x.git .local-apex/e30/foundation2

git clone --branch training-bug69-patch --single-branch "https://github.com/rstyczynski/APEX_CICD_E.30.git" ".local-apex/e30/patch-release"
gh release download training-bug69-patch -R rstyczynski/APEX_CICD_E.30 -D ".local-apex/e30/downloaded/patch"
test "$(cat ".local-apex/e30/downloaded/patch/SOURCE_SHA")" = "$(git -C ".local-apex/e30/patch-release" rev-parse 'training-bug69-patch^{commit}')"
(cd ".local-apex/e30/downloaded/patch" && shasum -a 256 -c SHA256SUMS)
python3 sprint-work/E.30/verify_artifact.py ".local-apex/e30/patch-release" training-bug69-patch ".local-apex/e30/downloaded/patch/e30-patch-bug69-1.2.2.zip" ".local-apex/e30/downloaded/patch/verified.json"

git clone --branch training-bug69-minor --single-branch "https://github.com/rstyczynski/APEX_CICD_E.30.git" ".local-apex/e30/minor-release"
gh release download training-bug69-minor -R rstyczynski/APEX_CICD_E.30 -D ".local-apex/e30/downloaded/minor"
test "$(cat ".local-apex/e30/downloaded/minor/SOURCE_SHA")" = "$(git -C ".local-apex/e30/minor-release" rev-parse 'training-bug69-minor^{commit}')"
(cd ".local-apex/e30/downloaded/minor" && shasum -a 256 -c SHA256SUMS)
python3 sprint-work/E.30/verify_artifact.py ".local-apex/e30/minor-release" training-bug69-minor ".local-apex/e30/downloaded/minor/e30-minor-bug69-1.3.1.zip" ".local-apex/e30/downloaded/minor/verified.json"

git clone --branch training-bug69-legacy --single-branch "https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git" ".local-apex/e30/native-baseline"
gh release download training-bug69-legacy -R rstyczynski/APEX_CICD_E.29_Foundation_2x -D ".local-apex/e30/downloaded/baseline"
test "$(cat ".local-apex/e30/downloaded/baseline/SOURCE_SHA")" = "$(git -C ".local-apex/e30/native-baseline" rev-parse 'training-bug69-legacy^{commit}')"
(cd ".local-apex/e30/downloaded/baseline" && shasum -a 256 -c SHA256SUMS)
python3 sprint-work/E.30/verify_artifact.py ".local-apex/e30/native-baseline" training-bug69-legacy ".local-apex/e30/downloaded/baseline/e29-baseline-bug69-1.1.4.zip" ".local-apex/e30/downloaded/baseline/verified.json"

git clone --branch training-bug69-foundation --single-branch "https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git" ".local-apex/e30/regression-foundation"
gh release download training-bug69-foundation -R rstyczynski/APEX_CICD_E.29_Foundation_2x -D ".local-apex/e30/downloaded/foundation"
test "$(cat ".local-apex/e30/downloaded/foundation/SOURCE_SHA")" = "$(git -C ".local-apex/e30/regression-foundation" rev-parse 'training-bug69-foundation^{commit}')"
(cd ".local-apex/e30/downloaded/foundation" && shasum -a 256 -c SHA256SUMS)
python3 sprint-work/E.30/verify_artifact.py ".local-apex/e30/regression-foundation" training-bug69-foundation ".local-apex/e30/downloaded/foundation/e29-foundation-bug69-2.0.2.zip" ".local-apex/e30/downloaded/foundation/verified.json"

git clone --branch training-bug69-hello --single-branch "https://github.com/rstyczynski/APEX_CICD_E.29.git" ".local-apex/e30/regression-hello"
gh release download training-bug69-hello -R rstyczynski/APEX_CICD_E.29 -D ".local-apex/e30/downloaded/hello"
test "$(cat ".local-apex/e30/downloaded/hello/SOURCE_SHA")" = "$(git -C ".local-apex/e30/regression-hello" rev-parse 'training-bug69-hello^{commit}')"
(cd ".local-apex/e30/downloaded/hello" && shasum -a 256 -c SHA256SUMS)
python3 sprint-work/E.30/verify_artifact.py ".local-apex/e30/regression-hello" training-bug69-hello ".local-apex/e30/downloaded/hello/e29-hello-bug69-2.0.1.zip" ".local-apex/e30/downloaded/hello/verified.json"

git clone --branch training-bug69-world --single-branch "https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git" ".local-apex/e30/regression-world"
gh release download training-bug69-world -R rstyczynski/APEX_CICD_E.29_Foundation_2x -D ".local-apex/e30/downloaded/world"
test "$(cat ".local-apex/e30/downloaded/world/SOURCE_SHA")" = "$(git -C ".local-apex/e30/regression-world" rev-parse 'training-bug69-world^{commit}')"
(cd ".local-apex/e30/downloaded/world" && shasum -a 256 -c SHA256SUMS)
python3 sprint-work/E.30/verify_artifact.py ".local-apex/e30/regression-world" training-bug69-world ".local-apex/e30/downloaded/world/e29-world-bug69-2.0.3.zip" ".local-apex/e30/downloaded/world/verified.json"
```

### Explain target preparation and baseline deployment

The E.29 preparation helper checks for an unused schema and application ID before creating a dedicated role in the training workspace. Its default `e30-patch` and `e30-migration` profiles match the two mappings printed below. For a fresh replay choose only the target for the selected route. The baseline invocation uses native PROJECT with the checksum-verified E.29 legacy ZIP and its matching tag checkout. Keep the two targets and private input paths separate.

The native deployment uses the nonsecret mapping and verified ZIP. Choose [Fresh patch and minor replay](#fresh-patch-and-minor-replay) or [Fresh migration regression](#fresh-migration-regression-sql-in-execution-order). Each route provisions a dedicated role, deploys its baseline and then runs its own checks.



<!-- GENERATED EXECUTION SOURCE -->

## Native deployment mappings and SQL

<div id="native-deployment-mapping-and-package-identity" class="chapter-anchor-alias" aria-hidden="true"></div>

The two mappings select different training owners and application IDs. Native PROJECT applies each verified ZIP using the selected mapping. The complete generic SQL and both mappings are shown here before their use.

### patch-mapping.properties

```properties
apex.829001.schema:E30_PATCH
apex.829001.workspace:E1_DEV_C
apex.829001.appId:830001
apex.829001.alias:E30-PATCH
```

### migration-mapping.properties

```properties
apex.829001.schema:E30_MIGRATION
apex.829001.workspace:E1_DEV_C
apex.829001.appId:830002
apex.829001.alias:E30-MIGRATION
```

### Source: deploy.sql

This is the complete executed SQL file `progress/E.30/tests/deploy.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set define on
define DEFAULTS_FILE = '&1'
project deploy -file &2
```
## Fresh patch and minor replay

<div id="native-patch-source-and-observed-deployment" class="chapter-anchor-alias" aria-hidden="true"></div>

Provision only the selected target in this shell. The E.29 preparation helper
checks the schema, application ID and workspace, then writes this run’s role
input. Native PROJECT installs the verified baseline using the corresponding
mapping. Read the [provisioning SQL in the E.29 replay helper](../../sprint-work/E.29/prepare_replay.py).

```bash
export E29_TRANSIENT_INPUT="$E30_RUN/patch.json"
python3 sprint-work/E.29/prepare_replay.py e30-patch
python3 sprint-work/E.30/native.py .local-apex/e30/native-baseline progress/E.30/tests/deploy.sql "$E30_RUN/logs/patch-baseline.log" --role e30_patch --sql-argument "$E30_ROOT/progress/E.30/tests/patch-mapping.properties" --sql-argument "$E30_ROOT/.local-apex/e30/downloaded/baseline/e29-baseline-bug69-1.1.4.zip"
```

Open app 830001 and observe **Create greeting** and the original **Hello World** row. Save the original history and both configurations before the update. These one-time snapshots define the comparisons after both releases.

### Source: patch-preserve.sql

This is the complete executed SQL file `progress/E.30/tests/patch-preserve.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set serveroutput on
create table e30_preserved_history as select * from greeting_history;
create table e30_preserved_hello_cfg as select * from hello_config;
create table e30_preserved_world_cfg as select * from world_config;
select application_id,owner,alias from apex_applications where application_id=830001;
select page_title from apex_application_pages where application_id=830001 and page_id=1;
select label from apex_application_page_buttons where application_id=830001 and page_id=1 and button_name='CREATE_GREETING';
select greeting_id,greeting_text from greeting_history order by greeting_id;
```

Run the displayed SQL as `e30_patch`. Inspect the result before continuing.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/native-baseline progress/E.30/tests/patch-preserve.sql "$E30_RUN/logs/patch-preserve-before.log" --role e30_patch
```

Deploy the verified patch package with the displayed patch mapping and SQL.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/patch-release progress/E.30/tests/deploy.sql "$E30_RUN/logs/native-patch-candidate-deploy.log" --role e30_patch --sql-argument "$E30_ROOT/progress/E.30/tests/patch-mapping.properties" --sql-argument "$E30_ROOT/.local-apex/e30/downloaded/patch/e30-patch-bug69-1.2.2.zip"
```

Prepare the optional entries once without changing the configured defaults.

### Source: patch-choices.sql

This is the complete executed SQL file `progress/E.30/tests/patch-choices.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set serveroutput on
insert into hello_entries(entry_text) values('Hello E30');
insert into world_entries(entry_text) values('World release');
commit;
select entry_id,entry_text from hello_entries order by entry_id;
select entry_id,entry_text from world_entries order by entry_id;
select format_message(' World ') native_trim_result from dual;
```

Run the displayed SQL as `e30_patch`. Inspect the result before continuing.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/patch-release progress/E.30/tests/patch-choices.sql "$E30_RUN/logs/patch-choices.log" --role e30_patch
```

Follow [the application walkthrough](#observe-the-actual-application-and-saved-greeting) in app 830001. Submit **Hello E30 World release** once and refresh Greeting history. Then run the read-only check below.

### Source: patch-browser-readback.sql

This is the complete executed SQL file `progress/E.30/tests/patch-browser-readback.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set serveroutput on
select greeting_id,greeting_text from greeting_history order by greeting_id;
declare n number;begin
 if format_message(' World ')<>'Hello World' then raise_application_error(-20410,'native trim failed');end if;
 select count(*) into n from greeting_history where greeting_text='Hello E30 World release';
 if n<>1 then raise_application_error(-20411,'browser exact readback');end if;
 select count(*) into n from greeting_history;
 if n<>2 then raise_application_error(-20412,'unexpected history count');end if;
 select count(*) into n from (select * from e30_preserved_history minus select * from greeting_history);
 if n<>0 then raise_application_error(-20413,'original history changed');end if;
 select count(*) into n from ((select * from e30_preserved_hello_cfg minus select * from hello_config) union all(select * from hello_config minus select * from e30_preserved_hello_cfg));
 if n<>0 then raise_application_error(-20414,'Hello config changed');end if;
 select count(*) into n from ((select * from e30_preserved_world_cfg minus select * from world_config) union all(select * from world_config minus select * from e30_preserved_world_cfg));
 if n<>0 then raise_application_error(-20415,'World config changed');end if;
 select count(*) into n from apex_application_page_buttons where application_id=830001 and page_id=1 and button_name='CREATE_GREETING' and label='Save partner greeting';
 if n<>1 then raise_application_error(-20416,'transferred page control missing');end if;
 dbms_output.put_line('E30_NATIVE_PATCH_SINGLE_BROWSER_GREETING_AND_PRESERVATION_PASS');
end;
/
```

Run the displayed SQL as `e30_patch`. Inspect the result before continuing.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/patch-release progress/E.30/tests/patch-browser-readback.sql "$E30_RUN/logs/patch-browser-readback.log" --role e30_patch
```

### Deploy and verify the minor

<div id="native-minor-source-and-boundaries" class="chapter-anchor-alias" aria-hidden="true"></div>

Apply the verified minor ZIP to the same patch target. Native PROJECT installs the prerequisite and dependent formatter. Check the 80/81 character boundary, original and browser history, and both configurations.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/minor-release progress/E.30/tests/deploy.sql "$E30_RUN/logs/native-minor-candidate-deploy.log" --role e30_patch --sql-argument "$E30_ROOT/progress/E.30/tests/patch-mapping.properties" --sql-argument "$E30_ROOT/.local-apex/e30/downloaded/minor/e30-minor-bug69-1.3.1.zip"
```

### Source: minor-readback.sql

This is the complete executed SQL file `progress/E.30/tests/minor-readback.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set serveroutput on
begin
 if greeting_limit<>80 then raise_application_error(-20420,'native limit mismatch');end if;
 if format_message(rpad('x',80,'x'))<>'Hello '||rpad('x',80,'x') then raise_application_error(-20421,'80 boundary failed');end if;
 begin
  if format_message(rpad('x',81,'x')) is not null then raise_application_error(-20422,'81 accepted');end if;
 exception when others then if sqlcode<>-20106 then raise;end if;end;
 dbms_output.put_line('E30_NATIVE_MINOR_80_ACCEPTED_81_REJECTED_PASS');
end;
/
set serveroutput on
select greeting_id,greeting_text from greeting_history order by greeting_id;
declare n number;begin
 if format_message(' World ')<>'Hello World' then raise_application_error(-20410,'native trim failed');end if;
 select count(*) into n from greeting_history where greeting_text='Hello E30 World release';
 if n<>1 then raise_application_error(-20411,'browser exact readback');end if;
 select count(*) into n from greeting_history;
 if n<>2 then raise_application_error(-20412,'unexpected history count');end if;
 select count(*) into n from (select * from e30_preserved_history minus select * from greeting_history);
 if n<>0 then raise_application_error(-20413,'original history changed');end if;
 select count(*) into n from ((select * from e30_preserved_hello_cfg minus select * from hello_config) union all(select * from hello_config minus select * from e30_preserved_hello_cfg));
 if n<>0 then raise_application_error(-20414,'Hello config changed');end if;
 select count(*) into n from ((select * from e30_preserved_world_cfg minus select * from world_config) union all(select * from world_config minus select * from e30_preserved_world_cfg));
 if n<>0 then raise_application_error(-20415,'World config changed');end if;
 select count(*) into n from apex_application_page_buttons where application_id=830001 and page_id=1 and button_name='CREATE_GREETING' and label='Save partner greeting';
 if n<>1 then raise_application_error(-20416,'transferred page control missing');end if;
 dbms_output.put_line('E30_NATIVE_PATCH_SINGLE_BROWSER_GREETING_AND_PRESERVATION_PASS');
end;
/
```

Run the displayed SQL as `e30_patch`. Inspect the result before continuing.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/minor-release progress/E.30/tests/minor-readback.sql "$E30_RUN/logs/minor-readback.log" --role e30_patch
```

Run [target cleanup](#run-target-cleanup) after the minor check before provisioning the migration target. Keep the verified downloads for the migration.

## Fresh migration regression SQL in execution order

Use the already verified E.29 baseline, Foundation, Hello and World packages. Run the independent maintenance windows in order. A background SQLcl invocation sends traffic during each native deployment. The checks require completion of both processes and pre- and post-cutover samples in each consumer window.

Provision only the selected target in this shell. The E.29 preparation helper
checks the schema, application ID and workspace, then writes this run’s role
input. Native PROJECT installs the verified baseline using the corresponding
mapping. Read the [provisioning SQL in the E.29 replay helper](../../sprint-work/E.29/prepare_replay.py).

```bash
export E29_TRANSIENT_INPUT="$E30_RUN/migration.json"
python3 sprint-work/E.29/prepare_replay.py e30-migration
python3 sprint-work/E.30/native.py .local-apex/e30/native-baseline progress/E.30/tests/deploy.sql "$E30_RUN/logs/migration-baseline.log" --role e30_migration --sql-argument "$E30_ROOT/progress/E.30/tests/migration-mapping.properties" --sql-argument "$E30_ROOT/.local-apex/e30/downloaded/baseline/e29-baseline-bug69-1.1.4.zip"
```

### Source: migration-prepare.sql

This is the complete executed SQL file `progress/E.30/tests/migration-prepare.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set serveroutput on
select component,version from lab_components order by component;
select application_id,owner from apex_applications where application_id=830002;
begin
 hello_consumer('baseline-hello');world_consumer('baseline-world');
 e29_bridge.legacy_write('World','legacy-text-proof','Legacy E29 arbitrary text');commit;
 if e29_bridge.read_message('legacy-text-proof')<>'Legacy E29 arbitrary text' then raise_application_error(-20275,'legacy arbitrary-text behavior'); end if;
 dbms_output.put_line('QUALIFIED_LEGACY_1_1_ARBITRARY_TEXT_PASS');
end;
/
declare n number; begin
 select count(*) into n from user_objects where object_name='E29_GREETING_DETAILS';
 if n<>0 then raise_application_error(-20276,'new schema already present at 1.1 baseline'); end if;
 dbms_output.put_line('FOUNDATION_2_SCHEMA_ABSENT_AT_BASELINE');
end;
/

set serveroutput on
begin
 begin
  e29_bridge.template_write('Hello','must-not-exist','configured-greeting',sys.odcivarchar2list('Hello'));
  raise_application_error(-20277,'new API unexpectedly available at old Foundation');
 exception when others then
  if sqlcode<>-6550 or instr(upper(sqlerrm),'E29_FOUNDATION_V2')=0 then raise; end if;
  dbms_output.put_line('TEMPLATE_IMPLEMENTATION_ABSENT_AT_FOUNDATION_1_1');
 end;
end;
/
insert into hello_entries(entry_text) values('Hola');
insert into world_entries(entry_text) values('Mundo');
commit;

set serveroutput on
create table e29_preserved_history as select * from greeting_history;
create table e29_preserved_hello_config as select * from hello_config;
create table e29_preserved_world_config as select * from world_config;
select count(*) original_history_rows from e29_preserved_history;
select * from e29_preserved_hello_config;
select * from e29_preserved_world_config;
```

Run the displayed SQL as `e30_migration`. Inspect the result before continuing.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/native-baseline progress/E.30/tests/migration-prepare.sql "$E30_RUN/logs/migration-prepare.log" --role e30_migration
```

### Source: qualified-foundation-traffic.sql

This is the complete executed SQL file `progress/E.29/tests/qualified-foundation-traffic.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set serveroutput on
begin
 for i in 1..40 loop
  hello_consumer('foundation-hello-'||i);commit;
  world_consumer('foundation-world-'||i);commit;
  if e29_bridge.read_message('foundation-hello-'||i)<>'Hello World' or e29_bridge.read_message('foundation-world-'||i)<>'Hello World' then raise_application_error(-20280,'legacy traffic during Foundation expansion'); end if;
  dbms_output.put_line('FOUNDATION_LEGACY_PAIR:'||i||':'||to_char(systimestamp,'YYYY-MM-DD HH24:MI:SS.FF'));
  dbms_session.sleep(.5);
 end loop;
end;
/
```

### Run traffic during the native foundation deployment

Start the displayed SQL in a background SQLcl invocation. In parallel use
PROJECT and the displayed migration mapping to apply the verified foundation
archive. Join the traffic process before continuing. Inspect both logs on failure.

```bash
(
  set -e
  python3 sprint-work/E.30/native.py .local-apex/e30/native-baseline progress/E.29/tests/qualified-foundation-traffic.sql "$E30_RUN/logs/migration-foundation-traffic.log" --role e30_migration &
  traffic_pid=$!
  deploy_status=0
  python3 sprint-work/E.30/native.py .local-apex/e30/regression-foundation progress/E.30/tests/deploy.sql "$E30_RUN/logs/migration-foundation-deploy.log" --role e30_migration --sql-argument "$E30_ROOT/progress/E.30/tests/migration-mapping.properties" --sql-argument "$E30_ROOT/.local-apex/e30/downloaded/foundation/e29-foundation-bug69-2.0.2.zip" || deploy_status=$?
  wait "$traffic_pid"
  test "$deploy_status" -eq 0
)
```

### Source: qualified-foundation-observe.sql

This is the complete executed SQL file `progress/E.29/tests/qualified-foundation-observe.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set serveroutput on
select component,version from lab_components order by component;
select component,version,maintenance from e29_consumers order by component;
select count(*) greeting_rows from greeting_history;
select count(*) representation_rows from e29_greeting_details;
declare n number; begin
 select count(*) into n from lab_components where component='Foundation' and version='2.0.0';
 if n<>1 then raise_application_error(-20281,'Foundation 2 not installed'); end if;
 select count(*) into n from e29_consumers where version='1.1.0' and maintenance=0;
 if n<>2 then raise_application_error(-20282,'consumer moved before its window'); end if;
 select count(*) into n from greeting_history h full outer join e29_greeting_details d on d.greeting_id=h.greeting_id where h.greeting_id is null or d.greeting_id is null or d.greeting_text<>h.greeting_text;
 if n<>0 then raise_application_error(-20283,'Foundation representations differ'); end if;
 select count(*) into n from (select * from e29_preserved_history minus select * from greeting_history);
 if n<>0 then raise_application_error(-20284,'Foundation changed original history'); end if;
 select count(*) into n from e29_requests where request_id like 'foundation-%' and contract='legacy';
 if n<>80 then raise_application_error(-20285,'legacy expansion workload incomplete'); end if;
 dbms_output.put_line('REAL_FOUNDATION_2_SCHEMA_API_EXPANSION_LEGACY_CONSUMERS_PASS');
end;
/
```

Run the displayed SQL as `e30_migration`. Inspect the result before continuing.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-foundation progress/E.29/tests/qualified-foundation-observe.sql "$E30_RUN/logs/migration-foundation-observe.log" --role e30_migration
```

### Source: qualified-typed-params.sql

This is the complete executed SQL file `progress/E.29/tests/qualified-typed-params.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set serveroutput on
declare hi number; wi number; n number; before_count number; begin
 select entry_id into hi from hello_entries where entry_text='Hola';
 select entry_id into wi from world_entries where entry_text='Mundo';
 select count(*) into before_count from greeting_history;
 begin
  e29_bridge.template_write('Hello','invalid-template-proof','unknown',sys.odcivarchar2list(to_char(hi),to_char(wi)));
  raise_application_error(-20286,'unknown template accepted');
 exception when others then if sqlcode<>-20271 then raise; end if; end;
 select count(*) into n from greeting_history;
 if n<>before_count then raise_application_error(-20287,'rejected template wrote history'); end if;
 e29_bridge.template_write('Hello','typed-parameter-proof','configured-greeting',sys.odcivarchar2list(to_char(hi),to_char(wi)));commit;
 if e29_bridge.read_message('typed-parameter-proof')<>'Hola Mundo' then raise_application_error(-20288,'structured inputs ignored'); end if;
 select count(*) into n from e29_requests r join e29_greeting_details d on r.greeting_id=d.greeting_id
 where r.request_id='typed-parameter-proof' and r.contract='template' and d.template_name='configured-greeting'
 and to_number(json_value(d.parameters_json,'$[0]'))=hi and to_number(json_value(d.parameters_json,'$[1]'))=wi;
 if n<>1 then raise_application_error(-20289,'structured representation missing'); end if;
 dbms_output.put_line('ACTUAL_STRUCTURED_PARAMETERS_RENDER_HOLA_MUNDO_PASS');
end;
/
```

Run the displayed SQL as `e30_migration`. Inspect the result before continuing.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-foundation progress/E.29/tests/qualified-typed-params.sql "$E30_RUN/logs/migration-typed-params.log" --role e30_migration
```

### Source: hello-window-start.sql

This is the complete executed SQL file `progress/E.29/tests/hello-window-start.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set serveroutput on
begin
 update e29_consumers set maintenance=1 where component='Hello' and version='1.1.0' and maintenance=0;
 if sql%rowcount<>1 then raise_application_error(-20229,'unexpected starting component state'); end if;
 commit;
end;
/
select component,version,maintenance,systimestamp observed_at from e29_consumers order by component;
begin begin hello_consumer('must-be-rejected-hello'); raise_application_error(-20230,'maintenance bypass'); exception when others then if sqlcode<>-20201 then raise; end if; dbms_output.put_line('MIGRATING_Hello_REJECTED_AS_EXPECTED'); end; end;
/
```

Run the displayed SQL as `e30_migration`. Inspect the result before continuing.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-foundation progress/E.29/tests/hello-window-start.sql "$E30_RUN/logs/migration-hello-window-start.log" --role e30_migration
```

### Source: hello-interrupt.sql

This is the complete executed SQL file `progress/E.29/tests/hello-interrupt.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
update e29_consumers set version='2.0.0' where component='Hello';
insert into e29_migrations values('Hello','partial');
prompt E29_EXPECTED_HELLO_INTERRUPTION
exit failure rollback
```

The child SQLcl invocation must exit with its intentional interruption marker. Then run the independent rollback assertion.

```bash
python3 sprint-work/E.30/expected_interrupt.py hello --log "$E30_RUN/logs/migration-hello-interruption.log"
```

### Source: hello-recovery.sql

This is the complete executed SQL file `progress/E.29/tests/hello-recovery.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set serveroutput on
declare n number; begin
 select count(*) into n from e29_consumers where component='Hello' and version='1.1.0' and maintenance=1;
 if n<>1 then raise_application_error(-20231,'interrupted route escaped rollback'); end if;
 select count(*) into n from e29_migrations where component='Hello';
 if n<>0 then raise_application_error(-20232,'partial journal escaped rollback'); end if;
 dbms_output.put_line('E29_HELLO_INTERRUPTION_ROLLBACK_PASS');
end;
/
```

Run the displayed SQL as `e30_migration`. Inspect the result before continuing.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-foundation progress/E.29/tests/hello-recovery.sql "$E30_RUN/logs/migration-hello-rollback.log" --role e30_migration
```

### Source: traffic-during-hello.sql

This is the complete executed SQL file `progress/E.29/tests/traffic-during-hello.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set serveroutput on
begin
 for i in 1..100 loop
  world_consumer('during-hello-'||to_char(i));
  if e29_bridge.read_message('during-hello-'||to_char(i))<>'Hello World' then raise_application_error(-20233,'unaffected readback'); end if;
  commit;
  dbms_output.put_line('UNAFFECTED:World:'||i||':'||to_char(systimestamp,'YYYY-MM-DD HH24:MI:SS.FF'));
  dbms_session.sleep(.5);
 end loop;
end;
/
```

Run the displayed SQL as `e30_migration`. Inspect the result before continuing.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-foundation progress/E.29/tests/traffic-during-hello.sql "$E30_RUN/logs/migration-hello-traffic.log" --role e30_migration
```

### Source: traffic-native-hello.sql

This is the complete executed SQL file `progress/E.29/tests/traffic-native-hello.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set serveroutput on
begin
 for i in 1..40 loop
  declare m number; v varchar2(20); begin
   select maintenance,version into m,v from e29_consumers where component='Hello';
   world_consumer('native-hello-'||i);
   if e29_bridge.read_message('native-hello-'||i)<>'Hello World' then raise_application_error(-20234,'native-deploy overlap readback'); end if;
   commit;
   dbms_output.put_line('NATIVE_OVERLAP:World:'||i||':'||m||':'||v||':'||to_char(systimestamp,'YYYY-MM-DD HH24:MI:SS.FF'));
  end;
  dbms_session.sleep(.5);
 end loop;
end;
/
```

### Run traffic during the native hello deployment

Start the displayed SQL in a background SQLcl invocation. In parallel use
PROJECT and the displayed migration mapping to apply the verified hello
archive. Join the traffic process before continuing. Inspect both logs on failure.

```bash
(
  set -e
  python3 sprint-work/E.30/native.py .local-apex/e30/regression-foundation progress/E.29/tests/traffic-native-hello.sql "$E30_RUN/logs/migration-native-hello-traffic.log" --role e30_migration &
  traffic_pid=$!
  deploy_status=0
  python3 sprint-work/E.30/native.py .local-apex/e30/regression-hello progress/E.30/tests/deploy.sql "$E30_RUN/logs/migration-hello-deploy.log" --role e30_migration --sql-argument "$E30_ROOT/progress/E.30/tests/migration-mapping.properties" --sql-argument "$E30_ROOT/.local-apex/e30/downloaded/hello/e29-hello-bug69-2.0.1.zip" || deploy_status=$?
  wait "$traffic_pid"
  test "$deploy_status" -eq 0
  grep -Eq '^NATIVE_OVERLAP:World:[0-9]+:1:1[.]1[.]0:' "$E30_RUN/logs/migration-native-hello-traffic.log"
  grep -Eq '^NATIVE_OVERLAP:World:[0-9]+:0:2[.]0[.]0:' "$E30_RUN/logs/migration-native-hello-traffic.log"
)
```

### Source: migration-mixed-world-window.sql

This is the complete executed SQL file `progress/E.30/tests/migration-mixed-world-window.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set serveroutput on
select component,version,maintenance,systimestamp observed_at from e29_consumers order by component;
declare n number; begin
 select count(*) into n from e29_consumers where maintenance=0 and ((component='Hello' and version='2.0.0') or(component='World' and version='1.1.0'));
 if n<>2 then raise_application_error(-20240,'mixed installed versions missing'); end if;
 hello_consumer('mixed-hello');world_consumer('mixed-world');commit;
 if e29_bridge.read_message('mixed-hello')<>'Hello World' or e29_bridge.read_message('mixed-world')<>'Hello World' then raise_application_error(-20241,'mixed readback'); end if;
 select count(*) into n from e29_requests where (request_id='mixed-hello' and contract='template') or(request_id='mixed-world' and contract='legacy');
 if n<>2 then raise_application_error(-20242,'mixed API paths not observed'); end if;
 dbms_output.put_line('E29_MIXED_2_AND_1_1_READ_WRITE_PASS');
end;
/

set serveroutput on
begin
 update e29_consumers set maintenance=1 where component='World' and version='1.1.0' and maintenance=0;
 if sql%rowcount<>1 then raise_application_error(-20229,'unexpected starting component state'); end if;
 commit;
end;
/
select component,version,maintenance,systimestamp observed_at from e29_consumers order by component;
begin begin world_consumer('must-be-rejected-world'); raise_application_error(-20230,'maintenance bypass'); exception when others then if sqlcode<>-20201 then raise; end if; dbms_output.put_line('MIGRATING_World_REJECTED_AS_EXPECTED'); end; end;
/
```

Run the displayed SQL as `e30_migration`. Inspect the result before continuing.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-hello progress/E.30/tests/migration-mixed-world-window.sql "$E30_RUN/logs/migration-mixed-world-window.log" --role e30_migration
```

### Source: world-interrupt.sql

This is the complete executed SQL file `progress/E.29/tests/world-interrupt.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
update e29_consumers set version='2.0.0' where component='World';
insert into e29_migrations values('World','partial');
prompt E29_EXPECTED_WORLD_INTERRUPTION
exit failure rollback
```

The child SQLcl invocation must exit with its intentional interruption marker. Then run the independent rollback assertion.

```bash
python3 sprint-work/E.30/expected_interrupt.py world --log "$E30_RUN/logs/migration-world-interruption.log"
```

### Source: world-recovery.sql

This is the complete executed SQL file `progress/E.29/tests/world-recovery.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set serveroutput on
declare n number; begin
 select count(*) into n from e29_consumers where component='World' and version='1.1.0' and maintenance=1;
 if n<>1 then raise_application_error(-20231,'interrupted route escaped rollback'); end if;
 select count(*) into n from e29_migrations where component='World';
 if n<>0 then raise_application_error(-20232,'partial journal escaped rollback'); end if;
 dbms_output.put_line('E29_WORLD_INTERRUPTION_ROLLBACK_PASS');
end;
/
```

Run the displayed SQL as `e30_migration`. Inspect the result before continuing.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-hello progress/E.29/tests/world-recovery.sql "$E30_RUN/logs/migration-world-rollback.log" --role e30_migration
```

### Source: traffic-during-world.sql

This is the complete executed SQL file `progress/E.29/tests/traffic-during-world.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set serveroutput on
begin
 for i in 1..100 loop
  hello_consumer('during-world-'||to_char(i));
  if e29_bridge.read_message('during-world-'||to_char(i))<>'Hello World' then raise_application_error(-20233,'unaffected readback'); end if;
  commit;
  dbms_output.put_line('UNAFFECTED:Hello:'||i||':'||to_char(systimestamp,'YYYY-MM-DD HH24:MI:SS.FF'));
  dbms_session.sleep(.5);
 end loop;
end;
/
```

Run the displayed SQL as `e30_migration`. Inspect the result before continuing.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-hello progress/E.29/tests/traffic-during-world.sql "$E30_RUN/logs/migration-world-traffic.log" --role e30_migration
```

### Source: traffic-native-world.sql

This is the complete executed SQL file `progress/E.29/tests/traffic-native-world.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set serveroutput on
begin
 for i in 1..40 loop
  declare m number; v varchar2(20); begin
   select maintenance,version into m,v from e29_consumers where component='World';
   hello_consumer('native-world-'||i);
   if e29_bridge.read_message('native-world-'||i)<>'Hello World' then raise_application_error(-20234,'native-deploy overlap readback'); end if;
   commit;
   dbms_output.put_line('NATIVE_OVERLAP:Hello:'||i||':'||m||':'||v||':'||to_char(systimestamp,'YYYY-MM-DD HH24:MI:SS.FF'));
  end;
  dbms_session.sleep(.5);
 end loop;
end;
/
```

### Run traffic during the native world deployment

Start the displayed SQL in a background SQLcl invocation. In parallel use
PROJECT and the displayed migration mapping to apply the verified world
archive. Join the traffic process before continuing. Inspect both logs on failure.

```bash
(
  set -e
  python3 sprint-work/E.30/native.py .local-apex/e30/regression-hello progress/E.29/tests/traffic-native-world.sql "$E30_RUN/logs/migration-native-world-traffic.log" --role e30_migration &
  traffic_pid=$!
  deploy_status=0
  python3 sprint-work/E.30/native.py .local-apex/e30/regression-world progress/E.30/tests/deploy.sql "$E30_RUN/logs/migration-world-deploy.log" --role e30_migration --sql-argument "$E30_ROOT/progress/E.30/tests/migration-mapping.properties" --sql-argument "$E30_ROOT/.local-apex/e30/downloaded/world/e29-world-bug69-2.0.3.zip" || deploy_status=$?
  wait "$traffic_pid"
  test "$deploy_status" -eq 0
  grep -Eq '^NATIVE_OVERLAP:Hello:[0-9]+:1:1[.]1[.]0:' "$E30_RUN/logs/migration-native-world-traffic.log"
  grep -Eq '^NATIVE_OVERLAP:Hello:[0-9]+:0:2[.]0[.]0:' "$E30_RUN/logs/migration-native-world-traffic.log"
)
```

### Source: qualified-final-preservation.sql

This is the complete executed SQL file `progress/E.29/tests/qualified-final-preservation.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set serveroutput on
select component,version,maintenance from e29_consumers order by component;
select component,installed,version from lab_components order by component;
select component,version from e29_migrations order by component;
declare n number; before_count number; after_count number; begin
 select count(*) into n from lab_components where component='Foundation' and version='2.0.0';
 if n<>1 then raise_application_error(-20290,'Foundation version lost'); end if;
 select count(*) into n from greeting_history h full outer join e29_greeting_details d on d.greeting_id=h.greeting_id where h.greeting_id is null or d.greeting_id is null or h.greeting_text<>d.greeting_text;
 if n<>0 then raise_application_error(-20291,'dual representation mismatch'); end if;
 select count(*) into n from e29_consumers where version='2.0.0' and maintenance=0;
 if n<>2 then raise_application_error(-20250,'final consumer versions'); end if;
 select count(*) into n from (select * from e29_preserved_history minus select * from greeting_history);
 if n<>0 then raise_application_error(-20251,'original history changed'); end if;
 select count(*) into n from ((select * from e29_preserved_hello_config minus select * from hello_config) union all(select * from hello_config minus select * from e29_preserved_hello_config));
 if n<>0 then raise_application_error(-20252,'Hello configuration changed'); end if;
 select count(*) into n from ((select * from e29_preserved_world_config minus select * from world_config) union all(select * from world_config minus select * from e29_preserved_world_config));
 if n<>0 then raise_application_error(-20253,'World configuration changed'); end if;
 select count(*) into n from e29_requests r left join greeting_history h on h.greeting_id=r.greeting_id where h.greeting_id is null or h.greeting_text<>r.greeting_text or (r.request_id='typed-parameter-proof' and h.greeting_text<>'Hola Mundo') or (r.request_id='legacy-text-proof' and h.greeting_text<>'Legacy E29 arbitrary text') or (r.request_id not in ('typed-parameter-proof','legacy-text-proof') and h.greeting_text<>'Hello World');
 if n<>0 then raise_application_error(-20254,'successful request readback mismatch'); end if;
 select count(*) into n from (select greeting_id from e29_requests group by greeting_id having count(*)<>1);
 if n<>0 then raise_application_error(-20255,'multiple requests share a greeting'); end if;
 select count(*) into n from greeting_history h where not exists(select 1 from e29_preserved_history p where p.greeting_id=h.greeting_id) and not exists(select 1 from e29_requests r where r.greeting_id=h.greeting_id);
 if n<>0 then raise_application_error(-20256,'unattributed new greeting'); end if;
 select count(*) into n from e29_requests where request_id like 'during-hello-%';
 if n<>100 then raise_application_error(-20257,'World traffic lost'); end if;
 select count(*) into n from e29_requests where request_id like 'during-world-%';
 if n<>100 then raise_application_error(-20258,'Hello traffic lost'); end if;
 hello_consumer('final-hello');world_consumer('final-world');commit;
 select count(*) into before_count from greeting_history;
 begin hello_consumer('final-hello');raise_application_error(-20259,'duplicate accepted'); exception when others then if sqlcode<>-20202 then raise; end if; end;
 select count(*) into after_count from greeting_history;
 if before_count<>after_count then raise_application_error(-20260,'duplicate changed history'); end if;
 if e29_bridge.read_message('final-hello')<>'Hello World' or e29_bridge.read_message('final-world')<>'Hello World' then raise_application_error(-20261,'final readback'); end if;
 dbms_output.put_line('E29_EXACTLY_ONCE_PRESERVED_HISTORY_CONFIGURATION_PASS');
end;
/
select count(*) history_rows from greeting_history;
select count(*) successful_request_ids from e29_requests;
```

Run the displayed SQL as `e30_migration`. Inspect the result before continuing.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-world progress/E.29/tests/qualified-final-preservation.sql "$E30_RUN/logs/migration-final-preservation.log" --role e30_migration
```

Repeat only the already installed World package. Require zero changesets before the repeat observation.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-world progress/E.30/tests/deploy.sql "$E30_RUN/logs/migration-world-repeat-deploy.log" --role e30_migration --sql-argument "$E30_ROOT/progress/E.30/tests/migration-mapping.properties" --sql-argument "$E30_ROOT/.local-apex/e30/downloaded/world/e29-world-bug69-2.0.3.zip"
grep -Eq '^Run:[[:space:]]+0$' "$E30_RUN/logs/migration-world-repeat-deploy.log"
```

### Source: qualified-repeat-observe.sql

This is the complete executed SQL file `progress/E.29/tests/qualified-repeat-observe.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
set serveroutput on
select count(*) history_rows from greeting_history;
select count(*) successful_request_ids from e29_requests;
select count(*) representation_rows from e29_greeting_details;
declare n number; begin
 select count(*) into n from greeting_history;
 if n<>369 then raise_application_error(-20280,'repeat changed history');end if;
 select count(*) into n from e29_requests;
 if n<>368 then raise_application_error(-20281,'repeat changed requests');end if;
 select count(*) into n from e29_greeting_details;
 if n<>369 then raise_application_error(-20282,'representation mismatch');end if;
 select count(*) into n from (select * from e29_preserved_history minus select * from greeting_history);
 if n<>0 then raise_application_error(-20283,'original history lost');end if;
 select count(*) into n from e29_consumers where version='2.0.0' and maintenance=0;
 if n<>2 then raise_application_error(-20284,'consumer state');end if;
 dbms_output.put_line('E29_NATIVE_REPEAT_PRESERVATION_PASS');
end;
/
```

Run the displayed SQL as `e30_migration`. Inspect the result before continuing.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-world progress/E.29/tests/qualified-repeat-observe.sql "$E30_RUN/logs/migration-repeat-preservation.log" --role e30_migration
```
## Complete receiving fixture SQL

The real Oracle fixture is a separate contract probe. The helper copies current files into a unique container directory, creates one non-authenticating disposable schema, runs the SQL assertions and removes its temporary directory and the schema it created. This does not deploy an APEX app. The 1.x fixture uses legacy_write; the corrected 2.x fixture uses template_write and explicitly rejects an invalid template. All common and line-specific SQL appears below before the invocation.

### Fixture line 1


#### sql/api.sql

```sql
create or replace package foundation as
procedure legacy_write(i number,msg varchar2);
end;
/
create or replace package body foundation as
procedure legacy_write(i number,msg varchar2) is begin save_message(i,msg,'literal',msg); end;
end;
/
```

#### sql/format_message.sql

```sql
create or replace function format_message(p_name varchar2) return varchar2 is
begin
if length(trim(p_name))>greeting_limit then raise_application_error(-20106,'name too long'); end if;
return 'Hello '||trim(p_name);
end;
/
```

#### sql/greeting_limit.sql

```sql
create or replace function greeting_limit return number is
begin
return 80;
end;
/
```

#### sql/install.sql

```sql
@@tables.sql
@@greeting_limit.sql
@@format_message.sql
@@save_message.sql
@@api.sql
```

#### sql/save_message.sql

```sql
create or replace procedure save_message(i number,msg varchar2,t varchar2,p varchar2,fail_between boolean default false) is
begin
savepoint paired_call;
insert into history values(i,msg);
if fail_between then raise_application_error(-20101,'injected between writes'); end if;
insert into details values(i,t,p);
exception when others then rollback to paired_call; raise;
end;
/
```

#### sql/tables.sql

```sql
create table history(id number primary key, message varchar2(100));
create table details(id number primary key references history(id), template varchar2(20), person varchar2(80));
create table settings(k varchar2(20) primary key,v varchar2(20));
insert into settings values('language','en');
insert into history values(0,'retained greeting');
insert into details values(0,'literal','retained greeting');
commit;
```

#### tests/ci.sql

```sql
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set serveroutput on
alter session set container=FREEPDB1;
set serveroutput on
create user E27_CI no authentication quota 20m on users;
alter session set current_schema=E27_CI;
@sql/install.sql
@tests/common.sql
@tests/contract.sql
@tests/transfer.sql
prompt E30_COMPLETE
exit
```

#### tests/common.sql

```sql
declare n number; begin
select count(*) into n from all_objects where owner=sys_context('USERENV','CURRENT_SCHEMA') and status<>'VALID';
if n<>0 then raise_application_error(-20201,'invalid objects'); end if;
if format_message('World')<>'Hello World' then raise_application_error(-20202,'render mismatch'); end if;
begin save_message(99,'test','literal','test',true); raise_application_error(-20203,'missing injected failure');
exception when others then if sqlcode<>-20101 then raise; end if; end;
commit;
select count(*) into n from history where id=99;
if n<>0 then raise_application_error(-20204,'partial row leaked'); end if;
select count(*) into n from details where id=99;
if n<>0 then raise_application_error(-20204,'partial detail leaked'); end if;
select count(*) into n from history where id=0 and message='retained greeting';
if n<>1 then raise_application_error(-20205,'baseline lost'); end if;
select count(*) into n from settings where k='language' and v='en';
if n<>1 then raise_application_error(-20206,'configuration lost'); end if;
dbms_output.put_line('COMMON_PASS'); end;
/
```

#### tests/contract.sql

```sql
begin foundation.legacy_write(1,'Hello World'); commit; end;
/
declare s varchar2(100); n number; begin
select message into s from history where id=1;
if s<>'Hello World' then raise_application_error(-20207,'line contract failed'); end if;
select count(*) into n from details where id=1;
if n<>1 then raise_application_error(-20208,'detail missing'); end if;
dbms_output.put_line('LINE_1_PASS'); end;
/
```

#### tests/transfer.sql

```sql
begin
if format_message(' World ')<>'Hello World' then raise_application_error(-20210,'whitespace regression'); end if;
end;
/
declare n number; begin
select count(*) into n from all_objects where owner=sys_context('USERENV','CURRENT_SCHEMA') and object_name='GREETING_LIMIT' and object_type='FUNCTION';
if n=1 then
execute immediate q'[begin
if format_message(rpad('x',80,'x'))<>'Hello '||rpad('x',80,'x') then raise_application_error(-20212,'boundary rejected'); end if;
begin
if format_message(rpad('x',81,'x')) is not null then raise_application_error(-20211,'long name accepted'); end if;
exception when others then if sqlcode<>-20106 then raise; end if; end;
end;]';
end if;
dbms_output.put_line('TRANSFER_PASS');
end;
/
```

### Explain the line 1 fixture invocation

The helper preserves the displayed fixture bodies and substitutes only its owned disposable schema name in ci.sql. Oracle exceptions fail acceptance. The independent database session checks preserved baseline/configuration, injected transaction rollback and selected formatter boundaries. After success, inspect its PASS markers and cleanup log.

```bash
python3 sprint-work/E.30/run_fixture.py .local-apex/e30/foundation1 --line 1
```

### Fixture line 2


#### sql/api.sql

```sql
create or replace package foundation as
procedure template_write(i number,t varchar2,names sys.odcivarchar2list);
end;
/
create or replace package body foundation as
procedure template_write(i number,t varchar2,names sys.odcivarchar2list) is begin
if t is null or t<>'greeting' or names.count<>1 or names(1) is null then raise_application_error(-20103,'template and one name required'); end if;
save_message(i,format_message(names(1)),t,names(1));
end;
end;
/
```

#### sql/format_message.sql

```sql
create or replace function format_message(p_name varchar2) return varchar2 is
begin
if length(trim(p_name))>greeting_limit then raise_application_error(-20106,'name too long'); end if;
return 'Hello '||trim(p_name);
end;
/
```

#### sql/greeting_limit.sql

```sql
create or replace function greeting_limit return number is
begin
return 80;
end;
/
```

#### sql/install.sql

```sql
@@tables.sql
@@greeting_limit.sql
@@format_message.sql
@@save_message.sql
@@api.sql
```

#### sql/partner_diagnostic.sql

```sql
-- Partner-only diagnostic deliberately excluded from receiving selection.
select 'Foundation 2x diagnostic' as diagnostic from dual;
```

#### sql/save_message.sql

```sql
create or replace procedure save_message(i number,msg varchar2,t varchar2,p varchar2,fail_between boolean default false) is
begin
savepoint paired_call;
insert into history values(i,msg);
if fail_between then raise_application_error(-20101,'injected between writes'); end if;
insert into details values(i,t,p);
exception when others then rollback to paired_call; raise;
end;
/
```

#### sql/tables.sql

```sql
create table history(id number primary key, message varchar2(100));
create table details(id number primary key references history(id), template varchar2(20), person varchar2(80));
create table settings(k varchar2(20) primary key,v varchar2(20));
insert into settings values('language','en');
insert into history values(0,'retained greeting');
insert into details values(0,'literal','retained greeting');
commit;
```

#### tests/ci.sql

```sql
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set serveroutput on
alter session set container=FREEPDB1;
set serveroutput on
create user E27_CI no authentication quota 20m on users;
alter session set current_schema=E27_CI;
@sql/install.sql
@tests/common.sql
@tests/contract.sql
@tests/transfer.sql
prompt E30_COMPLETE
exit
```

#### tests/common.sql

```sql
declare n number; begin
select count(*) into n from all_objects where owner=sys_context('USERENV','CURRENT_SCHEMA') and status<>'VALID';
if n<>0 then raise_application_error(-20201,'invalid objects'); end if;
if format_message('World')<>'Hello World' then raise_application_error(-20202,'render mismatch'); end if;
begin save_message(99,'test','literal','test',true); raise_application_error(-20203,'missing injected failure');
exception when others then if sqlcode<>-20101 then raise; end if; end;
commit;
select count(*) into n from history where id=99;
if n<>0 then raise_application_error(-20204,'partial row leaked'); end if;
select count(*) into n from details where id=99;
if n<>0 then raise_application_error(-20204,'partial detail leaked'); end if;
select count(*) into n from history where id=0 and message='retained greeting';
if n<>1 then raise_application_error(-20205,'baseline lost'); end if;
select count(*) into n from settings where k='language' and v='en';
if n<>1 then raise_application_error(-20206,'configuration lost'); end if;
dbms_output.put_line('COMMON_PASS'); end;
/
```

#### tests/contract.sql

```sql
begin foundation.template_write(1,'greeting',sys.odcivarchar2list('World')); commit; end;
/
declare s varchar2(100); n number; begin
select message into s from history where id=1;
if s<>'Hello World' then raise_application_error(-20207,'line contract failed'); end if;
select count(*) into n from details where id=1;
if n<>1 then raise_application_error(-20208,'detail missing'); end if;
dbms_output.put_line('LINE_2_PASS'); end;
/
begin
begin foundation.template_write(2,'invalid',sys.odcivarchar2list('World')); raise_application_error(-20209,'invalid template accepted');
exception when others then if sqlcode<>-20103 then raise; end if; end;
end;
/
```

#### tests/transfer.sql

```sql
begin
if format_message(' World ')<>'Hello World' then raise_application_error(-20210,'whitespace regression'); end if;
end;
/
declare n number; begin
select count(*) into n from all_objects where owner=sys_context('USERENV','CURRENT_SCHEMA') and object_name='GREETING_LIMIT' and object_type='FUNCTION';
if n=1 then
execute immediate q'[begin
if format_message(rpad('x',80,'x'))<>'Hello '||rpad('x',80,'x') then raise_application_error(-20212,'boundary rejected'); end if;
begin
if format_message(rpad('x',81,'x')) is not null then raise_application_error(-20211,'long name accepted'); end if;
exception when others then if sqlcode<>-20106 then raise; end if; end;
end;]';
end if;
dbms_output.put_line('TRANSFER_PASS');
end;
/
```

### Explain the line 2 fixture invocation

The helper preserves the displayed fixture bodies and substitutes only its owned disposable schema name in ci.sql. Oracle exceptions fail acceptance. The independent database session checks preserved baseline/configuration, injected transaction rollback and selected formatter boundaries. After success, inspect its PASS markers and cleanup log.

```bash
python3 sprint-work/E.30/run_fixture.py .local-apex/e30/foundation2 --line 2
```

## Cleanup: remove this tutorial's training targets

Run cleanup after completing the final checks and before ending the tutorial.
This removes the training application's data as well as its schema. Save any
nonsecret results you want to keep first. Close the application and database
sessions for the target. Shared workspaces, LAB_USER, authoring schemas and
other tutorials are preserved.

From the progress checkout root, the helper selects an allowlisted app/schema
pair, checks that the app and workspace belong to that pair, removes the APEX
application through APEX_INSTANCE_ADMIN, unregisters the workspace schema,
and drops the database user CASCADE. SQLPlus errors fail cleanup. It checks
that both the app and schema are absent, prints TUTORIAL_TARGET_REMOVED and
can be repeated when they are already absent. It uses only the prepared
container's local SYSDBA interface; it does not read or print passwords.
The complete SQL below receives its two parameters from the helper's fixed
profile mapping, not arbitrary user input.

```sql
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set echo off verify off serveroutput on
alter session set container=FREEPDB1;
set serveroutput on
declare
  target_schema varchar2(30) := '&1';
  target_app number := &2;
  n number;
begin
  if not ((target_schema='E29_TARGET2' and target_app=829002)
       or (target_schema='E29_QUALIFIED' and target_app=829003)
       or (target_schema='E29_VISUAL' and target_app=829004)
       or (target_schema='E30_AUTHOR_REPLAY' and target_app=830003)
       or (target_schema='E30_PATCH' and target_app=830001)
       or (target_schema='E30_MIGRATION' and target_app=830002)) then
    raise_application_error(-20420,'Target is not an allowed tutorial app/schema pair');
  end if;
  select count(*) into n from apex_applications
   where (application_id=target_app and (owner<>target_schema or workspace<>'E1_DEV_C'))
      or (owner=target_schema and application_id<>target_app);
  if n<>0 then raise_application_error(-20421,'Unexpected application ownership; cleanup refused'); end if;
  select count(*) into n from apex_workspace_schemas
   where schema=target_schema and workspace_name<>'E1_DEV_C';
  if n<>0 then raise_application_error(-20422,'Schema belongs to another workspace'); end if;
  select count(*) into n from apex_applications where application_id=target_app;
  if n=1 then apex_instance_admin.remove_application(p_application_id=>target_app); end if;
  select count(*) into n from apex_workspace_schemas
   where schema=target_schema and workspace_name='E1_DEV_C';
  if n>0 then apex_instance_admin.remove_schema(p_workspace=>'E1_DEV_C',p_schema=>target_schema); end if;
  select count(*) into n from dba_users where username=target_schema;
  if n=1 then execute immediate 'drop user '||dbms_assert.simple_sql_name(target_schema)||' cascade'; end if;
  select count(*) into n from dba_users where username=target_schema;
  if n<>0 then raise_application_error(-20423,'Schema remains after cleanup'); end if;
  select count(*) into n from apex_applications where application_id=target_app;
  if n<>0 then raise_application_error(-20424,'Application remains after cleanup'); end if;
  dbms_output.put_line('TUTORIAL_TARGET_REMOVED '||target_schema||' '||target_app);
end;
/
exit success
```

### Run target cleanup

Close the app and preserve nonsecret receipts before cleanup. Run this in the
same Terminal B as the completed fresh route. The selected role file must
match the exact path generated for that route. The other route and any retained
credentials remain available.

```bash
(
  set -eu
  test "$(cat "$E30_RUN/progress-root")" = "$E30_ROOT"
  cd "$E30_ROOT"
  case "${E29_TRANSIENT_INPUT:-}" in
    "$E30_RUN/patch.json") profile=e30-patch ;;
    "$E30_RUN/migration.json") profile=e30-migration ;;
    *) printf '%s\n' 'Select the role file from this fresh E.30 route' >&2; exit 1 ;;
  esac
  if test -f "$E29_TRANSIENT_INPUT"; then
    python3 docs/training/scripts/cleanup_target.py "$profile"
    rm -f -- "$E29_TRANSIENT_INPUT"
  fi
)
unset E29_TRANSIENT_INPUT
```

Require **TUTORIAL_TARGET_REMOVED** for the selected route. If continuing with
the other route, keep this shell and the verified downloads.

### Remove the disposable local clones and downloads

After both role files are absent, optionally remove the scratch tree created
by this run. The ownership marker must identify this exact run. The progress
checkout and the separate replay logs remain available.

```bash
(
  set -eu
  test "$(cat "$E30_RUN/progress-root")" = "$E30_ROOT"
  cd "$E30_ROOT"
  test "$(cat .local-apex/e30/.e30-replay-owner)" = "$E30_RUN"
  test ! -f "$E30_RUN/patch.json"
  test ! -f "$E30_RUN/migration.json"
  printf 'Remove this run’s E.30 scratch clones and downloads? [y/N] '
  read -r answer
  if [ "$answer" = y ]; then rm -rf -- .local-apex/e30; fi
)
```

## Version history

### 1.0.0 · Updated 2026-12-09 11:55 UTC+01:00

1. Linked both modes to the shared Foundation desktop and Podman prerequisites.
2. Added a shared read-only lab readiness check before authoring, deployment or migration provisioning.
