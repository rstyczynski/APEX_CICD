# Foundation partner transfer guide

[Open the interactive manual](sprint_E.27_user_manual.html).

The [E.27 closure](../E.27/sprint_E.27_closure.md) records acceptance of the CLI exercise. The [E.27.1 handover](../E.27.1/sprint_E.27.1_handover.md) records the graphical replay and its outstanding privacy disposition.

Use the mode selector to read the same step in CLI or VS Code. For a first run, follow one mode from setup through validation. The CLI examples use the folder names and shell variable created during CLI setup. When comparing modes, keep working in the same two training clones.

## Start with the problem

A user enters `World` with a space on each side. The old formatter adds `Hello` and a separator space, then appends the name exactly as entered. Each `␠` below represents one space.

- Input name: `␠World␠`
- Old greeting: `Hello␠␠World␠`
- Fixed greeting: `Hello␠World`

The 1.x fix calls `trim(p_name)` before appending the name. A clean input of `World` gives the same greeting in both versions. Your task is to transfer just this fix to 2.x.

Next we work in the other direction. The 2.x team adds a length limit, makes the formatter use that limit, and installs the pieces in the right order. Those three changes belong together. Its separate diagnostics change serves another purpose and stays on 2.x.

You will practice in local training copies. The commands below do not push your work to GitHub. E.27 demonstrates direct transfers on main. [E.28](../../PLAN.md#sprint-e28---review-partner-sql-transfers-through-receiving-pull-requests) adds receiving pull requests. [E.29](../../PLAN.md#sprint-e29---transfer-an-apex-page-update-and-demonstrate-the-running-app) adds the running APEX page and migration. [E.30](../../PLAN.md#sprint-e30---introduce-branches-for-partner-transfers-and-releases) adds feature, develop and release branches. The [approved design](../E.27/sprint_E.27_design.md) owns E.27's SQL-only scope.

## The few Git terms you need

A **repository** stores the history of a project. The **working tree** is the set of checked-out files you can open and edit. This exercise gives 1.x and 2.x separate working trees.

A **remote** is a named address for a repository. It can point to GitHub or to another folder on your machine, as `partner` does here.

- **Clone** creates a local repository from an existing one. It downloads history, names the source remote `origin` by default, and checks out a starting version into a new folder. Use it once for each training copy.
- **Fetch** brings history into a repository you already have. After you add the other training copy as a remote named `partner`, fetching it updates the **remote-tracking branch** `partner/main`, your local record of the partner's `main`. You can inspect the downloaded revisions while your checked-out files and local `main` stay where they were.

Git stores the fetched history, including versioned file contents, in its internal repository storage. A **submodule** records a separate repository at a specific commit and can have its own checked-out files in a subdirectory.

A **commit** records a snapshot of your files, with a message describing the change. For example, after fixing the greeting, you create a commit to record that fix.

Each commit has a **hash**, an identifier calculated by Git, often displayed in shortened form such as `1c12d62`. You do not choose this value; your training commit's hash may differ from the examples.

A **tag** gives a commit a readable name that you choose, such as `e27-whitespace-fix`. In `git show`, `git diff`, and `git cherry-pick`, you can use this tag instead of the hash to select the same commit. The commit is the recorded snapshot, the hash identifies it, and the tag is a convenient name pointing to it.

A **branch**, such as **main**, tracks the current commit in a line of work and advances as you add commits. A tag stays at its selected commit.

A **release** is a version published for others to use. In these repositories, each GitHub release is associated with a version tag, such as `v2.0.0`, and provides release notes and a downloadable SQL archive. The tag selects the source commit; the release makes that version available to users.

A **diff** shows which lines differ. **cherry-pick** applies only the commit IDs you choose to your local main. Its **-x** option records each source ID in the new receiving commit. Receiving commit IDs can differ even when the SQL change is the same.

## 1. Prepare a training area

Use Bash on macOS, Linux or Git Bash on Windows, with Git and GitHub CLI installed. Both GitHub CLI and Git over HTTPS need authenticated read access to the two private repositories. If GitHub CLI is your HTTPS credential helper, `gh auth setup-git` configures Git to use your current GitHub CLI authentication. Start a terminal anywhere and keep it open for both exercises so `E27_TRAINING` continues to name your training folder.

The first commands only check your installed Git and active GitHub account, then create an empty temporary folder. If either check fails, stop and ask the repository owner for setup/access help. This guide does not copy credentials. The last line prints where your two local copies will live.

```bash
git --version
gh api user --jq .login
E27_TRAINING=$(mktemp -d "${TMPDIR:-/tmp}/e27-training.XXXXXX")
printf 'Training folder: %s\n' "$E27_TRAINING"
```

**Checkpoint:** You have authenticated read access to both repositories and an empty local training directory.

## 2. Receive the single fix in 2.x

### Make the fix in the sending 1.x copy

First act as the 1.x developer. Clone release `v1.1.0`, create local `main`, and set the identity for this training clone.

Git requires an author name and email to create commits. The example identity, `Foundation training <foundation-training@example.invalid>`, lets the exercise work even if you have no Git identity configured and labels the commits as practice. It is not a GitHub account and needs no registration. These settings apply only to this clone; they do not change your global Git identity. You can use your own name and email instead.

**This identity does not block pushes.** Git records it in commits, but GitHub uses your authentication credentials and repository permissions to authorize a push. You could still push commits bearing the training identity. Keep these exercises local as instructed.

```bash
git clone --quiet --branch v1.1.0 https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x.git "$E27_TRAINING/foundation-1x"
git -C "$E27_TRAINING/foundation-1x" switch -c main
git -C "$E27_TRAINING/foundation-1x" config user.name 'Foundation training'
git -C "$E27_TRAINING/foundation-1x" config user.email 'foundation-training@example.invalid'
```

Update `sql/format_message.sql` in that clone. The function adds `Hello ` to the supplied name; `trim(p_name)` removes leading and trailing spaces from that name. This writes the SQL source file only; it does not execute SQL or connect to a database.

```bash
cat > "$E27_TRAINING/foundation-1x/sql/format_message.sql" <<'SQL'
create or replace function format_message(p_name varchar2) return varchar2 is
begin
return 'Hello '||trim(p_name);
end;
/
SQL
git -C "$E27_TRAINING/foundation-1x" diff -- sql/format_message.sql
```

**Checkpoint:** The diff changes only `return 'Hello '||p_name;` to `return 'Hello '||trim(p_name);`. Stop if it shows other changes.

Record the fix as a commit, then give it the human-readable Git tag `e27-whitespace-fix`. A tag names a specific commit and stays there when `main` advances. Later commands use this tag to select your fix. Note that the underlying commit is identified by a hash e.g. `1c12d62`, we do use tags to make human life easier.

```bash
git -C "$E27_TRAINING/foundation-1x" add sql/format_message.sql
git -C "$E27_TRAINING/foundation-1x" commit -m 'Fix greeting whitespace'
git -C "$E27_TRAINING/foundation-1x" tag e27-whitespace-fix
git -C "$E27_TRAINING/foundation-1x" log -1 --oneline --decorate e27-whitespace-fix
git -C "$E27_TRAINING/foundation-1x" status --short --branch
```

**Checkpoint:** Before the commit, the formatter appeared as a changed file. After the commit, the changes list is empty. In history, both `main` and `e27-whitespace-fix` now label the fix commit one step above `v1.1.0`.

### Open the receiving copy

**Sender: 1.x. Receiver: 2.x.** These commands read GitHub and create only the local 2.x training copy. We start at the recorded 2.0.0 release so the original defect is still present. Git may briefly mention a detached HEAD while opening a release tag. The next command creates local main at that snapshot.

The local training identity lets someone without a configured Git identity create rehearsal commits. It applies only to this disposable clone and is not your publishing identity.

```bash
git clone --quiet --branch v2.0.0 https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x.git "$E27_TRAINING/foundation-2x"
git -C "$E27_TRAINING/foundation-2x" switch -c main
git -C "$E27_TRAINING/foundation-2x" config user.name 'Foundation training'
git -C "$E27_TRAINING/foundation-2x" config user.email 'foundation-training@example.invalid'
git -C "$E27_TRAINING/foundation-2x" status --short --branch
```

**Checkpoint:** The 2.x receiver is on clean local main at `v2.0.0`. Stop if it has pending changes.

### Compare source and target before the transfer

Open the formatter in VS Code's comparison view: **source 1.x on the left, target 2.x on the right**. The `code` command must be available on PATH. This opens a view without changing either file.

```bash
code --diff "$E27_TRAINING/foundation-1x/sql/format_message.sql" "$E27_TRAINING/foundation-2x/sql/format_message.sql"
```

Alternatively, use the terminal to compare the same files (source first, target second). `diff -u` prints differences and returns status 1 when files differ, 0 when they match, and a value greater than 1 on error. No output means the files match.

```bash
diff -u "$E27_TRAINING/foundation-1x/sql/format_message.sql" "$E27_TRAINING/foundation-2x/sql/format_message.sql"
```

**Checkpoint:** Read the revision or folder labels first. The **1.x source** line contains `trim(p_name)`. The **2.x receiver** line at `v2.0.0` contains bare `p_name`. A terminal diff with the source first marks the fixed line with a minus because it describes how to turn the first file into the second. The transfer will bring the fixed line into 2.x.

### Read the sender's history and compare the fix

Now act as the 2.x developer. Add your local 1.x clone as `partner` and fetch its `main` and the `e27-whitespace-fix` tag. A Git remote can point to a local repository as well as a GitHub URL. Using the local clone makes your newly created commit available without pushing it. In team work, the sender would push the commit and the receiver would fetch the shared repository's URL.

`log` lists the sender's history, `show` displays your fix's summary, and `diff` compares its file with the receiving copy. `HEAD` means your currently checked-out commit. These commands leave the receiving working files unchanged.

```bash
git -C "$E27_TRAINING/foundation-2x" remote add partner "$E27_TRAINING/foundation-1x"
git -C "$E27_TRAINING/foundation-2x" fetch partner main tag e27-whitespace-fix
git -C "$E27_TRAINING/foundation-2x" log --oneline partner/main -- sql/format_message.sql
git -C "$E27_TRAINING/foundation-2x" show --stat e27-whitespace-fix
git -C "$E27_TRAINING/foundation-2x" diff HEAD e27-whitespace-fix -- sql/format_message.sql
```

**Checkpoint:** The selected commit changes only sql/format_message.sql. The diff removes `return 'Hello '||p_name;` and adds `return 'Hello '||trim(p_name);`. The trim function removes the extra spaces. Other differences between the two repositories are not part of this fix.

### Apply that one recorded change

This command changes the receiving local SQL file and adds one local commit. It does not publish to GitHub.

```bash
git -C "$E27_TRAINING/foundation-2x" cherry-pick -x e27-whitespace-fix
git -C "$E27_TRAINING/foundation-2x" rev-list --count v2.0.0..HEAD
git -C "$E27_TRAINING/foundation-2x" diff v2.0.0..HEAD -- sql/format_message.sql
git -C "$E27_TRAINING/foundation-2x" log -1 --format=%B
```

**Checkpoint:** After the fetch, 2.x main was still at `v2.0.0`, zero commits ahead. After the cherry-pick, main is one commit ahead and its formatter contains `trim(p_name)`. Compare the two current formatter files again: both now contain that line. Compare 2.x main with its **own baseline** to see the edit. In the recorded run, the new 2.x commit was `3b14831` and its `cherry picked from commit` trailer identifies the 1.x source `1c12d62`. In your run, match the trailer to your source tag.

The recorded Oracle check changed from `ORA-20210: whitespace regression` to `TRIM_PASS` on the same padded input. [Actual failing assertion before the fix](../E.27/tests/forward-before-red.log) and [passing assertion afterward](../E.27/tests/forward-after-green.log) show what Oracle observed. The complete SQL validation section below explains how to rerun those receiving checks in the prepared lab.

## 3. Receive the related changes in 1.x

### Make the changes in the sending 2.x copy

Act as the 2.x developer in the clone updated in exercise 2. Create each change as a separate commit and tag it immediately. These commands write SQL files and Git history locally; they do not execute SQL or push to GitHub.

First add `greeting_limit`, a function that returns the maximum name length, 80 characters.

```bash
cat > "$E27_TRAINING/foundation-2x/sql/greeting_limit.sql" <<'SQL'
create or replace function greeting_limit return number is
begin
return 80;
end;
/
SQL
```

Record this new function and tag its commit.

```bash
git -C "$E27_TRAINING/foundation-2x" add sql/greeting_limit.sql
git -C "$E27_TRAINING/foundation-2x" commit -m 'Define greeting name limit'
git -C "$E27_TRAINING/foundation-2x" tag e27-define-limit
```

Next add an independent diagnostics function. It returns a 2.x-only label and will be excluded from the transfer. Commit it between the related changes so the receiving team must select commits individually.

```bash
cat > "$E27_TRAINING/foundation-2x/sql/diagnostics.sql" <<'SQL'
create or replace function line_diagnostic return varchar2 is
begin
return '2x-only diagnostic';
end;
/
SQL
git -C "$E27_TRAINING/foundation-2x" add sql/diagnostics.sql
git -C "$E27_TRAINING/foundation-2x" commit -m 'Add 2.x diagnostics'
git -C "$E27_TRAINING/foundation-2x" tag e27-diagnostics-only
```

Update the formatter to call `greeting_limit`. Names longer than 80 characters after trimming raise error `-20106`; accepted names keep the whitespace fix. This function now depends on the limit function.

```bash
cat > "$E27_TRAINING/foundation-2x/sql/format_message.sql" <<'SQL'
create or replace function format_message(p_name varchar2) return varchar2 is
begin
if length(trim(p_name))>greeting_limit then raise_application_error(-20106,'name too long'); end if;
return 'Hello '||trim(p_name);
end;
/
SQL
git -C "$E27_TRAINING/foundation-2x" diff -- sql/format_message.sql
git -C "$E27_TRAINING/foundation-2x" add sql/format_message.sql
git -C "$E27_TRAINING/foundation-2x" commit -m 'Use greeting name limit'
git -C "$E27_TRAINING/foundation-2x" tag e27-use-limit
```

Finally update the SQLPlus installer. Its `@@` commands load files relative to the installer; the limit must be installed before the formatter. Diagnostics is not part of this installation.

```bash
cat > "$E27_TRAINING/foundation-2x/sql/install.sql" <<'SQL'
@@tables.sql
@@greeting_limit.sql
@@format_message.sql
@@save_message.sql
@@api.sql
SQL
git -C "$E27_TRAINING/foundation-2x" diff -- sql/install.sql
git -C "$E27_TRAINING/foundation-2x" add sql/install.sql
git -C "$E27_TRAINING/foundation-2x" commit -m 'Install limit before formatter'
git -C "$E27_TRAINING/foundation-2x" tag e27-install-limit
git -C "$E27_TRAINING/foundation-2x" log -4 --oneline --decorate
git -C "$E27_TRAINING/foundation-2x" status --short --branch
```

**Checkpoint:** Four new commits have the four tags shown above, and the working tree is clean. Three commits implement the limit; the separate diagnostics commit sits between them.

### Open the receiving copy

**Sender: 2.x. Receiver: 1.x.** Use the same terminal and the 1.x clone where you committed the whitespace fix. It now becomes the receiver. Confirm it still has a clean working tree before continuing.

```bash
git -C "$E27_TRAINING/foundation-1x" status --short --branch
```

**Checkpoint:** The 1.x receiver has a clean working tree. Its local main still points to its own `e27-whitespace-fix` commit.

### Compare source and target before the transfer

Now **source 2.x is on the left, target 1.x on the right**. Compare the existing files before applying the changes.

```bash
code --diff "$E27_TRAINING/foundation-2x/sql/format_message.sql" "$E27_TRAINING/foundation-1x/sql/format_message.sql"
code --diff "$E27_TRAINING/foundation-2x/sql/install.sql" "$E27_TRAINING/foundation-1x/sql/install.sql"
```

Alternatively, use the terminal to compare the same files (source first, target second). `diff -u` prints differences and returns status 1 when files differ, 0 when they match, and a value greater than 1 on error. No output means the files match.

```bash
diff -u "$E27_TRAINING/foundation-2x/sql/format_message.sql" "$E27_TRAINING/foundation-1x/sql/format_message.sql"
diff -u "$E27_TRAINING/foundation-2x/sql/install.sql" "$E27_TRAINING/foundation-1x/sql/install.sql"
```

**Checkpoint:** Both formatters already contain `trim(p_name)`. Look just above the return statement. Only source 2.x checks `length(trim(p_name))>greeting_limit`. In its installer, `@@greeting_limit.sql` now sits between `@@tables.sql` and `@@format_message.sql`. The 1.x installer still goes directly from tables to formatter.

An 80-character name gives a greeting in both versions. Use **81 copies of x** to see the behavioral difference: the current 1.x formatter returns a greeting containing all 81 characters. The updated 2.x formatter raises `ORA-20106: name too long`. After the three selected changes reach 1.x, its formatter should raise the same error. The SQL reference below shows the 81-character assertion.

The new files have no target counterparts yet. Open them in the source and inspect their complete contents: the limit function is needed; diagnostics will be excluded.

```bash
code "$E27_TRAINING/foundation-2x/sql/greeting_limit.sql"
code "$E27_TRAINING/foundation-2x/sql/diagnostics.sql"
```

With a terminal only, use `git show e27-define-limit` and `git show e27-diagnostics-only` from the 2.x clone to inspect the new files. The final comparison in step 4 will show that the three selected files match after the transfer, while diagnostics remains source-only.

### Inspect what belongs together

Add the local 2.x clone as `partner`, then fetch its history and the four tags you just created. Inspect each tagged change before selecting the three needed by 1.x.

```bash
git -C "$E27_TRAINING/foundation-1x" remote add partner "$E27_TRAINING/foundation-2x"
git -C "$E27_TRAINING/foundation-1x" fetch partner main tag e27-define-limit tag e27-diagnostics-only tag e27-use-limit tag e27-install-limit
git -C "$E27_TRAINING/foundation-1x" diff HEAD partner/main -- sql
git -C "$E27_TRAINING/foundation-1x" show e27-define-limit -- sql/greeting_limit.sql
git -C "$E27_TRAINING/foundation-1x" show e27-use-limit -- sql/format_message.sql
git -C "$E27_TRAINING/foundation-1x" show e27-install-limit -- sql/install.sql
git -C "$E27_TRAINING/foundation-1x" show e27-diagnostics-only -- sql/diagnostics.sql
```

**Checkpoint:** `e27-define-limit` defines the limit. `e27-use-limit` makes the formatter use it. `e27-install-limit` installs the limit before the formatter. All three are needed for a working installation. `e27-diagnostics-only` adds a 2.x diagnostic, which serves a different purpose. We will not copy it or replace 1.x's line-specific API.

### Apply the prerequisites in order

This changes local 1.x SQL and adds three local commits. Each source tag is listed explicitly; `e27-diagnostics-only` is deliberately omitted.

```bash
git -C "$E27_TRAINING/foundation-1x" cherry-pick -x e27-define-limit e27-use-limit e27-install-limit
git -C "$E27_TRAINING/foundation-1x" rev-list --count e27-whitespace-fix..HEAD
git -C "$E27_TRAINING/foundation-1x" diff --stat e27-whitespace-fix..HEAD
git -C "$E27_TRAINING/foundation-1x" log --reverse --format=%B e27-whitespace-fix..HEAD
test ! -f "$E27_TRAINING/foundation-1x/sql/diagnostics.sql" && printf 'PASS: diagnostics.sql was left behind\n'
```

**Checkpoint:** Count from the 1.x whitespace-fix tag. The count was zero before the picks and is three afterward. Read the receiving commits oldest first:

1. **Define** adds the previously absent `sql/greeting_limit.sql`, which returns 80.
2. **Use** adds the length check to the existing `sql/format_message.sql`.
3. **Install** adds the include for the new function to `sql/install.sql` before the formatter.

Each receiving commit records its own source hash. The sender also has `sql/diagnostics.sql`. It was absent on 1.x before the picks and must still be absent afterward.

The original receiving commits were `fbab563`, `4bd2f89` and `303ab08`. Your rehearsal IDs can differ. The [exact transfer map](../E.27/tests/transfer-map.json) and [receiving diff](../E.27/tests/reverse-received.diff) preserve the published exercise. Omitting the prerequisite correctly stops the SQL installation. The SQL checks below verify the complete receiving contract.

## 4. Recognize success and recover safely

### View the source and target

At the end of the reverse transfer, **source = foundation-2x** and **target = foundation-1x**. Open both folders in VS Code. The `code` command must be available on PATH.

```bash
code --new-window "$E27_TRAINING/foundation-2x"
code --new-window "$E27_TRAINING/foundation-1x"
```

Compare the three transferred files side by side: source on the left, target on the right. These commands only open comparison views.

```bash
code --diff "$E27_TRAINING/foundation-2x/sql/greeting_limit.sql" "$E27_TRAINING/foundation-1x/sql/greeting_limit.sql"
code --diff "$E27_TRAINING/foundation-2x/sql/format_message.sql" "$E27_TRAINING/foundation-1x/sql/format_message.sql"
code --diff "$E27_TRAINING/foundation-2x/sql/install.sql" "$E27_TRAINING/foundation-1x/sql/install.sql"
```

Alternatively, compare the selected files in the terminal. Each matching pair prints its filename. A mismatch prints its diff, and a missing file produces an error. Expect three MATCH lines.

```bash
for file in greeting_limit.sql format_message.sql install.sql; do
  diff -u "$E27_TRAINING/foundation-2x/sql/$file" "$E27_TRAINING/foundation-1x/sql/$file" &&
    printf 'MATCH %s\n' "$file"
done
```

**Checkpoint:** All three comparisons show identical content. In the folder views, `diagnostics.sql` exists only in source 2.x. Open `sql/api.sql` on each side as a cross-check. The 1.x package still declares `legacy_write` and 2.x still declares `template_write`. These different procedure names distinguish a selective transfer from copying the sender's entire SQL directory.

To inspect the source and receiving commits in the terminal, display each history. The target's last three commit messages include the source hashes recorded by `cherry-pick -x`.

```bash
git -C "$E27_TRAINING/foundation-2x" log -4 --oneline --decorate
git -C "$E27_TRAINING/foundation-1x" log -3 --format=full
```

### Completion and recovery

You have completed the Git lesson when you can identify the sender and receiver in each exercise, show why one commit went forward and three came back, and show that diagnostics stayed on 2.x. These local history checks do not execute Oracle. The published exercise additionally passed real receiving SQL checks and independent release validation.

If cherry-pick reports a conflict, stop rather than guessing which SQL to keep. In the affected local clone, `git cherry-pick --abort` returns to the pre-transfer state. A maintainer can deliberately resolve a conflict with `git cherry-pick --continue`, then rerun the receiving checks. Do not push these historical training copies over the newer published main. For future real work, start from current receiving main, fetch again if it advances, compare and select afresh, validate, then publish normally. E.28 adds the receiving PR review step.

## Reference: receiving SQL and real validation

This section is for repeating the Oracle checks with the prepared lab operator. You can finish the local Git lesson above without a database. Full SQL qualification requires the existing APEX_CICD checkout containing this guide's verifier, authenticated GitHub CLI and the prepared apex-cicd/apex-db Podman service. GitHub Actions also validated the releases in its own disposable Oracle service. No APEX page or migration runs in E.27.

Open a terminal at the root of the existing APEX_CICD checkout. In VS Code, you can open the project folder and choose **Terminal → New Terminal**. The validation command below checks for `tests/foundation_partners.py` and `progress/E.27/new_tests.manifest` before it starts.

### Complete baseline SQL

Use Git, authenticated GitHub CLI access to both private repositories, and an isolated Oracle FREEPDB1 fixture environment. The local verified environment uses the prepared apex-cicd Podman connection and apex-db container. Its SYS boundary is laboratory-only, never a production/CI credential. GitHub Actions uses its own disposable Oracle service. No credential/settings file is stored in checkout scratch. The release workflow and tests/ci.sql show that isolated service's exact preparation.

The fixture derives its history/settings and savepoint-protected paired writes from the E.13/E.14 bridge experiment. 1.x accepts arbitrary text through legacy_write; 2.x accepts a greeting template and one name through template_write. Both preserve the original greeting and language setting. Source below is complete for the initial baseline, before invocation; same-named common files are identical on both lines.

### Common baseline: sql/tables.sql

```sql
create table history(id number primary key, message varchar2(100));
create table details(id number primary key references history(id), template varchar2(20), person varchar2(80));
create table settings(k varchar2(20) primary key,v varchar2(20));
insert into settings values('language','en');
insert into history values(0,'retained greeting');
insert into details values(0,'literal','retained greeting');
commit;
```

### Common baseline: sql/format_message.sql

```sql
create or replace function format_message(p_name varchar2) return varchar2 is
begin
return 'Hello '||p_name;
end;
/
```

### Common baseline: sql/save_message.sql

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

### Common baseline: sql/install.sql

```sql
@@tables.sql
@@format_message.sql
@@save_message.sql
@@api.sql
```

### Common baseline: tests/common.sql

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

### 1.x baseline: sql/api.sql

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

### 1.x baseline: tests/contract.sql

Both line contracts expect history row 1 to contain `Hello World`. Follow the input to see what each proves. Here 1.x receives the complete literal `Hello World` in `legacy_write`. In the 2.x contract below, the caller supplies the template `greeting` and the single name `World`; `template_write` calls the formatter to produce the stored message. Neither clean-input example exercises the whitespace defect.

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

### 2.x baseline: sql/api.sql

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

### 2.x baseline: tests/contract.sql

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

### Complete SQL added by the reverse transfer

### Reverse source: sql/greeting_limit.sql

```sql
create or replace function greeting_limit return number is
begin
return 80;
end;
/
```

### Reverse source: sql/format_message.sql

```sql
create or replace function format_message(p_name varchar2) return varchar2 is
begin
if length(trim(p_name))>greeting_limit then raise_application_error(-20106,'name too long'); end if;
return 'Hello '||trim(p_name);
end;
/
```

### Reverse source: sql/install.sql

```sql
@@tables.sql
@@greeting_limit.sql
@@format_message.sql
@@save_message.sql
@@api.sql
```

### Reverse source: sql/diagnostics.sql — excluded

```sql
create or replace function line_diagnostic return varchar2 is
begin
return '2x-only diagnostic';
end;
/
```

### Explain the fixture execution

The small verifier downloads the four published archives, checks their SHA-256 and source IDs, compares every archived file with tagged Git, and runs each actual SQLPlus installer/common/line assertion in a fresh E27-owned schema. SQLPlus processes its own @@ includes. The helper supplies only copied-file paths and a unique schema name. It does not replace GitHub Actions or implement a second SQL engine. Fixture schemas and diagnostic logs are retained for inspection. No private credentials or saved settings are copied.

The preparation below shows the complete SQL wrapper used for the disposable CI schema; the local verifier substitutes unique schema names and copied-file paths. Its actual installer and assertion sources are shown above. The fixed E27_CI name is only for a fresh disposable service.

```sql
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
set serveroutput on
alter session set container=FREEPDB1;
create user E27_CI no authentication quota 20m on users;
alter session set current_schema=E27_CI;
@sql/install.sql
@tests/common.sql
@tests/contract.sql
prompt E27_COMPLETE
exit
```

The transferred formatter also receives these assertions. In the first SQL literal, there is one space on each side of World. The expected result has one separator and no trailing space. The second assertion constructs 81 characters with `rpad`. It passes only when the formatter raises `-20106`. An accepted long name triggers the test failure `-20211`. The first assertion runs on releases with the trim fix and the second on releases with the length limit.

```sql
begin
if format_message(' World ')<>'Hello World' then
raise_application_error(-20210,'whitespace regression');
end if;
end;
/
begin
begin
if format_message(rpad('x',81,'x')) is not null then
raise_application_error(-20211,'long name accepted');
end if;
exception when others then
if sqlcode<>-20106 then raise; end if;
end;
end;
/
```

Run the following only from the prepared APEX_CICD project terminal described above. The two file checks guard the test command. If either fails, the block prints “Open a terminal in the APEX_CICD folder” and does not start Oracle verification. The block returns a failure status and keeps your terminal open. The test command independently checks all four published releases and creates fresh isolated SQL fixtures. It does not publish Git changes.

```bash
if test -f tests/foundation_partners.py &&
   test -f progress/E.27/new_tests.manifest; then
  bash tests/run.sh --integration --new-only progress/E.27/new_tests.manifest
else
  printf '%s\n' 'Open a terminal in the APEX_CICD folder' >&2
  false
fi
```

**Checkpoint:** Each installed fixture prints COMMON_PASS, LINE_1_PASS or LINE_2_PASS, and E27_COMPLETE. The final runner summary is **Tests: 1; failed: 0**. That is one registered integration entry checking four releases. The original fixture rows show ID 0 = retained greeting, ID 1 = Hello World and language = en. The [actual live query](../E.27/tests/live-review.log) records those values. An invalid prerequisite, error or missing pass marker is a stop condition.

## Published source identities

[APEX_CICD_E.27_Foundation_1x v1.1.0](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x/releases/tag/v1.1.0) uses source `f9ee14a6fb2988832142378f15c9da94e137d0cf` and archive SHA-256 `8f8d50011c0db89eff2be9b607640828c82b34f9e849a3d586efa7009a9b6a58`.

[APEX_CICD_E.27_Foundation_1x v1.1.1](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x/releases/tag/v1.1.1) uses source `303ab08f0ffe2b8447e635673191507d7befa430` and archive SHA-256 `6287130ae10e42667245e32c3696e916d8c654a8bc82320c5f2b8da7515aa5c8`.

[APEX_CICD_E.27_Foundation_2x v2.0.0](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x/releases/tag/v2.0.0) uses source `c590048f59519821a6e6a8ab02b3b39677b60840` and archive SHA-256 `741710475f87985cf8ab940753814d5ef871f055de33390e4d1db00b0e5591c8`.

[APEX_CICD_E.27_Foundation_2x v2.0.1](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x/releases/tag/v2.0.1) uses source `3b14831cb1b8df1e32a1b2c6e134af9f5244d2e5` and archive SHA-256 `63d3a623153a3a2e8439665ce0df7587f7981b674e106acfb839b65e4cc81e67`.

The [release inventory](../E.27/tests/releases.json) is machine-readable. A3 downloads all four published archives, verifies checksums/source IDs, compares every archived file byte with its tagged Git source, then runs the actual SQLPlus installer/contracts against fresh Oracle schemas. Hosted jobs separately validate their exact revision before native GitHub release publication. The archived [1.x history](../E.27/tests/foundation-1x.bundle) and [2.x history](../E.27/tests/foundation-2x.bundle) preserve the Git exercise without storing credentials.

For baseline independence, peer snapshots before/after each baseline publication match exactly. The retained baseline schemas also remain unchanged. When 2.0.0 was published, 1.x had an unreleased maintenance commit ahead of its still-selected 1.1.0 release; that main SHA remained fixed throughout the publication. Independence here proves no peer update/release was required, not that every main branch is frozen forever at its initial commit.

## Native workflow and scope limits

Use the repository's manual Validate and release SQL simulation workflow to select a version. Its release job depends on the Oracle validation job and publishes the selected checked SHA, not whichever main happens to point to later. Existing baseline workflows and release URLs remain directly inspectable on GitHub. For a future maintenance release, record both repository state and intended source revision first, validate the revision, and use a new version/tag. No release overwrite or force push is part of this procedure.

The expected negative checks expose the original whitespace defect and missing prerequisite. The missing-prerequisite run correctly stopped with an O/S error; the initial matcher was corrected to recognize that output. An initial isolated regression launcher path failed preflight and was rerun with the absolute launcher path. Final ordered gates are separate from these development observations. No failed assertion was waived. The guide establishes bounded SQL-fixture transfer behavior; APEX migration, operational availability and production delivery remain outside E.27. E.28 introduces receiving PRs, E.29 runs the APEX demonstration, and E.30 introduces the full branch workflow.
