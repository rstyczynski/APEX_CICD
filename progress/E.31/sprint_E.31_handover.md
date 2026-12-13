# E.31 handover record

## State

Native acceptance and browser demonstration are verified. Independent documentation round3 confirms Phase5 exit with no new findings. Prerequisites1.3.0 is live-verified and sprint closure is recorded under the authorized YOLO procedure. No Product Owner reaction or satisfaction is inferred. The [requirement checklist](sprint_E.31_requirements_evidence.md) carries the current mandatory union.

## Navigation

Use the [operating manual](sprint_E.31_user_manual.md), [walkthrough](sprint_E.31_increment_demo.md), [editable 29-slide deck](sprint_E.31_increment_demo.pptx), [offline screenshot gallery](screenshots/index.html), [conversation archive index](chat/index.html), [test record](sprint_E.31_tests.md) and [publication record](sprint_E.31_publication.md).

## Verified demonstration

Final source 039605493c3614f089c338c2602a81589952825f passes A2 3/3 and complete A3 2/2 (1592.25 seconds): two usable independent stacks and retained SQL sentinels, selected removal, default all-stack replacement, standalone all removal, unrelated persistent data and seven pre-existing container identities retained, and all cached native accounts including independent ORDS runtime authentication. Actual SYSTEM/listener stale-password failures and cache recovery were tested. APEX 24.1's native validation failure is retained, and that unsupported combination is excluded. No undocumented grant or substitute native installer was introduced.

During native replay the developer explained destructive replacement, explicit preservation, consumer refusal and private verification. Contemporaneous alpha readback showed APEX 24.2.0 VALID and retained-alpha while beta installed: [live observation](tests/handover-live-preserved-readback.log). After the formal cleanup sequence, the same committed source prepared fresh alpha/beta targets for UI demonstration. Native Chrome in an isolated Incognito window accepted actual ADMIN sign-in on both: alpha APEX 24.2.0/port 38080 and beta APEX 26.1.0/port 38081. Starting forms and authenticated management pages are readable direct viewport captures in the gallery. Slide 13 uses beta's actual authenticated outcome with its evidence reference.

Gallery thumbnail, previous/next, full-resolution and evidence navigation were exercised. Chat index, readable conversation and separate tools opened in Chrome. The local prerequisites preview rendered with default deletion warning, preservation, private-cache instructions and history. [Browser observations](tests/browser-interactions.html). Slides are inspected at 1280×720 and independently package/layout/import checked; these checks remain distinct from native functional proof.

## Limits and retained state

Earlier missing UI captures remain documented in capture-gap.md; later repeats are not presented as those earlier events. Chat archive covers only accessible native history, retains exact coverage/truncation and explicit private-content redactions, and is not claimed complete. Prepared-host qualification does not establish a fresh operating-system/client-tool or independent-operator NFR-4 replay. Generic default Foundation examples were not run against protected existing stacks; exact disposable e31lab equivalents are recorded. No production service-level or SQLcl PROJECT compatibility claim is made. Regression:none is explicit in PLAN. PBI-137/138/139 remain out of scope.

Fresh e31lab alpha and beta are intentionally retained for handover at loopback-only ports 31521/38080 and 31522/38081. Their home private cache is mode 0600; no password is in the gallery or deck. They contain newly prepared handover data, not the pre-cleanup sentinels. To discard only this sprint's retained handover stacks and their data, use the exact qualification lab/cache, after inspecting its dry run:

```bash
bash scripts/apex-destroy.sh --lab e31lab --all --dry-run \
  --cache "$HOME/.config/apex-cicd-e31/passwords.json"
```

After reviewing that plan, this separate command removes them:

```bash
bash scripts/apex-destroy.sh --lab e31lab --all \
  --cache "$HOME/.config/apex-cicd-e31/passwords.json"
```

 Existing protected workloads and the temporary e1-secrets.json accommodation remain unchanged.

## Release and delivery verification

Main source/evidence commit e65986f06182644faaaa72c3910d3b385235c154 is published. Prerequisites1.3.0 uses Pages a5864de35fe7e178c375b228a092c617d06f3fba; build completed and actual served HTML exactly equals the reviewed source. Native browser clicks verified local chapter, version-only footer, matching rendered GitHub changelog and training index roundtrip. [Publication](sprint_E.31_publication.md). The dedicated [APEX_CICD_E.31 repository](https://github.com/rstyczynski/APEX_CICD_E.31) commit bfd567b retains the exact03960549 native source snapshot and its byte identities; APEX_CICD remains progress/product authority.

The developer-led native/UI journey was operated in this session with real outcomes visible in tool/browser observations. Under the authorized YOLO procedure, documentation approval is autonomous after independent review; this records no invented Product Owner feedback. The fresh browser targets remain available for inspection or a requested repeat.

## Handover decision

Documentation accepted autonomously under the explicit YOLO authorization after independent Phase5 exit review, all mandatory acceptance/native/UI/publication checks and audit. No human acceptance statement or satisfaction is invented. [Closure](sprint_E.31_closure.md) records the actual lifecycle decision and remaining scope limits.

## Post-closure operating update — 13 December 2026

The updated [manual](sprint_E.31_user_manual.md) and [29-slide deck](sprint_E.31_increment_demo.pptx) explain the apex-cicd VM, default versus selected overwrite, partial cleanup/force-removal recovery, Podman Desktop inspection, browser versus database ports, and each instance’s private password location/retrieval. The [gallery](screenshots/index.html) preserves three new user-provided captures and their [provenance and limits](tests/podman-desktop-user-observation.html). The PO reported success; no complete replay or authentication claim is inferred from those views. The new connection/password summary is source-inspected only. No installer or tests ran for this change by explicit instruction. Original closure and qualification remain revision-specific. The [chat index](chat/index.html) retains the refreshed accessible-history archive and coverage limitations.

## Current --replace contract

The Product Owner’s later 13 December 2026 request supersedes implicit all-stack initialization and --preserve-existing/--overwrite. Normal installation reports an existing/partial selected stack with native properties and cached connection/password hints, explains --replace and leaves stack resources unchanged. An absent selected stack is created; explicit --replace recreates only that stack, retaining others. Historical qualification and closure stay unchanged. Current source, unrun fixture definitions, manual1.0.0/deck and shared prerequisites2.0.0 follow the [recorded PO decision](replace-contract-20261213.md). The update is delivered complete; runtime checks remain explicitly unrun at the PO’s request, with each untested path enumerated in that decision. Document artifact checks are separate.

## HTML guide and deletion alias update

The [manual1.1.0](sprint_E.31_user_manual.md) now explains default printable local HTML instance pages, --no-html, offline summary regeneration, and --delete/--destroy aliases for selected guarded cleanup without reinstalling. Existing terminal output is retained. [Source scope, actual document-generation observation and explicitly untested runtime paths](html-delete-update-20261213.md). No installer or native deletion/tests ran; no qualification or lifecycle transition is inferred.
