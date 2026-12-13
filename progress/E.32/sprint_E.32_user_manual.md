# Prepare Foundation tools and check your lesson

Draft E.32 learner reference. Runtime qualification and publication are pending.

[Walkthrough](sprint_E.32_increment_demo.md) · [Foundation prerequisites](../../docs/training/prerequisites.html) · [Requirement evidence](sprint_E.32_requirements_evidence.md)

## Start a fresh macOS Bash session

Use supported macOS with Apple Command Line Tools, network access to Homebrew/GitHub/Oracle, and permission to install native packages. The qualified vendor downloads in this edition target Apple Silicon; compatible existing tools can be selected explicitly. Windows and Linux execution are deferred. Tool installation and database installation are separate operations. Git-only lessons can keep the database stopped.

If Homebrew is absent, use the official installation at <https://brew.sh/>. Its installer explains any administrator action and post-install shell setup. Install Python and Git through Homebrew if your machine does not yet have them. These are native installers; Foundation does not implement a package manager.

```bash
/opt/homebrew/bin/brew install git python
```

On an Intel Mac with native Homebrew, use `/usr/local/bin/brew`. Do not substitute an Apple Silicon binary path on Intel. The qualified Oracle/Temurin download route currently requires Apple Silicon; an unsupported request refuses before installation.

### Acquire the setup checkout

Start anywhere in a new Bash terminal. The following sequence creates a new named directory under your home and gets the setup code; choose another unused directory if it already exists. GitHub authentication may be required for private repositories. Run `gh auth login` and `gh auth setup-git` once after installing GitHub CLI if the owner gave you private access; the check will report which access is missing.

```bash
FOUNDATION_CHECKOUT="$HOME/foundation-setup"
git clone https://github.com/rstyczynski/APEX_CICD.git "$FOUNDATION_CHECKOUT" &&
  cd "$FOUNDATION_CHECKOUT" &&
  cd "$(git rev-parse --show-toplevel)"
```

### Install or explicitly retain tools

The setup command asks native Homebrew for current stable Bash, Git, GitHub CLI, Python, Java, Podman CLI and SQLcl, then installs/upgrades those selections. It discovers Homebrew at its native prefix even when your fresh PATH contains only macOS system directories. It prints requested/resolved/actual versions and executable paths and saves a private home configuration. It does not create/start a VM or database. It may update existing native packages; retain a tool explicitly when you manage that installation yourself.

```bash
bash scripts/foundation.sh setup
```

The final lines give a JSON observation snapshot and a standalone HTML page. `FOUNDATION_READY` here means tool setup completed, not database or lesson readiness. Latest Java/SQLcl can be installed but still conflict with a historical lesson. Keep the report or open it with VS Code’s `code` command, which must be on PATH for file-viewing examples.

To retain existing compatible tools, repeat `--use` for each selected tool and include its absolute executable path. The path is never silently replaced. `--tools` limits this explicit setup to the tools named; it does not install a database or start Podman.

```bash
bash scripts/foundation.sh setup --tools bash,git,gh,python \
  --use bash="$(command -v bash)" \
  --use git="$(command -v git)" \
  --use gh="$(command -v gh)" \
  --use python="$(command -v python3)"
```

### Select the build required by your lesson

The maintained E.29 route requires SQLcl25.4.1.0, qualified build25.4.1.022.0618. The maintained E.30 standalone v5 route requires SQLcl25.4.2.0, qualified build25.4.2.37.1654. The selected Git checkout’s committed project metadata owns the release requirement; E.32 keeps the independently qualified full-build mapping. A different or unknown release refuses. Never edit project metadata to make the check accept a client.

The following explicit selections use the checksum-pinned vendor distributions, outside checkout scratch. They can coexist with latest Homebrew installations. The Java build matches the lessons’ existing handoff check. Choose the SQLcl command for your lesson, not both in one selection.

```bash
bash scripts/foundation.sh setup --tools java,sqlcl \
  --select java=21.0.12.1+1 --select sqlcl=25.4.1.022.0618
```

For the E.30 standalone v5 checkout:

```bash
bash scripts/foundation.sh setup --tools java,sqlcl \
  --select java=21.0.12.1+1 --select sqlcl=25.4.2.37.1654
```

An explicit unavailable version prints an actionable refusal and preserves the existing configuration. Use `brew info` to inspect native versions or retain an already installed compatible path; Foundation never substitutes another release.

### Use the selections in this terminal

The environment command reads your private selection file and emits shell-quoted PATH/JAVA_HOME exports. It installs nothing. Apply it in every new Bash terminal, including the VS Code integrated terminal. Keep this environment for the lesson’s next read-only tool check; do not run the older prepared-cache PATH block over it.

```bash
FOUNDATION_CHECKOUT="$HOME/foundation-setup"
FOUNDATION_ENV=$(bash "$FOUNDATION_CHECKOUT/scripts/foundation.sh" env) &&
  eval "$FOUNDATION_ENV"
```

Your configuration defaults to `~/.config/apex-cicd/foundation.json`, mode0600, outside Git and scratch. Use the same `--config` option on setup, check and env for a separate learner-managed selection. Credentials are stored separately and never added to this tool file.

## Check the selected Git operation

Choose the actual repositories for your lesson and transfer direction. Each sender/fetch/review repository uses `:read`; a receiver you will publish to uses `:write`. The check independently reads native GitHub API permissions and uses your selected Git executable for noninteractive HTTPS `ls-remote`. Sign-in alone does not establish access. A read-only review does not need publish permission; a future push can still be refused by branch protections or changed access.

The following E.32 example checks an explicitly selected receiver publication route. Replace the repository identity with the actual receiver assigned by your trainer when following another lesson.

