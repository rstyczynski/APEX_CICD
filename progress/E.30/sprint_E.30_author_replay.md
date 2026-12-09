# E.30 local Podman authoring replay

This runnable companion uses the disposable E30_AUTHOR_REPLAY schema and app
830003. It leaves the original author alone. Run from the APEX_CICD progress
checkout in Bash. The [main manual](sprint_E.30_user_manual.html) describes the
shared story and the [provisioner](../../sprint-work/E.30/prepare_author_replay.py)
creates the clone, account and Git-ignored credentials. Native SQLcl PROJECT
owns export, staging, verification, release and packaging; Git owns commits.
Complete the [shared local APEX lab prerequisites](https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/#apex-lab-setup) and export the tool cache path in this terminal.

## Prepare

The provisioner verifies/downloads the baseline, deploys it, exports the new
author's initial source and commits that source as the local baseline. It
creates local release/develop comparison branches. Read the provisioning SQL
in the main manual before invoking it. It refuses existing accounts or targets.

```bash
set -e
bash docs/training/scripts/setup-apex-lab.sh --check
E30_AUTHOR_CLONE="$(mktemp -d "${TMPDIR:-/tmp}/e30-author-lesson.XXXXXX")/foundation1"
python3 sprint-work/E.30/prepare_author_replay.py --directory "$E30_AUTHOR_CLONE"
export E29_TRANSIENT_INPUT="$E30_AUTHOR_CLONE/.tutorial-local/role-input.json"
```

The private JSON is generated automatically inside the clone. Never add it to
Git. The provisioner configures local exclusion and restrictive permissions.


## Patch export

Trim the name before adding the greeting. Save the native exported source before staging.

```sql
create or replace function format_message(p_name varchar2) return varchar2 is
begin
return 'Hello '||trim(p_name);
end;
/
project export -objects FORMAT_MESSAGE -schemas E30_AUTHOR_REPLAY
```

The following invocation executes exactly the SQL above as the generated author and records redacted output after the helper checks the SQLcl release/build.

```bash
python3 sprint-work/E.30/native.py "$E30_AUTHOR_CLONE" progress/E.30/tests/replay-author-trim-export.sql "$E30_AUTHOR_CLONE/.tutorial-local/patch-export.log" --role author
git -C "$E30_AUTHOR_CLONE" add src
git -C "$E30_AUTHOR_CLONE" diff --cached --stat
git -C "$E30_AUTHOR_CLONE" commit -m "Record patch source export before native staging"
```

**Checkpoint:** The exported function changes are committed. Uncommitted exports can be omitted from staging despite successful stage/verify messages.

### Stage And Verify

Compare committed source with the local release baseline and run native verification.

```sql
project stage -branch-name release
project verify -compared-branch-name release -verbose
```

Run the displayed SQL using one visible native invocation:

```bash
python3 sprint-work/E.30/native.py "$E30_AUTHOR_CLONE" progress/E.30/tests/stage-native-patch.sql "$E30_AUTHOR_CLONE/.tutorial-local/patch-stage.log" --role author
```

### Freeze Release

Freeze the staged native release under the version shown below.

```sql
project release -version 1.2.1
```

Run the displayed SQL using one visible native invocation:

```bash
python3 sprint-work/E.30/native.py "$E30_AUTHOR_CLONE" progress/E.30/tests/release-native-patch.sql "$E30_AUTHOR_CLONE/.tutorial-local/patch-release.log" --role author
```

### Generate Archive

Create the native ZIP from the frozen release; inspect its inventory for the changed functions before accepting it.

```sql
project gen-artifact -name e30-patch -version 1.2.1 -format zip
```

Run the displayed SQL using one visible native invocation:

```bash
python3 sprint-work/E.30/native.py "$E30_AUTHOR_CLONE" progress/E.30/tests/package-native-patch.sql "$E30_AUTHOR_CLONE/.tutorial-local/patch-package.log" --role author
```

### Record the frozen patch

Commit the generated native distribution and metadata in this disposable clone. Move the local develop comparison branch to this recorded patch before starting the minor change.

```bash
git -C "$E30_AUTHOR_CLONE" add src dist .dbtools/project.config.json
git -C "$E30_AUTHOR_CLONE" commit -m "Freeze native patch authoring replay"
git -C "$E30_AUTHOR_CLONE" branch -f develop HEAD
```

## Minor export

Add the 80-character prerequisite and make the formatter use it. Save the native exported source before staging.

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

project export -objects GREETING_LIMIT,FORMAT_MESSAGE -schemas E30_AUTHOR_REPLAY
```

The following invocation executes exactly the SQL above as the generated author and records redacted output after the helper checks the SQLcl release/build.

```bash
python3 sprint-work/E.30/native.py "$E30_AUTHOR_CLONE" progress/E.30/tests/replay-author-minor-export.sql "$E30_AUTHOR_CLONE/.tutorial-local/minor-export.log" --role author
git -C "$E30_AUTHOR_CLONE" add src
git -C "$E30_AUTHOR_CLONE" diff --cached --stat
git -C "$E30_AUTHOR_CLONE" commit -m "Record minor source export before native staging"
```

**Checkpoint:** The exported function changes are committed. Uncommitted exports can be omitted from staging despite successful stage/verify messages.

### Stage And Verify

Compare committed source with the local develop baseline and run native verification.

```sql
project stage -branch-name develop
project verify -compared-branch-name develop -verbose
```

Run the displayed SQL using one visible native invocation:

```bash
python3 sprint-work/E.30/native.py "$E30_AUTHOR_CLONE" progress/E.30/tests/stage-native-minor.sql "$E30_AUTHOR_CLONE/.tutorial-local/minor-stage.log" --role author
```

### Freeze Release

Freeze the staged native release under the version shown below.

```sql
project release -version 1.3.0
```

Run the displayed SQL using one visible native invocation:

```bash
python3 sprint-work/E.30/native.py "$E30_AUTHOR_CLONE" progress/E.30/tests/release-native-minor.sql "$E30_AUTHOR_CLONE/.tutorial-local/minor-release.log" --role author
```

### Generate Archive

Create the native ZIP from the frozen release; inspect its inventory for the changed functions before accepting it.

```sql
project gen-artifact -name e30-minor -version 1.3.0 -format zip
```

Run the displayed SQL using one visible native invocation:

```bash
python3 sprint-work/E.30/native.py "$E30_AUTHOR_CLONE" progress/E.30/tests/package-native-minor.sql "$E30_AUTHOR_CLONE/.tutorial-local/minor-package.log" --role author
```

### Record the frozen minor

Commit the generated native distribution and metadata in this disposable clone.

```bash
git -C "$E30_AUTHOR_CLONE" add src dist .dbtools/project.config.json
git -C "$E30_AUTHOR_CLONE" commit -m "Freeze native minor authoring replay"
```

## Cleanup

Copy only nonsecret logs and archives you want to retain first. The cleanup
helper verifies the app/schema ownership pair, removes app 830003, unregisters
the schema and drops E30_AUTHOR_REPLAY CASCADE. After its success marker, discard
the disposable clone, which also removes credentials and downloads.

```bash
(
  set -eu
  case "$(basename "$(dirname "$E30_AUTHOR_CLONE")")/$(basename "$E30_AUTHOR_CLONE")" in
    e30-author-lesson.??????/foundation1) ;;
    *) printf '%s\n' 'Select the author clone created by this exercise' >&2; exit 1 ;;
  esac
  test "$E29_TRANSIENT_INPUT" = "$E30_AUTHOR_CLONE/.tutorial-local/role-input.json"
  test -f "$E29_TRANSIENT_INPUT"
  python3 docs/training/scripts/cleanup_target.py e30-author
  rm -rf -- "$E30_AUTHOR_CLONE"
)
unset E29_TRANSIENT_INPUT E30_AUTHOR_CLONE
```

No remote push, PR or release publication is performed by this local replay.

## Version history

### 1.0.0 · Updated 2026-12-09 11:55 UTC+01:00

1. Linked the authoring replay to the shared local lab setup and added its readiness check before creating an author.
