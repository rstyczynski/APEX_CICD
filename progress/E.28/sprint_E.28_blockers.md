# E.28 remaining-requirement audit

## Current disposition

The account restriction is resolved. Both receiving PRs merged with strict native checks, including administrator enforcement. Same-PR refused merge/recovery, refreshed review, ordered reverse selection and independent merged-revision Oracle qualification all passed. A2/A3/B2/B3 pass. The following restriction and per-requirement analysis are historical records of the earlier interruption, not current blockers. Final publication, archive and lifecycle receipts are tracked in the [requirements checklist](sprint_E.28_requirements_evidence.md) and [documentation audit](sprint_E.28_documentation_audit.md). No external blocker remains.

## Resolved account capability restriction — continuation at 22:14 UTC

Fresh [capability probes](tests/resume-capability-20261207T221441Z.log) changed from HTTP 403 to HTTP 404 “Branch not protected.” Both lab repository metadata now reports public; Codex did not change visibility. Native strict required-check protection with administrator enforcement was then successfully configured on [1.x](tests/APEX_CICD_E.28-protection-enabled.json) and [2.x](tests/APEX_CICD_E.28_Foundation_2x-protection-enabled.json). The earlier visibility question is superseded by observed external state. Execution resumes on the existing forward PR. The historical audit below explains the prior interruption and is not a current blocker.

## Historical native required-check enforcement restriction

**Authority:** the [E.28 plan](../../PLAN.md#sprint-e28---review-partner-sql-transfers-through-receiving-pull-requests) says “GitHub requires passing checks for the current merge candidate” and requires one blocked merge and recovery on the same PR. [PBI-131](../../BACKLOG.md#pbi-131-validate-partner-sql-transfers-through-receiving-pull-requests) requires traceable receiving merges. This is mandatory acceptance, not a preference for a particular API.

**Attempt and exact failure:** both sprint labs were created private. The native `gh api --method PUT repos/rstyczynski/APEX_CICD_E.28/branches/main/protection --input -` request and its 2.x counterpart specified strict required status check `receiving-fixture`, administrator enforcement, no required independent-person approval, and null actor restrictions. Both returned HTTP 403: “Upgrade to GitHub Pro or make this repository public to enable this feature.” The alternative native `gh api --method POST repos/rstyczynski/APEX_CICD_E.28/rulesets --input -` used branch target main, active enforcement, strict required check `receiving-fixture` and returned the same 403. The browser's native protection-creation page independently warns the rule will not be enforced on this private repository. [Capture 04](screenshots/04-private-protection-unenforced.png) preserves that exact visible state.

**Supported alternatives assessed:** classic protection API, active ruleset API and native UI have been checked. Current [GitHub feature documentation](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) confirms public Free or an eligible paid plan supports protected branches. Public visibility changes the audience of existing private history and requires a specific Product Owner decision. Enabling a paid plan requires account-owner action. The pending question offers these two alternatives. No public visibility is inferred from silence, and no purchase is attempted. A different organization/repository would still need verified entitlement and would change the named lab context; no such entitled destination has been supplied. A local script, voluntary green-check policy or administrator bypass cannot satisfy native GitHub enforcement and would violate the native-technology policy.

**Required external change:** explicitly authorize public visibility for only the two audited synthetic E.28 repositories, or enable the necessary private-repository capability on the current account and tell Codex to retry. The native gate must then be configured and verified before demonstrating refusal/recovery and merging. The current [forward PR](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/1) remains open, with actual passing local and hosted evidence.

## Historical remaining-requirement audit before capability recovery

**R1:** actual forward selection, PR diff, ancestry and receiving tests exist. The final receiving merge/main revision remains pending native enforcement. Merging now would bypass the accepted loop. Keep the existing PR and candidate.

**R2:** original sources and exclusion are verified. The accepted sequence develops the reverse source from the forward receiving result. A provisional reverse branch could support local investigation, but cannot supply the actual completed source-main/receiving-main handoff required by the plan. There is no reason to invent an alternate baseline while the accepted one awaits the external decision. Once the forward merge exists, replay the selected sources, perform the reverse receiving PR and record actual identities.

**R3:** initial developer scenarios, environments, source/candidate identities, passing native PR check and documented receiving review exist. The same-PR enforced refusal/recovery, refreshed review on changed candidate and both resulting merges remain open for the account capability above.

**R4:** a switchable offline draft manual exists with shared checkpoints and exact available evidence. It explicitly labels incomplete paths. Both modes can be inspected independently. Final executable reverse instructions, receiving merge handoff and demonstrated recovery require actual execution. A speculative completed manual cannot satisfy this criterion.

**R5:** the existing Pages site and gh-pages source are discovered. A clearly labeled checkpoint edition has been published and both mode URLs verified; see [publication](sprint_E.28_publication.md). The final sprint walkthrough and illustrated steps must be republished/verified after the actual receiving results exist; publishing a draft cannot be claimed as the completed lesson.

**R6:** A2 and independent regression feedback can run. A3's accepted specification requires actual merged PR records and fresh Oracle checks on their exact merged revisions, so it cannot pass beforehand. Formal B2/B3 follow A3. Independent regression runs are retained with their actual scope and do not replace the required gate order. Missing transfers.json is deliberately not fabricated.

**R7:** real application-only browser/editor captures exist and the offline gallery has been rendered and its navigation and local links verified. Required blocked/recovery/reverse/merged outcome captures can only be taken when those actions occur. Mock UI, an API error presented as a failed merge, or baseline push failure presented as same-PR recovery are invalid substitutes.

**R8:** the observed forward PR, Oracle result and limitation can be demonstrated live, and the checkpoint deck has been rendered, inspected and validated. Full end-to-end handover acceptance requires both actual paths and recovery. No Product Owner reaction or acceptance is invented.

**R9:** supported native session read succeeds with a permitted outside-sandbox retry, augmented by accessible persisted exact tool records. Paired readable views and structured sources preserve accessible coverage with explicit limits. Independent archive updates, redaction and navigation checks continue before final response.

**R10:** scoped local checkpoint commits and push to origin APEX_CICD remain authorized. Sprint closure is prohibited until all required outcomes and audits pass. PLAN stays Progress, and the board records actual construction state. No failed lifecycle state is assigned to an external account restriction.