```bash
bash scripts/foundation.sh check --lesson E28 --operation publish \
  --repo rstyczynski/APEX_CICD_E.32:write
```

For a review/fetch route with read authority only:

```bash
bash scripts/foundation.sh check --lesson E28 --operation review \
  --repo rstyczynski/APEX_CICD_E.32:read
```

Expect numbered passes and `FOUNDATION_READY`. Any failed or blocked result produces a nonzero exit and `FOUNDATION_ACTION_REQUIRED`. Correct every listed problem before continuing. For Git HTTPS failures with working API access, repair the credential helper with `gh auth setup-git` or ask the owner to confirm the exact repository URL and access. Readiness never pushes anything.

## Check an existing local database lesson

Create/start a local stack separately with the [existing Foundation lab instructions](../../docs/training/prerequisites.html#apex-lab-setup), then select its private E.31 instance record. Existing-stack initialization reports it unchanged; `--replace` is the explicit selected recreation action, and `--delete`/`--destroy` remove only the selected stack. Those commands retain their existing private credentials, native ownership, capacity admission and printable instance guide. Readiness does not call installation or cleanup.

### Inspect the selected native connection

Use the selected Podman CLI to inspect the named connection and machine. These reads do not create or start a VM. If it is absent or stopped, follow the linked existing create/start instructions explicitly. Do not initialize a new stack merely to fix a readiness error.

```bash
podman system connection list
podman machine inspect apex-cicd
podman --connection apex-cicd ps
```

### Describe the intended target

The descriptor contains addresses and references, never password values. The database is Oracle Net; the browser is HTTP. The expected database/PDB names must be confirmed by your operator, not inferred from a running container. The selected instance record and native database/ORDS labels, ports, network and ORDS pool must agree before the route can pass. A separately hosted stack is outside this increment; PBI-139 retains that proposal.

This example names the existing default Foundation instance. Use the actual instance’s names/ports and private password record shown by its instance guide. Create the descriptor in a private home directory with mode0600.

```bash
mkdir -p "$HOME/.config/apex-cicd"
(umask 077; cat > "$HOME/.config/apex-cicd/foundation-target.json" <<JSON
{
  "service": "//127.0.0.1:1521/FREEPDB1",
  "ords": "http://127.0.0.1:8080/ords/",
  "database": "FREE",
  "pdb": "FREEPDB1",
  "password_file": "$HOME/.config/apex-cicd/passwords.json",
  "password_record": "apex-cicd/foundation/default",
  "podman_connection": "apex-cicd"
}
JSON
)
```

### Run the read-only check immediately before native work

Pass the exact Git checkout that will be processed, not the setup checkout. Keep the same environment for SQLcl and the existing next tool check. This command reads tools, selected HEAD metadata, GitHub/Git access, native Podman bindings, Oracle identity/registry/workspace, ORDS HTTP and APEX static version. It reads a cached private credential to authenticate but does not rotate it, reset apps, create schemas or deploy anything.

```bash
bash scripts/foundation.sh check --lesson E29 --operation database \
  --repo rstyczynski/APEX_CICD_E.32:read \
  --project "$HOME/foundation-e29-receiver" \
  --target "$HOME/.config/apex-cicd/foundation-target.json"
```

`foundation-e29-receiver` must be your actual existing learner clone; the lesson supplies its acquisition steps. For E.30, select E30 and that exercise’s v5 source checkout plus its matching SQLcl build. The check refuses wrong/missing metadata rather than rewriting it. On a mismatched client, select the requested full build, reapply env, then rerun the same check. For a wrong PDB/endpoint or private password mismatch, confirm the operator’s intended target and record; do not silently redirect to a different stack or use replacement as recovery.

### Keep, print, disable or regenerate the report

Each completed setup/check prints its timestamped JSON and HTML paths. The HTML has the same selected tools/results/configuration/next actions as the terminal and labels live observations separately from saved snapshots. Its Print / Save PDF control opens the browser print interface. Private password file/record and a retrieval command are shown without values; use retrieval only in a private terminal when a login actually asks for it.

For an explicit output basename and no new HTML:

```bash
bash scripts/foundation.sh check --lesson E28 --operation review \
  --repo rstyczynski/APEX_CICD_E.32:read \
  --output "$HOME/foundation-check-no-html" --no-html
```

The regeneration command below reads that safe JSON snapshot and writes new offline HTML. It does not probe tools, reinstall or mutate the lab. Its historical label means it cannot establish readiness now.

```bash
bash scripts/foundation.sh report \
  --snapshot "$HOME/foundation-check-no-html.json" \
  --html "$HOME/foundation-check-kept.html"
code "$HOME/foundation-check-kept.html"
```

Open the HTML in your browser to use Print / Save PDF. Select a fresh output name for another run; previous reports are retained.

## Use the same route in VS Code

Open this setup checkout in VS Code, choose **Terminal → New Terminal**, and select Bash from the terminal profile menu. Apply the same `foundation.sh env` block in this terminal; it does not inherit another terminal’s variables. Run the same check and inspect its visible terminal result before switching to the lesson’s checkout. The [gallery](screenshots/index.html) records actual integrated-terminal/report interactions; screenshots support native checks rather than replace them.

## Supporting evidence and limits

The [design](sprint_E.32_design.md) owns implementation choices. [Test results](sprint_E.32_tests.md) owns actual source/tool/target receipts; [requirement checklist](sprint_E.32_requirements_evidence.md) distinguishes mandatory acceptance and unrun work. [Handover](sprint_E.32_handover.md) links the walkthrough/deck, screenshots and [accessible conversation archive](chat/index.html). Prepared-host/fresh-shell evidence does not establish a newly imaged macOS machine, Windows/Linux readiness, or separately hosted stack setup.
