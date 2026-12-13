# E.31 post-closure installer corrections — 2026-12-13

## Authority and verification boundary

The Product Owner reported the real failed commands in this chat and explicitly requested bug registration and fixes: explain the error cause, validate installation capacity before installation, document inspection of the apex-cicd VM, and retain PBI-136's default overwrite requirement. The earlier instruction not to execute tests remains in force. No tests, syntax/compile checks, installation, cleanup, container stop/start, VM resize or password operation were executed for this correction. Source reading and the earlier read-only native diagnostics are evidence of the original defect, not proof that this patch works. The closed E.31 decision is historical; its qualification hashes do not qualify these changes.

Repository-wide numbering was checked against BUGS.md, every current sprint bug log and their available Git history. Highest previously issued number was 192; 193–195 were unused. Register three related defects separately in the root register under local RUP P16, without reopening or changing the sprint/backlog lifecycle.

## Observed failures before correction

Default command:

```bash
bash docs/training/scripts/setup-apex-lab.sh --install \
  --database-version 23.26.3 --apex-version 24.2
```

Observed result:

```text
ERROR: Untargeted container uses selected network: e12-regression-db
```

The existing apex-db/apex-ords topology owns database/configuration/static volumes, while e12-regression-db also uses apex-net. Listing the seven selected stack resources worked, but initialization refused before replacement. The earlier advice to add --preserve-existing was an alternative behavior, not satisfaction of the requested default overwrite.

The user then explicitly preserved the old stack and created another at database port 1523 and HTTP 8082. Native APEX24.2 installation reached ORDS25.3.0.r2671248; the entrypoint printed Killed, and the adapter reported only Native install failed; cached defaults retained.

Earlier read-only diagnostics in this chat used native podman inspect, machine inspect, ps, stats, machine ssh/journalctl/free, and timestamp-bounded podman events. Findings:

- VM allocation: 4 CPUs, 12288 MiB RAM, 50-GiB disk; no swap.
- Five running databases included the original foundation DB, e12-regression-db, both retained E.31 handover DBs and apex-another-db. Retained handover workloads contributed to the pressure.
- Native events identified apex-another-ords-install as da9e0d96d463b9921e45d0b9c1e58cca31142011a94ef1a985ada690a7b96bf7; died/remove exit137.
- The kernel at 2026-12-13 08:57:08 VM local time reported global_oom and task=java in that exact libpod container cgroup, followed by Out of memory: Killed process258808(java).
- A later snapshot showed approximately925792KiB MemAvailable and roughly10GiB used. It is not a measurement of free memory at installer startup.

Exact diagnostic query shapes:

```bash
podman --connection apex-cicd events \
  --since '2026-12-13T07:40:00Z' --until '2026-12-13T08:10:00Z' \
  --filter container=apex-another-ords-install \
  --format '{{.Time}} {{.Name}} {{.ID}} {{.Status}} {{.ContainerExitCode}}'
podman machine ssh apex-cicd \
  "sudo journalctl -k --since '2026-12-13 07:40:00 UTC' --until '2026-12-13 08:10:00 UTC' --no-pager | grep -Ei 'oom|out of memory|killed process'"
```

These queries were observations preceding the patch, not a test of the changed installer. The unrelated broker stop in the user's terminal is not attributed as the cause: native kernel/container evidence establishes this OOM.

## Implemented source corrections — not executed

BUG-193: capacity_preflight in scripts/apex-lab.py reads native VM CPU count, /proc/meminfo MemAvailable, native container storage free space and checkout download free space. It runs before downloads/cleanup/database creation and repeats after pulls. It credits only anonymous/shared memory and volume disk blocks belonging to the actual selected removal plan. It does not double-count file cache or assume untargeted stacks will stop. The planning budgets are implementation choices: 4CPUs, 5GiB memory, 10GiB VM storage, 2GiB local download space. Native apex-ords-install.sh also requires2GiB available immediately before launching the Java installer. Failure is explicit and fail-closed if measurements cannot be read. These checks are a snapshot, not a resource reservation or a proof that concurrent workloads cannot exhaust memory later.

BUG-194: native installer stages and failure exit codes are emitted explicitly. The Python adapter consults bounded native Podman events and the native VM kernel journal, correlating the actual transient installer container ID before claiming OOM. Exit137 without matching evidence remains SIGKILL/OOM-unconfirmed. Raw kernel/credential output is not printed. Partial resources and cached defaults remain for inspection.

BUG-195: default initialization still selects every owned stack/data in the selected lab for replacement. When an untargeted container uses only a selected network, retain the native network and its consumers, record its exact native identity in the existing home lifecycle record, remove/recreate the owned DB/ORDS/data/config/static resources, and reuse the validated network. Do not retain the old DB merely to avoid this case. Standalone cleanup still refuses removal of a consumed network; untargeted data-volume/secret consumers remain a refusal in replacement too. Retained identity records support interruption/retry and are cleared if that network is subsequently deleted through a validated cleanup. No new framework, network migration, VM replacement or forced removal is introduced.

Manual: explicit VM location/create/start instructions and read-only inventory, memory, filesystem, volume/network and native storage commands; clear default overwrite versus explicit preservation; preflight budgets/limits; stage/OOM failure explanation. Changes are local pending validation, not a published learner edition.

## Checks prepared, not run

Focused assertions were added to tests/apex_lab.py under the existing unit selectors: insufficient-memory preservation refusal; selected replacement reclaim; file-cache non-double-counting; disk refusal; exact-container OOM correlation versus unrelated OOM; default replacement retaining the consumed network while selecting database/data; retained legacy network identity/retry and selection isolation. No execution result is claimed.

Required future verification, when authorized: focused unit groups and the affected real disposable native replacement/preservation paths, resource-refusal before mutation, actual stage/OOM reporting, legacy shared-network replacement with unrelated network/data retention, interruption/retry and changed-identity refusal. Keep root bugs open until those checks establish resolution. Do not rerun the previous 03960549 acceptance claims against this unqualified source.
