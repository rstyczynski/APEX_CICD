# Sprint E.32 implementation

Status: construction reviewed in rounds1–5; formal A2, native A3 and recovered delivery/UI acceptance pass. Phase4 accepted by quality3; actual release/live checks and independent documentation11 pass; [closure](sprint_E.32_closure.md) records accepted completion. [Design](sprint_E.32_design.md) · [Requirements](sprint_E.32_requirements_evidence.md) · [Operating reference](sprint_E.32_user_manual.md).

## PBI-137

`scripts/foundation.sh` starts from its own location, discovers native macOS Homebrew with a minimal PATH, and bootstraps Python only for explicit setup. `foundation.py` uses native Homebrew resolution/install/upgrade and the existing qualified Oracle/Temurin pins, supports latest-stable/explicit version/retained executable selection and stores private mode0600 home configuration. Existing selections remain unless explicitly changed; a failed selection leaves the prior file intact. `env` supplies shell-quoted native bin paths and JAVA_HOME. Newer clients coexist with qualified lesson builds; no project metadata changes.

The first real native run found a cask-path defect and a host libkrun dependency-link conflict. [BUG-199 and operational record](sprint_E.32_bugs.md) distinguish the corrected adapter from native host behavior. Actual latest-stable retry resolves Bash5.3.20, Git2.56.1, gh2.107.0, Python3.15.3, Java27.0.1.1, Podman6.2.1 and SQLcl26.3.2.330.1443. The separate checksum-pinned private vendor selection observes Java21.0.12.1+1-LTS and SQLcl25.4.1.0/build25.4.1.022.0618. These dated development observations are retained alongside the fresh current-candidate formal receipts in the test record.

## PBI-138

`check` probes selected executables and independently checks repository role/operation API permission and noninteractive Git HTTPS. E.29/E.30 add committed Git metadata versus qualified full SQLcl build and actual Java handoff. Source, SQLcl and Java diagnostics remain separate. Selected local target descriptors refer to an existing E.31 private record; native connection/VM, container ownership, both endpoint bindings, exact network identity and ORDS pool must agree. Existing endpoint/Oracle identity/APEX/workspace checks execute through explicitly selected tools. No database or Podman installation/start/reset/deployment/cleanup is called by readiness. Private Oracle diagnostics are suppressed to safe native codes.

One timestamped safe snapshot feeds the numbered terminal summary and escaped, offline printable HTML. `--no-html` and `report --snapshot ... --html ...` separate display generation from live checks. Reports label historical regeneration and distinguish HTTP from Oracle Net. Configuration/credential references and next steps appear without passwords. [Native development readiness](tests/dev-readiness.log) passes actual Oracle23.26.3.0.0, FREE/FREEPDB1, APEX24.2 VALID and ordinary E1_DEV_C/LAB_USER, with independently bound ORDS/static response. The actual hosted E.32 read-token scenario refuses publication while allowing Git HTTPS. Current exact-source qualification passes native A3 and hosted run49123086806; actual UI/print acceptance remains pending.

Review explicitly selects --review-pr NUMBER for the actual repository. Native PR metadata/head, diff-file and check-run API reads establish access only; no review decision or passing check outcome is inferred. A contents-only token can pass content/Git but cannot qualify PR access. BUG-200 and construction rounds4–5 document the real limited-token failure, native API correction and typed exact object-ID guards.

## Native boundaries and decisions

Homebrew/vendor installers own tool distribution. Git/GitHub own source/authentication/permissions, SQLcl PROJECT owns all native project operations, and existing E.31 commands own database stack lifecycle/capacity. No second package manager, pipeline or lab control plane is introduced. Existing E.31 code/semantics and historical sprint artifacts are unchanged.

Implementation decisions: retain configured versions by default and require explicit selection to change them; resolve the Homebrew cask to the real vendor sql executable rather than introduce a shim; normalize only Temurin’s `-LTS` build label while preserving the full observed value in reports. Multiple versions can coexist and actual native checks, rather than a cached success, decide readiness.

## Validation and remaining work

Nineteen focused unit methods pass formal A2; their doubles establish contracts only. Native latest/default setup, qualified E.29 selection and selected target checks pass separately. The complete native harness and delivery selector are implemented for the formal A2/A3 sequence. [Test record](sprint_E.32_tests.md) owns formal results, source freshness and limits. [Capture history](screenshots/capture-gap.md) records dated failures and verified recovery. Every rendered deck slide has been inspected offline, including changed commands, screenshots and ending; package/font/bullet/import checks pass. Actual native-browser/report/print and Code terminal acceptance now passes. No native PowerPoint playback, PBI completion or sprint closure is claimed at this prepublication checkpoint. Token accounting is not exposed and is not invented.

The sixth continuation also fixes [BUG-201](sprint_E.32_bugs.md#bug-201-per-string-chat-redaction-can-leave-sibling-browser-metadata) in the sprint's required archival tooling. A shared whole-result privacy boundary and reviewed result identities replace per-string trust for unverified CUA responses; isolated privacy tests and independent documentary recheck qualify the correction. Core Foundation source/native qualification is unchanged, and actual UI acceptance subsequently passed.
