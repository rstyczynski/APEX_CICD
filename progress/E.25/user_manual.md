# E.25 operating reference

Use the [end-to-end walkthrough](sprint_E.25_increment_demo.md) and [matching PPTX](sprint_E.25_increment_demo.pptx) in order. The [checklist](requirements-evidence.md), [tests](sprint_E.25_tests.md), [comparison](comparison.md), [mixed limitation](mixed-staging-result.md), [gallery](screenshots/index.html) and [chat](chat/index.html) separate operating instructions, acceptance and evidence.

## Supported tasks and prerequisites

Inspect the pinned controller, actual native source/artifacts and signed reports, recheck genuine fault/clean status propagation and candidate freshness, inspect the saved actual UI journey, and reproduce read-only browser/retention checks on the owned prepared target. Read-only evidence inspection requires Git, Node 24, Python 3, gh authenticated to public native attestations, unzip and actionlint. The exact controller is reconstructed from artifacts/verifier-controller-final.bundle with its lockfile dependencies as explained in walkthrough stage 1. Optional file viewing uses code progress/E.25 after the VS Code code command is on PATH.

Live UI/SQL additionally needs the existing apex-cicd Podman VM and explicit connection, apex-db/E25PDB, e25-ords on loopback 8185, outside-checkout transient native profiles and privately supplied application login. SQLcl must be exactly 26.3.2.330.1443 for this Git state. The cache holds binaries only; no scratch credential/settings authority. New host/operator provisioning remains separately owned NFR-4/PBI-054 work. The native workflow declares fresh hosted tools, checksums and private RUNNER_TEMP preparation/cleanup independently.

## Recovery and limits

Use podman --connection apex-cicd for this prepared VM; the host default points elsewhere. For HTTP 571 inspect the actual ORDS pool, then use native ORDS secret configuration for the owned clone with a new privately supplied secret. Never copy or print the retained E.1 accommodation record, and never put private profiles/passwords in a checkout, artifact, screenshot or GitHub source. For an invalidated browser session, reopen the base app URL and sign in. Do not save passwords.

E24_USER has PL permission; DE rejects. E25-UI-01 is retained and intentionally duplicates. Use a distinct owned synthetic key for another success and preserve its effect in independent assertions. The native workflow's cleanup_failure flag intentionally fails after actual cleanup and exists only for controlled qualification. A failed cleanup/status blocks accepted merge, even when Oracle tests pass. Do not bypass main branch protection or reuse a selective report to accept another complete candidate.

Classic and APEXlang independent native stages pass but combined verification fails in both global modes. Do not deploy the mixed diagnostic or convert it to common format and claim mixed success. Supported alternatives are recorded for a Product Owner decision. Compiler success alone does not establish application behavior. This synthetic replay does not establish every original Hello/World UI operation, independent human reproducibility, failed-import ledger repair, production readiness or Lifecycle Architecture acceptance.

## Viewing saved work

After the explanation above, optional editor inspection:

```bash
cd "$(git rev-parse --show-toplevel)"
code progress/E.25
```

The HTML gallery and chat indexes open directly from the checkout without a server or external assets. Tool activity stays separate from the readable conversation. Source/accounting and internal reasoning are not rendered as chat messages. The indexes disclose exact coverage and redactions.
