# E.32 functional and quality verification

Formal A2/A3 are pending construction review. Regression:none is explicit PLAN/PO scope, not an omitted completion gate. [Design/test specification](sprint_E.32_design.md#test-specification) owns the exact selectors; [requirements](sprint_E.32_requirements_evidence.md) owns acceptance coverage.

## Development observations

The unit selectors currently execute twelve focused methods and pass. Doubles qualify selection/privacy/refusal/report contracts, not installation or live readiness. The skeleton RED log preserves the expected initial failures. The original native setup refused after Homebrew’s Podman dependency-link conflict and wrong SQLcl executable discovery; the fixed native retry passes all seven actual clients. Separate pinned vendor setup and compatible retained tools pass. A live E.29 check confirms selected project/client/Java, real GitHub and Git HTTPS, actual owned VM/container/port/network/pool binding, Oracle identity/version, APEX registry/workspace/ordinary user and ORDS/static response. These observations are dated/candidate-specific development evidence; no historical E.31 pass attests this code.

The first hosted read-token workflow run is real native macOS and confirms a contents:read token refuses publication before any push/reset/deploy while actual Git HTTPS succeeds. The exact final-candidate companion synchronization and source-bound rerun remain pending.

## Formal quality gates

A2 unit: pending. A3 native integration: pending. A3 delivery/UI: pending. No A1 or B gates selected. No integration percentage is used to waive a mandatory criterion.

## Visual and handover checks

Two actual isolated VS Code window captures are retained. The capture host subsequently failed; resetting/reacquiring native app and both browser routes did not restore it. Report HTML/print, subsequent terminal/refusal/recovery, gallery/archive browser navigation and final supplied slide inspection remain required. Static markup/source checks cannot stand in for these observations. [Capture gap](screenshots/capture-gap.md).

## Artifacts

[Expected skeleton failures](tests/design-red.log), [initial native setup](tests/dev-latest.log), [failed snapshot](tests/dev-latest.json), [native retry](tests/dev-latest-retry.log), [retry snapshot](tests/dev-latest-retry.json), [qualified vendor setup](tests/dev-qualified.log), [retained compatible paths](tests/dev-retained.log), [real E.29 readiness](tests/dev-readiness.log), [readiness snapshot](tests/dev-readiness.json), [first hosted read-token log](tests/readonly-token.log), [screenshot index](screenshots/index.md). Final gate logs and native receipts will be added when executed.
