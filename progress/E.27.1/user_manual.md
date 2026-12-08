# Foundation partner transfers in VS Code

Status: both graphical directions executed and independently inspected in native Git. Final handover review is recorded separately in [handover](sprint_E.27.1_handover.md). Follow [acceptance coverage](requirements-evidence.md) for exact claims and the earlier raw-tool privacy limitation. This is the graphical companion to the [accepted E.27 manual](../E.27/sprint_E.27_user_manual.md), which owns the underlying SQL story and historical Oracle evidence. The [walkthrough](sprint_E.27.1_increment_demo.md) owns presentation order; the [gallery](screenshots/index.html) links actual interactions.

## What you will accomplish

The 1.x maintainer fixes extra spaces in a greeting. The 2.x maintainer fetches that one recorded fix and applies it to local main. Next, 2.x introduces a name-length prerequisite, a separate diagnostic, a formatter dependency and installer ordering. The 1.x maintainer selects the three dependent changes and leaves diagnostics behind. Both exercises preserve the version-specific api.sql interfaces. Git operations change local files and history, without running Oracle.

A tag is a readable name for one commit. A branch such as main advances when you commit. A remote is a named repository address. Fetch copies history into .git and updates partner/main without applying it to your checked-out files. Cherry-pick applies one selected commit, and Record Origin adds the source hash to the receiving commit message. This exercise uses partner remotes, not submodules.

## 1. Prepare an isolated window and fresh clones

Use Microsoft Visual Studio Code with Git installed, authenticated read access to the private E.27 Foundation repositories, and a new empty training directory. The observed editor was VS Code 1.147.0. In File → New Window with Profile → New Profile, choose Copy from: None, name the profile Foundation transfer training E.27.1, and open a new window with that profile. Close Welcome before capturing: recent-folder entries can include unrelated work even in an empty profile. Do not capture native file dialogs until they point to the training directory.

Install Git Graph by mhutchie from the Extensions marketplace, using search @id:mhutchie.git-graph. The observed version was 1.30.0 ([capture 06](screenshots/06-git-graph-marketplace.png)). This extension provides the native Git cherry-pick Record Origin option. The installed VS Code Git implementation invokes cherry-pick without -x, so its plain Cherry Pick action alone does not reproduce E.27 attribution.

Use Command Palette → Git: Clone and enter https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x.git. In the destination dialog, use Go to Folder to navigate directly to your empty training directory, then Select as Repository Destination. Open the clone in the isolated profile. Repeat with https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x.git. Keep each clone in its own folder. The capture names retain the full cloned folder names; these are the same 1.x and 2.x roles called foundation-1x/foundation-2x in E.27.

In the 1.x clone, Git: Checkout to... selects tag v1.1.0. In the 2.x clone, select tag v2.0.0. Ensure you choose Checkout to..., not Checkout to (Detached)..., whose picker differs in this build. A full clone already has local main at newer published history. While at the release tag, Git: Delete Branch removes only the fresh clone’s local main pointer, then Git: Create Branch... → HEAD → main creates main at the tag. Read each picker before pressing Enter. Do not delete a remote branch or reset a published main. [Captures 02](screenshots/02-select-1x-baseline-tag.png) and [08](screenshots/08-select-2x-baseline-tag.png) show the selected starts.

Set the clone’s user identity to Foundation training and foundation-training@example.invalid. Git Graph → gear → Repository Settings → User Details offers Edit. The execution initially configured those two local Git settings through preparation commands before discovering that graphical control. They are configuration steps, not an alternative implementation of the graphical SQL/Git lesson. Historical source authors can appear in imported history. Before captures, hide the Author column or configure Git’s mailmap for synthetic display, enable Git Graph Repository: Use Mailmap and refresh. The execution used a local .git/training-mailmap and local mailmap.file setting; it did not rewrite history. Never include a real personal email in captured commit details.

In the isolated profile’s settings, enable Git Graph → Dialog: Cherry Pick → Record Origin. Keep No Commit false when selecting a transfer. Hide the Chat side panel and, for graph comparisons, toggle the Explorer sidebar off to leave room for the result. Inspect the intended window before every screenshot. All training commits stay local.

## 2. Make and receive the one whitespace fix

