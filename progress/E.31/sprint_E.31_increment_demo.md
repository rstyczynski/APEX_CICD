# E.31 current installation and replacement walkthrough

This current walkthrough follows the [29-slide editable deck](sprint_E.31_increment_demo.pptx) and [operating manual](sprint_E.31_user_manual.md). The [PO decision](replace-contract-20261213.md) supersedes the earlier implicit all-stack replacement contract. The original source03960549 qualification remains in its [test record](sprint_E.31_tests.md); it does not qualify this revision. Tests and installer execution were not run at the PO’s request. The [gallery](screenshots/index.html) retains actual original browser and user-provided Desktop captures, with their recorded limits.

## 1. Select the VM and inspect (slides 6–8)

The manual explains VM creation/startup and native read-only inventory before this helper. Use a private Bash terminal at the checkout root; code must be on PATH for its viewer commands. The list helper reads native labels/names and ownership without installing or deleting resources; private lock state may be created.

```bash
cd "$(git rev-parse --show-toplevel)"
python3 scripts/apex-lab.py list --connection apex-cicd --lab foundation
```

Expected: native resources and READ_ONLY_INVENTORY. Inspect VM CPU/memory/storage as described in the manual. Starting the VM alone does not install Oracle/APEX/ORDS.

## 2. Create or report the selected stack (slides 9–12)

The Foundation wrapper prepares/checks pinned clients, then invokes the native stack adapter and workspace provisioner explained with full SQL in the manual. If another has any surviving selected resource, the adapter prints STACK_EXISTS, native properties and available cached connection/password hints, explains --replace and returns successfully without installation or cleanup. If absent, it checks supported pins, ownership, ports and capacity, saves defaults privately, installs native Database/APEX/ORDS and provisions E1_DEV_C/LAB_USER. Other stacks remain.

```bash
bash docs/training/scripts/setup-apex-lab.sh --install \
  --stack another --database-version 23.26.3 --apex-version 24.2 \
  --db-port 1523 --http-port 8082
```

Existing output is informative, not readiness. Cached version/port/password hints can be stale; a missing selected cache record is explicitly reported. Successful new installation instead includes native verification and INSTANCE_SUMMARY. Never send HTTP to the database listener: browser HTTP is http://127.0.0.1:8082/ords/; SQLcl/SQL*Plus uses //127.0.0.1:1523/FREEPDB1. The summary identifies the private file and record and provides exact selected-instance retrieval commands without printing passwords.

## 3. Replace only the named stack (slide 13)

The same installer now receives explicit deletion authority for another through --replace. The owned database data, APEX static assets, ORDS configuration and secret are discarded/recreated. Other stacks remain. Ownership/identity, foreign-consumer, capacity and port checks precede deletion. This is a separate destructive choice, not an instruction to run after every informative report.

```bash
bash docs/training/scripts/setup-apex-lab.sh --install \
  --replace --stack another \
  --database-version 23.26.3 --apex-version 24.2 \
  --db-port 1523 --http-port 8082
```

The removed --preserve-existing and --overwrite flags are rejected. To create a second independent stack, choose another unused name and free ports without either old flag. A different pending cleanup selection must first be resumed through its original complete standalone cleanup.

## 4. Access and inspect (slides 14–20)

The manual explains the native SQL/HTTP/private authentication performed by verify. Use it when an actual readiness result is needed; it is separate from cached existing-stack reporting.

```bash
python3 scripts/apex-lab.py verify --connection apex-cicd \
  --lab foundation --stack another
```

Use the selected instance’s private password retrieval only in an unrecorded interactive terminal; see the full explanation and commands in the manual. ADMIN belongs to INTERNAL, LAB_USER to E1_DEV_C. The new summary handles a custom --cache selection consistently. No password values belong in this demonstration recording.

Podman Desktop is an optional native Podman management GUI. Select the intended engine, then inspect Containers, Volumes and Networks. Slides17–19 show the user-provided another views with ports1523/8082 and named persisted resources. [Observed scope and provenance](tests/podman-desktop-user-observation.html) are explicit; the GUI’s podman label alone does not prove the VM name. Slide20 retains the original qualified beta browser sign-in, a different execution from the supplied Desktop views.

## 5. Cleanup and evidence (slides 21–29)

The cleanup helper independently validates selected native resources and consumers. Its dry-run form reports the plan without removal. This is optional preparation for a deliberate deletion, not a required step after inspection.

```bash
bash scripts/apex-destroy.sh --stack another --dry-run
```

After reviewing the intended scope, selected cleanup removes another and its data only:

```bash
bash scripts/apex-destroy.sh --stack another
```

A separate explicit all-stack alternative, explained in the manual, removes every owned foundation stack and its data:

```bash
bash scripts/apex-destroy.sh --lab foundation --all
```

Cleanup enumerates DELETED, ALREADY ABSENT and RETAINED, and rechecks the same selected container identity before native force removal after a graceful failure. Foreign objects/shared data remain guarded. The original APEX24.1 failure and later26.1 qualification are historical, revision-specific evidence, not a current replay. The [handover](sprint_E.31_handover.md), [checklist](sprint_E.31_requirements_evidence.md) and [current decision](replace-contract-20261213.md) distinguish completed delivery from the explicitly unrun runtime checks.

Slide map: cover/agenda1–2; native responsibilities/current PO contract3–5; versions/VM/inventory/create-or-report6–10; additional stack/selected replacement/access/private defaults/Desktop/browser11–20; cleanup/recovery21–24; evidence/scope/discussion25–29. All29 slides are rendered and inspected as documentation artifacts. Original test commands are not being rerun.
