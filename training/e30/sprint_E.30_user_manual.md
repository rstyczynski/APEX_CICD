# Partner branches and releases {#partner-branches-receiving-reviews-and-native-releases}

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

Prerequisites are Git, authenticated GitHub CLI access to the named training repositories, Bash and VS Code's `code` command on PATH. The native maintainer additionally needs the prepared Oracle/APEX host, Java21 and approved SQLcl **25.4.1.0/build25.4.1.022.0618**. The project metadata must require the same release before every native operation. Automated setup pins the download URL and SHA-256 in the repository workflow. Never edit the metadata version to make an incompatible client pass.

::: {.vscode}

Follow the [shared illustrated empty-profile setup](https://rstyczynski.github.io/APEX_CICD/training/foundation/receiving-pull-requests/?mode=vscode#prepare-vs-code-for-the-exercises). Create an empty profile named **E30 Training**, then open an empty temporary training folder outside any existing repository. This lesson uses VS Code's built-in terminal, so it requires no additional extension. Keep unrelated windows, settings and accounts out of captures.

Open the Command Palette with **Cmd+Shift+P** on macOS, or **Ctrl+Shift+P** on Windows/Linux. Select **Preferences: Color Theme**, type **Dark Modern** and confirm that entry.

![Select Dark Modern in the isolated training profile.](screenshots/vscode-dark-modern-selection.png)

Open the Command Palette again and select **Terminal: Create New Terminal**.

![Create the integrated terminal with its exact command.](screenshots/vscode-create-terminal-command.png)

If VS Code asks to trust the folder, confirm only the empty folder you created for this synthetic exercise. Do not select a parent folder containing other work. Maximize the terminal with its **Maximize Panel** control if the output is too small. The trust prompt and selected folder are part of the actual execution record.

![Trust only the owned empty training folder.](screenshots/vscode-owned-workspace-trust.png)

Use the integrated terminal for the commands below. Each shared checkpoint is the same in both modes. On Windows, select a Bash-compatible terminal. Commands shown with GitHub CLI use your existing authorized sign-in; keep credentials out of the terminal and screenshots.

:::

::: {.cli}

Open a Bash terminal in a new empty training directory. Keep this as **Terminal A** throughout the repository-inspection journey. Use a separate **Terminal B** in the APEX_CICD progress checkout for native SQLcl operations. The two shells have different working directories.

:::

## Acquire the actual repositories and inspect the baseline

<div id="baseline" class="chapter-anchor-alias" aria-hidden="true"></div>

### Explain acquisition before running it

`git clone` copies the real hosted repository and history into `foundation1`. This is an inspection checkout, separate from the disposable implementer checkouts recorded in the evidence. It does not create a new PR or deploy anything.

```bash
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

The `v1.0.0` tag marks the starting commit in each repository (`6e57279` in the primary repo and `6b8dd68` in the partner repo). Branch tips can move as new commits are added. See the [baseline receipt](tests/hosted-baseline.json) and [hosted evidence](tests/hosted-evidence.json) for the full commit IDs.

**Checkpoint:** identify the common baseline and distinguish a commit from a moving branch name. Do not move or recreate the published baseline tag.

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

The primary repository's `training/e30/receive-name-limit-base` tag names the `feature-trim-name` merge from PR #1. That commit was the tip of `develop` when `receive-name-limit` was created. This example applies NFR-6 by using the tag as the fixed base.

To audit the tag's source, run these two commands in Terminal A from the primary E.30 clone. `gh pr view` looks up the merge commit of the primary receiving [PR #3](https://github.com/rstyczynski/APEX_CICD_E.30/pull/3). `^1` selects its first parent, the tip of `develop` immediately before the merge.

```{#find-receiving-base .bash}
merge_commit=$(gh pr view 3 -R rstyczynski/APEX_CICD_E.30 --json mergeCommit --jq '.mergeCommit.oid')
git show -s --oneline "${merge_commit}^1"
```

The audit prints the merge commit for feature PR #1. The log command below uses the tag to refer to that commit.

The log pins that historical base so it can still show the three receiving SQL commits after PR #3 has merged. Using today's `origin/develop` as the base would exclude those commits because they are already in its history. For a live comparison before a branch is merged, comparing against the current target branch is usually enough. Pin the old base when you want to inspect what was added from that specific point in history.

`origin/receive-name-limit` is a remote-tracking branch ref. It reflects the last fetched tip from `origin` and can move on a later fetch. The example pins only the base.

```bash
git fetch origin tag training/e30/receive-name-limit-base
git log --reverse --format='%h %s%n%b' training/e30/receive-name-limit-base..origin/receive-name-limit -- sql
git ls-tree -r --name-only origin/develop -- sql
```

::: {.vscode}

Run the receiving-history and file-list commands in the same integrated terminal. Read the prerequisite before its dependent formatter. The source-attribution lines retain the upstream E.28 and E.30 chain.

![The VS Code terminal shows the tagged base, all three ordered picks and a receiving SQL inventory without diagnostics.](screenshots/vscode-tagged-selected-sql.png)

:::

The forward chain is primary original [PR1](https://github.com/rstyczynski/APEX_CICD_E.30/pull/1) and partner receiving [PR1](https://github.com/rstyczynski/APEX_CICD_E.30_Foundation_2x/pull/1). The reverse chain is partner original [PR2](https://github.com/rstyczynski/APEX_CICD_E.30_Foundation_2x/pull/2) and primary receiving [PR3](https://github.com/rstyczynski/APEX_CICD_E.30/pull/3). The reverse source order is `4439bd5`, `8452a8e`, `1ebd702`; receiving attributed picks are `94a2ffe` for the dependent formatter and `d8e0245` for install order, with the full prerequisite SHA in the receipt. The unrelated `sql/partner_diagnostic.sql` remains on the partner side.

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

The prepared E.30 application is [830001, E30-PATCH](http://127.0.0.1:8080/ords/f?p=830001:1). It is reachable only on the prepared local host. Sign in with the retained laboratory account through ordinary APEX authentication. Do not capture the password or session-bearing browser address bar. This guide's application images retain only the application viewport.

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

The actual native candidate deployment applies the prerequisite before the formatter. [Native boundary assertions](tests/minor-readback.log) require **80 characters accepted**, **81 rejected with -20106**, the trim result and unchanged original/browser histories and configurations. These are native deployed functions, separate from the receiving fixture's assertions. The checked chain is PR9 (feature), PR10 (develop to release), PR11 (release to main) and PR12 (released main to develop). Published [v1.1.0](https://github.com/rstyczynski/APEX_CICD_E.30/releases/tag/v1.1.0) is main commit `9d034a2a4acca86844089ad7b9add51773cd8047`. The independently downloaded [published ZIP receipt](tests/published-minor-artifact.json) proves all 51 files match that tag, with SHA-256 `e07a1c831d37abd8003815306d5dfd0446781c83cf9cfdf052500523b6f4b549`.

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

Close browser report tabs without another form submission. In VS Code, close the integrated terminal with its trash control, then open the Command Palette and choose **Workspaces: Close Workspace** (the observed label in this VS Code build). Close its Welcome tab if it opens. Preserve the owned Oracle/APEX targets and their test records for inspection. Do not drop shared schemas, remove the retained credential record, delete the existing private transient input or clean another sprint's artifacts. The clone is disposable only after you confirm it has no unpushed work; deleting it is unnecessary for this lesson.

::: {.vscode}

![Closing the terminal preserves the owned training folder.](screenshots/vscode-terminal-closed.png)

![Choose the actual Workspaces: Close Workspace command.](screenshots/vscode-close-workspace-command.png)

![The isolated window has no open folder or terminal after cleanup.](screenshots/vscode-workspace-closed.png)

:::

The [offline gallery](screenshots/index.html) links observations to requirements and execution records. The [conversation archive](chat/index.html) preserves accessible actual requests/responses and separate tools with explicit cutoff/truncation limits. The [demonstration](sprint_E.30_increment_demo.md) and matching deck present the same journey. [SRS](../../docs/srs.md) owns acceptance, [architecture](../../docs/architecture.md) owns technology responsibilities, and [PLAN](../../PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases) owns sprint scope.

## Maintainer native sequence and complete SQL source

Use **Terminal B in the prepared APEX_CICD progress checkout** for the native operations below. Begin with repository discovery rather than a hard-coded home path. The current prepared tools are disposable download caches. The operator supplies `E29_TRANSIENT_INPUT` as the existing private role-input path outside all checkouts. Never copy that file or the retained e1 record into scratch, logs, screenshots or GitHub jobs. GitHub uses its declared repository secret and generated `RUNNER_TEMP` files instead.

```bash
cd "$(git rev-parse --show-toplevel)"
: "${E29_TRANSIENT_INPUT:?Select the existing private role input outside the checkout}"
```

The one-invocation helper verifies SQLcl's actual release/build and `.dbtools` metadata, opens one private SQLcl script/home, connects the selected role, executes the displayed SQL and records redacted output. It refuses native diagnostics and removes its transient files. It does not sequence a delivery pipeline. GitHub Actions shows job/step dependencies and SQLcl PROJECT performs the native operations. The following source is synchronized with the executed files. Existing completed targets should use the read-only inspection commands, not repeat one-time seeds or fixed request IDs.

## Prepare the recorded native inputs on this prepared host

Prepare Terminal B in an APEX_CICD checkout independently of the inspection clone in Terminal A. Use the [fresh lab setup in E.29](../E.29/sprint_E.29_user_manual.html?mode=cli#prepare-a-fresh-oracle-and-apex-training-target) with profile `e30-patch` or `e30-migration` and a separate private input file for each. The native author/export subsections preserve the original sprint procedure and require its author schema. Use the verified replay packages below for a new deployment.

The acquisition block creates the scratch checkout used in the original authoring examples and separate checkouts at the corrected patch, minor, baseline and migration tags. GitHub release downloads contain the native ZIP, checksum and source marker. The verifier checks the complete ZIP inventory and bytes against the tag. Run this in a fresh progress checkout, with project setup and no existing scratch clones or downloaded copies at these paths.

```bash
E30_ROOT="$(git rev-parse --show-toplevel)"
cd "$E30_ROOT"
mkdir -p .local-apex/e30/downloaded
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

For the patch route, use the `e30-patch` private role input and run:

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/native-baseline progress/E.30/tests/deploy.sql   .local-apex/e30/patch-baseline.log --role e30_patch   --sql-argument "$E30_ROOT/progress/E.30/tests/patch-mapping.properties"   --sql-argument "$E30_ROOT/.local-apex/e30/downloaded/baseline/e29-baseline-bug69-1.1.4.zip"
```

For the migration route, use the `e30-migration` private role input and run:

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/native-baseline progress/E.30/tests/deploy.sql   .local-apex/e30/migration-baseline.log --role e30_migration   --sql-argument "$E30_ROOT/progress/E.30/tests/migration-mapping.properties"   --sql-argument "$E30_ROOT/.local-apex/e30/downloaded/baseline/e29-baseline-bug69-1.1.4.zip"
```

The generic source that reads the mapping and deploys the ZIP is:

```sql
set define on
define DEFAULTS_FILE = '&1'
project deploy -file &2
```

For this completed run, preparation receipts are `prepare-e30_patch.log` and `prepare-e30_migration.log`. The complete deploy SQL and both credential-free mappings appear below before their deployment invocation. The original verified legacy archive initializes each fresh owned target. Immediately after that baseline, take the patch snapshot before native update, or run migration-prepare before Foundation expansion. Each snapshot/seed is one-time. The recorded sequence is:

1. Prepare absent owned roles using the provisioning helper and existing private input.
2. Verify legacy v1.1.3 and deploy it using deploy.sql, the proper mapping and dedicated target role.
3. For E30_PATCH, run patch-preserve.sql, then install patch1.2.1, prepare choices, perform one browser save and assert readback. Install minor1.3.0 and assert its boundaries/preservation.
4. For E30_MIGRATION, run migration-prepare.sql and follow the Foundation, Hello and World source sequence below, including independent concurrent sessions, rollback assertions and the final no-op repeat.

The independent replay uses the corrected package tags. For the retained sprint receipts, v1.0.1 and v1.1.0 remain the original E.30 branch-workflow release tags.

The source appendix is grouped by responsibility, so its patch-preserve reference must be executed at step3 before the update even though the deployment reference precedes it on the page. It is not a single script to run from top to bottom. Original acquisition, source identity and fresh target operations were executed during E.30; re-acquisition commands require empty destinations. Inspection on the retained targets is safe and preferred for handover.

<!-- GENERATED EXECUTION SOURCE -->

## Native patch source and observed deployment

These operations created the selected native trim function, staged/verified it and froze package1.2.1. The repository branch and candidate commit are tracked in the hosted receipts. Before staging, compare to the actual selected release ref; before minor staging, refresh local develop from its verified origin revision.

### Source: author-trim-export.sql

This is the complete executed SQL file `progress/E.30/tests/author-trim-export.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
create or replace function format_message(p_name varchar2) return varchar2 is
begin
return 'Hello '||trim(p_name);
end;
/
project export -objects FORMAT_MESSAGE -schemas E29_AUTHOR
```

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/foundation1` as the prepared `author` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/foundation1 progress/E.30/tests/author-trim-export.sql progress/E.30/tests/native-patch-export.log --role author
```

### Source: stage-native-patch.sql

This is the complete executed SQL file `progress/E.30/tests/stage-native-patch.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
project stage -branch-name release
project verify -compared-branch-name release -verbose
```

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/foundation1` as the prepared `author` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/foundation1 progress/E.30/tests/stage-native-patch.sql progress/E.30/tests/native-patch-stage-verify.log --role author
```

### Source: release-native-patch.sql

This is the complete executed SQL file `progress/E.30/tests/release-native-patch.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
project release -version 1.2.1
```

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/foundation1` as the prepared `author` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/foundation1 progress/E.30/tests/release-native-patch.sql progress/E.30/tests/native-patch-release.log --role author
```

### Source: package-native-patch.sql

This is the complete executed SQL file `progress/E.30/tests/package-native-patch.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
project gen-artifact -name e30-patch -version 1.2.1 -format zip
```

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/foundation1` as the prepared `author` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/foundation1 progress/E.30/tests/package-native-patch.sql progress/E.30/tests/native-patch-package.log --role author
```
## Native deployment mapping and package identity

The mappings choose only owned lab schemas, workspace and application IDs. They contain no credentials. Keep the two targets distinct. `DEFAULTS_FILE` selects the exact mapping for SQLcl PROJECT. The ZIP byte verifier compares its full native distribution inventory and every file with the selected immutable Git tag.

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

### Explain the patch identity check and deployment

Start this shell in the progress checkout root. Repository discovery supplies absolute positional paths to SQLcl without a developer-specific home path. The verifier reads the published tag and native archive. PROJECT deploy performs the actual migration/APEX installation. Only the fresh E30_PATCH target receives this one-time sequence. The completed target already contains the browser result and should use the readback assertion below.

```bash
export E29_TRANSIENT_INPUT
E30_ROOT="$(git rev-parse --show-toplevel)"
python3 sprint-work/E.30/verify_artifact.py .local-apex/e30/patch-release training-bug69-patch .local-apex/e30/downloaded/patch/e30-patch-bug69-1.2.2.zip .local-apex/e30/downloaded/patch/verified.json
python3 sprint-work/E.30/native.py .local-apex/e30/patch-release progress/E.30/tests/deploy.sql progress/E.30/tests/native-patch-candidate-deploy.log --role e30_patch --sql-argument "$E30_ROOT/progress/E.30/tests/patch-mapping.properties" --sql-argument "$E30_ROOT/.local-apex/e30/downloaded/patch/e30-patch-bug69-1.2.2.zip"
```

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

Take this snapshot immediately after baseline installation and before any update. Its CREATE TABLE statements intentionally refuse repeated creation.

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/foundation1` as the prepared `e30_patch` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/foundation1 progress/E.30/tests/patch-preserve.sql progress/E.30/tests/patch-preserve-before.log --role e30_patch
```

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

Prepare the optional entries once after native update and before the browser save. They do not change either configured default.

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/foundation1` as the prepared `e30_patch` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/foundation1 progress/E.30/tests/patch-choices.sql progress/E.30/tests/patch-choices.log --role e30_patch
```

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

Run only after the actual single browser save and report refresh. This is a safe repeatable read-only acceptance check.

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/foundation1` as the prepared `e30_patch` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/foundation1 progress/E.30/tests/patch-browser-readback.sql progress/E.30/tests/patch-browser-readback.log --role e30_patch
```
## Native minor source and boundaries

The source below exports the selected prerequisite and dependent function, uses native staging order and freezes package1.3.0. The archive is generated by PROJECT; use the same deployment SQL/mapping above with `e30-minor-bug69-1.3.1.zip` and the `minor-release` checkout at `training-bug69-minor` after verifying the final tag receipt. No custom release archive replaces the native ZIP.

### Source: author-minor-export.sql

This is the complete executed SQL file `progress/E.30/tests/author-minor-export.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
create or replace function greeting_limit return number is
begin
return 80;
end;
/

create or replace function format_message(p_name varchar2) return varchar2 is
begin
if length(trim(p_name))>greeting_limit then raise_application_error(-20106,'name too long'); end if;
return 'Hello '||trim(p_name);
end;
/

project export -objects GREETING_LIMIT,FORMAT_MESSAGE -schemas E29_AUTHOR
```

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/foundation1` as the prepared `author` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/foundation1 progress/E.30/tests/author-minor-export.sql progress/E.30/tests/native-minor-export.log --role author
```

### Source: stage-native-minor.sql

This is the complete executed SQL file `progress/E.30/tests/stage-native-minor.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
project stage -branch-name develop
project verify -compared-branch-name develop -verbose
```

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/foundation1` as the prepared `author` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/foundation1 progress/E.30/tests/stage-native-minor.sql progress/E.30/tests/native-minor-stage-current-develop.log --role author
```

### Source: release-native-minor.sql

This is the complete executed SQL file `progress/E.30/tests/release-native-minor.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
project release -version 1.3.0
```

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/foundation1` as the prepared `author` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/foundation1 progress/E.30/tests/release-native-minor.sql progress/E.30/tests/native-minor-release.log --role author
```

### Source: package-native-minor.sql

This is the complete executed SQL file `progress/E.30/tests/package-native-minor.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
project gen-artifact -name e30-minor -version 1.3.0 -format zip
```

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/foundation1` as the prepared `author` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/foundation1 progress/E.30/tests/package-native-minor.sql progress/E.30/tests/native-minor-package.log --role author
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

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/foundation1` as the prepared `e30_patch` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/foundation1 progress/E.30/tests/minor-readback.sql progress/E.30/tests/minor-readback.log --role e30_patch
```
## Fresh migration regression SQL in execution order

Acquire the named E.29 release ZIPs from their original repositories and verify each against its immutable source tag before deployment. The staged worktrees are `.local-apex/e30/native-baseline` at partner training-bug69-legacy, `regression-foundation` at partner v2.0.1, `regression-hello` at primary v2.0.0, and `regression-world` at partner v2.0.0. The artifact receipts record exact SHAs/hashes. Cache directories are disposable inputs, not environment/credential authorities.

Install the verified legacy baseline on the fresh migration target with the displayed deploy SQL and migration mapping. Then run the following sources once in order. Foundation traffic runs in another SQLcl session while PROJECT deploys the Foundation package. After each interruption, require the rollback assertion before native retry. During each child deployment, run both unaffected-traffic sources in separate sessions and retain all their readbacks. The two maintenance windows remain sequential.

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

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/native-baseline` as the prepared `e30_migration` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/native-baseline progress/E.30/tests/migration-prepare.sql progress/E.30/tests/migration-prepare.log --role e30_migration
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

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/native-baseline` as the prepared `e30_migration` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/native-baseline progress/E.29/tests/qualified-foundation-traffic.sql progress/E.30/tests/migration-foundation-traffic.log --role e30_migration
```

### Explain the concurrent native foundation deployment

While the independent traffic session runs, PROJECT deploys the byte-verified foundation artifact to E30_MIGRATION. The command below uses the already displayed native deployment SQL, now with the migration mapping and this specific archive. Wait for both sessions and inspect their logs before continuing.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-foundation progress/E.30/tests/deploy.sql progress/E.30/tests/migration-foundation-deploy.log --role e30_migration --sql-argument "$E30_ROOT/progress/E.30/tests/migration-mapping.properties" --sql-argument "$E30_ROOT/.local-apex/e30/downloaded/foundation/e29-foundation-bug69-2.0.2.zip"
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

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/regression-foundation` as the prepared `e30_migration` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-foundation progress/E.29/tests/qualified-foundation-observe.sql progress/E.30/tests/migration-foundation-observe.log --role e30_migration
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

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/regression-foundation` as the prepared `e30_migration` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-foundation progress/E.29/tests/qualified-typed-params.sql progress/E.30/tests/migration-typed-params.log --role e30_migration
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

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/regression-foundation` as the prepared `e30_migration` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-foundation progress/E.29/tests/hello-window-start.sql progress/E.30/tests/migration-hello-window-start.log --role e30_migration
```

### Source: hello-interrupt.sql

This is the complete executed SQL file `progress/E.29/tests/hello-interrupt.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
update e29_consumers set version='2.0.0' where component='Hello';
insert into e29_migrations values('Hello','partial');
prompt E29_EXPECTED_HELLO_INTERRUPTION
exit failure rollback
```

### Explain the expected interruption

This file intentionally exits its child SQLcl session with rollback. The one-step expected-interruption helper requires that exact refusal marker and rejects an unexpected success or Oracle error. It does not declare recovery; the following recovery SQL checks the actual retained route/journal before native retry.

```bash
python3 sprint-work/E.30/expected_interrupt.py hello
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

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/regression-foundation` as the prepared `e30_migration` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-foundation progress/E.29/tests/hello-recovery.sql progress/E.30/tests/migration-hello-rollback.log --role e30_migration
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

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/regression-foundation` as the prepared `e30_migration` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-foundation progress/E.29/tests/traffic-during-hello.sql progress/E.30/tests/migration-hello-traffic.log --role e30_migration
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

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/regression-foundation` as the prepared `e30_migration` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-foundation progress/E.29/tests/traffic-native-hello.sql progress/E.30/tests/migration-native-hello-traffic.log --role e30_migration
```

### Explain the concurrent native hello deployment

While the independent traffic session runs, PROJECT deploys the byte-verified hello artifact to E30_MIGRATION. The command below uses the already displayed native deployment SQL, now with the migration mapping and this specific archive. Wait for both sessions and inspect their logs before continuing.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-hello progress/E.30/tests/deploy.sql progress/E.30/tests/migration-hello-deploy.log --role e30_migration --sql-argument "$E30_ROOT/progress/E.30/tests/migration-mapping.properties" --sql-argument "$E30_ROOT/.local-apex/e30/downloaded/hello/e29-hello-bug69-2.0.1.zip"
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

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/regression-hello` as the prepared `e30_migration` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-hello progress/E.30/tests/migration-mixed-world-window.sql progress/E.30/tests/migration-mixed-world-window.log --role e30_migration
```

### Source: world-interrupt.sql

This is the complete executed SQL file `progress/E.29/tests/world-interrupt.sql`. Native SQLcl exits here terminate its child session, never the outer terminal.

```sql
update e29_consumers set version='2.0.0' where component='World';
insert into e29_migrations values('World','partial');
prompt E29_EXPECTED_WORLD_INTERRUPTION
exit failure rollback
```

### Explain the expected interruption

This file intentionally exits its child SQLcl session with rollback. The one-step expected-interruption helper requires that exact refusal marker and rejects an unexpected success or Oracle error. It does not declare recovery; the following recovery SQL checks the actual retained route/journal before native retry.

```bash
python3 sprint-work/E.30/expected_interrupt.py world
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

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/regression-hello` as the prepared `e30_migration` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-hello progress/E.29/tests/world-recovery.sql progress/E.30/tests/migration-world-rollback.log --role e30_migration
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

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/regression-hello` as the prepared `e30_migration` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-hello progress/E.29/tests/traffic-during-world.sql progress/E.30/tests/migration-world-traffic.log --role e30_migration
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

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/regression-hello` as the prepared `e30_migration` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-hello progress/E.29/tests/traffic-native-world.sql progress/E.30/tests/migration-native-world-traffic.log --role e30_migration
```

### Explain the concurrent native world deployment

While the independent traffic session runs, PROJECT deploys the byte-verified world artifact to E30_MIGRATION. The command below uses the already displayed native deployment SQL, now with the migration mapping and this specific archive. Wait for both sessions and inspect their logs before continuing.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-world progress/E.30/tests/deploy.sql progress/E.30/tests/migration-world-deploy.log --role e30_migration --sql-argument "$E30_ROOT/progress/E.30/tests/migration-mapping.properties" --sql-argument "$E30_ROOT/.local-apex/e30/downloaded/world/e29-world-bug69-2.0.3.zip"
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

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/regression-world` as the prepared `e30_migration` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-world progress/E.29/tests/qualified-final-preservation.sql progress/E.30/tests/migration-final-preservation.log --role e30_migration
```

### Explain the no-op repeat

Repeat only the already installed World native package on this completed target. PROJECT should report zero changesets. Then run the final repeat observation below. The package and mapping are unchanged.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-world progress/E.30/tests/deploy.sql progress/E.30/tests/migration-world-repeat-deploy.log --role e30_migration --sql-argument "$E30_ROOT/progress/E.30/tests/migration-mapping.properties" --sql-argument "$E30_ROOT/.local-apex/e30/downloaded/world/e29-world-bug69-2.0.3.zip"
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

### Explain this invocation

Run the displayed SQL in `.local-apex/e30/regression-world` as the prepared `e30_migration` role. The helper performs one native SQLcl invocation with version/build preflight and redacted logging. The source above defines its writes, checks and failure behavior. This is the recorded sequence for a fresh owned scenario; completed targets use read-only inspection instead of repeating seeds or fixed request IDs.

```bash
python3 sprint-work/E.30/native.py .local-apex/e30/regression-world progress/E.29/tests/qualified-repeat-observe.sql progress/E.30/tests/migration-repeat-preservation.log --role e30_migration
```
## Complete receiving fixture SQL

The real Oracle fixture is a separate contract probe. The helper copies current files into a unique container directory, creates one non-authenticating disposable schema, runs the SQL assertions and removes only the schema it created. This does not deploy an APEX app. The 1.x fixture uses legacy_write; the corrected 2.x fixture uses template_write and explicitly rejects an invalid template. All common and line-specific SQL appears below before the invocation.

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
