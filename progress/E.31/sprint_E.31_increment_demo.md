# E.31 installation and cleanup walkthrough

Status: native rehearsal and actual browser sign-in verified; final release state is in the handover. Goal: install requested supported Oracle/APEX stacks, explicitly preserve two usable stacks, verify actual versions/private defaults and remove selected/all owned data. PBI-136 / [FR-26](../../docs/srs.md#fr-26--select-and-replace-local-oracleapex-stacks).

The [manual](sprint_E.31_user_manual.md) explains the scripts, private input, complete project-authored SQL, prerequisites and recovery before invocation. Use it alongside this sequence. The [gallery](screenshots/index.html) contains only actual available captures and records gaps. The [21-slide handover deck](sprint_E.31_increment_demo.pptx) follows the same sequence; its actual screenshot on slide 13 has a textual evidence reference to the captured browser outcome.

## 1. Start with a known lab (slides 6–7)

Use a qualified Apple Silicon Bash/Podman host and an APEX_CICD checkout. The default foundation lab is destructive when initialized. The acceptance replay instead uses e31lab, separate high loopback ports and synthetic data; retained apex-db/apex-ords and earlier experiment containers remain outside its removal selection. Read the actual starting inventory and workspace fingerprint in the [test record](sprint_E.31_tests.md).

The list helper reads native resource identities/labels and changes no Podman/Oracle resources. It may create private lock state. Run from the checkout root:

```bash
cd "$(git rev-parse --show-toplevel)"
python3 scripts/apex-lab.py list --lab e31lab \
  --cache "$HOME/.config/apex-cicd-e31/passwords.json"
```

Expected: the selected native resources followed by READ_ONLY_INVENTORY. On an empty qualification lab the count is zero. Resolve ownership or unavailable-engine errors before proceeding.

## 2. Install alpha (slides 8–9)

The Foundation wrapper reuses the native clients/Oracle/APEX/ORDS installation and workspace SQL explained in the manual. The adapter validates pins/ownership/ports, selects default all-stack removal within e31lab, saves generated defaults privately and starts independent native resources. This command deletes any existing owned e31lab stack data.

```bash
bash docs/training/scripts/setup-apex-lab.sh --install \
  --lab e31lab --stack alpha \
  --cache "$HOME/.config/apex-cicd-e31/passwords.json" \
  --database-version 23.26.3 --apex-version 24.2 \
  --db-port 31521 --http-port 38080
```

Expected: native versions, APEX registry VALID/no invalid objects, PRIVATE_PASSWORDS_OK, workspace readiness and STACK_READY. The actual first development result is in [dev-first-install.log](tests/dev-first-install.log). The final replay must use the final candidate and an empty disposable namespace.

## 3. Preserve a second stack (slides 10–13)

The same initializer takes explicit preservation, another stack name and unused ports. Its separate volumes prevent APEX static/configuration/data sharing. The 26.1/26.1.1 pair below passed native qualification and actual browser sign-in; the earlier 24.1 failure remains a separate experiment result.

```bash
bash docs/training/scripts/setup-apex-lab.sh --install \
  --lab e31lab --stack beta --preserve-existing \
  --cache "$HOME/.config/apex-cicd-e31/passwords.json" \
  --database-version 23.26.3 --apex-version 26.1 \
  --db-port 31522 --http-port 38081
```

Verify both selected targets using the adapter's native SQL/HTTP/private checks. Actual ADMIN sign-in succeeded on both endpoints; the gallery records their starting and authenticated views. Do not copy secret output into a recording or chat. Alpha uses http://127.0.0.1:38080/ords/ and //127.0.0.1:31521/FREEPDB1; beta uses 38081 and 31522 respectively. The manual identifies ADMIN/LAB_USER and private cache retrieval.

```bash
python3 scripts/apex-lab.py verify --lab e31lab --stack alpha \
  --cache "$HOME/.config/apex-cicd-e31/passwords.json"
python3 scripts/apex-lab.py verify --lab e31lab --stack beta \
  --cache "$HOME/.config/apex-cicd-e31/passwords.json"
```

## 4. Check deletion and recovery (slides 14–16)

The standalone cleanup helper validates the complete selected native set and consumers before removal. A dry-run prints that plan. A real selected cleanup removes its containers and persisted data, keeping the other stack and unrelated workload. The acceptance helper asserts exact SQL sentinels and native identities before/after; its tests are evidence rather than a substitute for the visible operating commands.

```bash
bash scripts/apex-destroy.sh --lab e31lab --stack beta --dry-run \
  --cache "$HOME/.config/apex-cicd-e31/passwords.json"
bash scripts/apex-destroy.sh --lab e31lab --stack beta \
  --cache "$HOME/.config/apex-cicd-e31/passwords.json"
```

A native refusal stops the operation. If removal began, retry the entire original selection or --all so saved native identities can be checked; different selections and replacement objects refuse before further mutation. A stale password is repaired with a hidden cache update after the real server change, followed by verification, never destructive reinitialization. The [24.1 failure record](tests/apex-24.1-compatibility-failure.md) explains the rejected native candidate.

## 5. Exercise default and all cleanup (slides 15, 17–21)

Plain initialization always uses default all-stack cleanup in the selected lab. The final acceptance sequence recreates beta, then initializes gamma without preservation and verifies alpha/beta resources/data are absent. It preserves delta next, verifies independent sentinels on gamma/delta, then runs the standalone all cleanup below and checks both are gone while unrelated data remains.

```bash
bash scripts/apex-destroy.sh --lab e31lab --all \
  --cache "$HOME/.config/apex-cicd-e31/passwords.json"
```

The final live helper performs the precise data/identity and private-password checks specified in the design. It refuses a nonempty starting qualification namespace. It is a destructive test fixture, not the user-facing platform initializer; no GitHub Actions or SQLcl PROJECT pipeline is hidden inside it.

```bash
bash tests/run.sh --integration --new-only progress/E.31/new_tests.manifest
```

The complete native rehearsal passed on 03960549 (A3 2/2), followed by actual browser sign-in and local navigation checks. Use the [handover](sprint_E.31_handover.md) and [checklist](sprint_E.31_requirements_evidence.md) for final results, current limits and actual decisions. PBI-137/138/139 are outside E.31; no extra future sprint is started by this walkthrough.