Open sql/format_message.sql in 1.x through Explorer. Its baseline return line is return 'Hello '||p_name;. Replace the complete file with the following SQL and Save. The edit only changes source; it does not connect to a database.

```sql
create or replace function format_message(p_name varchar2) return varchar2 is
begin
return 'Hello '||trim(p_name);
end;
/
```

Open Source Control, click format_message.sql and inspect the red/green diff. Only the return expression gains trim(p_name). Stage that file with its + control, enter Fix greeting whitespace in the message box, and Commit. Run Git: Create Tag..., enter e27-whitespace-fix, then leave the annotation message empty to create the readable tag. In Git Graph, main and e27-whitespace-fix must identify that new source commit. [Capture 04](screenshots/04-whitespace-fix-diff.png) records the source diff. The replay source is tagged e27-whitespace-fix in this exercise. The original source and receiving identifiers are recorded in the [rehearsal receipt](tests/final-git-observation.json).

Switch to the 2.x clone on its baseline local main. Git Graph → gear → Add Remote: Name partner, Fetch URL equal to the full folder path of your 1.x training clone, Push URL blank, Fetch Immediately selected. Confirm Add Remote. This local partner address makes your newly created source commit available without publishing it. Fetching does not move receiving main. Close Repository Settings after inspecting the new remote. [Capture 09](screenshots/09-add-forward-partner-remote.png) shows the actual address form and [10](screenshots/10-forward-partner-fetched-main-unchanged.png) shows partner/main and the tag with receiving main still at v2.0.0.

Before transfer, click the source fix row and Command-click (macOS) or Ctrl-click (Windows) receiving main’s baseline row. Git Graph displays the comparison direction and affected files. Click format_message.sql to open the real diff. In this execution, receiving v2.0.0 is on the left and source e27-whitespace-fix is on the right, with trim only on the source side ([11](screenshots/11-forward-before-source-target-comparison.png)). The E.27 CLI manual opens source on the left; read the actual revision labels rather than inferring direction from color alone.

Return to Git Graph. Right-click the e27-whitespace-fix commit row, choose Cherry Pick..., and verify that the dialog names that single source ID. Check Record Origin, leave No Commit unchecked and confirm Yes, cherry pick. [Capture 12](screenshots/12-forward-cherry-pick-record-origin.png) records the selection before execution.

Click the new receiving main commit to inspect its details. It must have exactly the v2.0.0 baseline as parent, the message Fix greeting whitespace, and a cherry picked from commit trailer naming your source hash. The receiving ID is in the rehearsal receipt ([13](screenshots/13-forward-receiver-origin-attribution.png)). Command/Ctrl-click the source commit to compare the two snapshots again. format_message.sql is now absent from the changed-file list because its bytes match; line-specific api.sql and contract.sql still differ ([14](screenshots/14-forward-after-comparison-formatter-absent.png)). This shows selective transfer rather than replacing the entire repository.

## 3. Create and select the reverse changes

Execution status: the full reverse sequence was performed in the actual editor after a temporary UI-tool interruption recovered. [Captures 23–42](screenshots/index.html#shot-23) show the four source commits, source inspection, three individual cherry-picks and final comparisons.

In updated 2.x, select the sql directory in Explorer, click New File, name it greeting_limit.sql, enter and save this complete SQL. The function returns the shared maximum length, 80 characters.

```sql
create or replace function greeting_limit return number is
begin
return 80;
end;
/
```

Inspect the new file, stage it, commit Define greeting name limit and create tag e27-define-limit. [Capture 15](screenshots/15-reverse-prerequisite-sql-edit.png) shows the real saved source; [16](screenshots/16-prerequisite-committed.png) records the later source commit. The first commit helper stopped after staging and resumed without duplicating history.

Next create sql/diagnostics.sql with this separate 2.x-only function. It is intentionally committed between dependent changes so the receiver must select individually.

```sql
create or replace function line_diagnostic return varchar2 is
begin
return '2x-only diagnostic';
end;
/
```

Stage only that file, commit Add 2.x diagnostics and tag e27-diagnostics-only. Then replace sql/format_message.sql with the following complete SQL. Its length check depends on greeting_limit; the whitespace fix remains intact.

```sql
create or replace function format_message(p_name varchar2) return varchar2 is
begin
if length(trim(p_name))>greeting_limit then raise_application_error(-20106,'name too long'); end if;
return 'Hello '||trim(p_name);
end;
/
```

Inspect the formatter diff, stage, commit Use greeting name limit and tag e27-use-limit. Finally replace sql/install.sql with the complete ordered includes below. SQLPlus resolves @@ relative to the installer and must load the limit before the formatter. Diagnostics is not an installer dependency.

```sql
@@tables.sql
@@greeting_limit.sql
@@format_message.sql
@@save_message.sql
@@api.sql
```

Inspect the installer diff, stage, commit Install limit before formatter and tag e27-install-limit. The four source commits, oldest first, must be Define greeting name limit, Add 2.x diagnostics, Use greeting name limit and Install limit before formatter. Confirm main is clean.

In 1.x, add local 2.x as partner using Git Graph Repository Settings and Fetch Immediately. Compare receiving main with partner/main before changing files. Inspect greeting_limit.sql, format_message.sql, install.sql and diagnostics.sql. Open each source commit’s details to see its exact diff. Select e27-define-limit first with Cherry Pick... and Record Origin. Inspect the new receiving commit, then repeat for e27-use-limit and e27-install-limit, in that order. Do not select e27-diagnostics-only and do not select a contiguous four-commit range.

Observed: receiving 1.x has exactly three commits above e27-whitespace-fix, each trailer names its selected source, all three selected SQL files match 2.x, diagnostics.sql appears only in 2.x, and api.sql retains each line’s original interface. [Final comparison 40](screenshots/40-reverse-final-source-receiver-comparison.png) and [diagnostics 41](screenshots/41-diagnostics-excluded-from-receiver.png) show the graphical result; the [read-only Git receipt](tests/final-git-observation.log) confirms exact bytes, count, order and attribution.

## 4. Recognize success and recover

Do not use Publish Branch, Sync or Push on these historical clones. Their origin/main histories are newer and the exercise stays local. A later real transfer starts from current receiving main and revalidates after a fetch; [E.28](../../PLAN.md#sprint-e28---review-partner-sql-transfers-through-receiving-pull-requests) adds receiving pull requests.

If a cherry-pick conflicts, stop before committing a guessed SQL resolution. Use the available Abort Cherry Pick action in Source Control if offered; the E.27 reference also documents git cherry-pick --abort as an unavoidable recovery terminal option when the graphical control is unavailable. Reinspect the receiving history and clean working tree before retrying. No actual conflict recovery has yet been exercised in this replica. A stopped UI tool is not proof of a Git conflict.

Success for this document requires both graphical directions, exact selected commit counts/order, source attribution and before/after inspection. The forward [read-only receipt](tests/forward-observation.log) and [final receipt](tests/final-git-observation.log) confirm those Git outcomes. The dedicated [sprint repository](https://github.com/rstyczynski/APEX_CICD_E.27.1) preserves the final snapshots as training-1x and training-2x with the five readable e27-* tags; this evidence publication did not change either original E.27 remote. Oracle’s original failure/pass observations remain in the accepted E.27 manual and tests. E.27.1 explicitly runs no new test or regression gates and makes no fresh Oracle or APEX claim.

## Editor recovery observed during this run

After the first reverse file was staged, the UI tool stopped responding. Read-only inspection identified the exact staged state; the connection recovered and the prerequisite commit/tag completed. Later, an Explorer focus error renamed the sql folder. Source Control exposed the unexpected deletions before staging. The operator used the folder context menu → Rename... → sql, then used that folder’s context menu → New File... → diagnostics.sql and inspected the editor before pasting. [18](screenshots/18-detected-training-folder-rename.png) and [19](screenshots/19-training-folder-restored.png) record error and recovery. No mistaken folder rename entered a commit.

A commit-message entry also landed in an unsaved formatter buffer. The native commit prompt warned about unsaved source; the operator canceled, reopened the actual SQL editor, restored the complete accepted SQL shown above, saved and restaged it. For subsequent commits, clicking Commit with an empty message opened the native COMMIT_EDITMSG editor: replace that editor’s text with the intended message, Save and click its Commit control. That path was actually exercised for diagnostics, formatter use and installer ordering. Before typing any message, check the focused editor so SQL and commit input cannot be confused. Final source comparison and Git status confirm the saved SQL and clean working trees.
