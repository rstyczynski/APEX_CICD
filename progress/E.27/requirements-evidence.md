# E.27 requirement-to-evidence checklist

## PBI-127

The [backlog criterion](../../BACKLOG.md#pbi-127-establish-separate-foundation-1x-and-2x-simulation-repositories) requires independent baselines/validation/releases. Separate private repositories publish 1.1.0 and 2.0.0 from their own recorded source, validated in real hosted Oracle services and independently replayed locally from downloaded archives. [Release inventory](tests/releases.json), [test report](sprint_E.27_tests.md), peer before/after snapshots and retained-baseline inspection support that bounded outcome. A peer can remain on its selected released/deployed baseline even when an unreleased main commit exists; the guide exposes that distinction. No partner submodule exists.

## PBI-128

[Acceptance](../../BACKLOG.md#pbi-128-exercise-selective-change-transfers-between-foundation-partners) requires exactly one forward SQL fix and at least two dependent reverse SQL commits with unrelated work excluded. [Transfer mapping](tests/transfer-map.json), native Git comparisons/diffs and real receiving Oracle assertions verify one forward and three reverse commits, named-remote fetches, -x source attribution and exclusion of diagnostics.sql. The prerequisite/formatter/installer chain is an implementation choice satisfying the accepted minimum, not a new backlog requirement. Unit checks also refuse the reversed Git dependency sequence. [Guide](../../docs/foundation-partner-transfer-guide.md) explains every selection and receiving release.

## Remaining managed decision

All selected technical gates pass, but guide/handover acceptance and sprint closure remain pending. The [handover](sprint_E.27_handover.md) records developer observations without inventing Product Owner reactions. E.28 owns receiving PRs; E.29 owns APEX page transfer and consumer migration; E.30 owns the full branch workflow. Neither is silently completed here. Plain SQL simulation assets are not native PROJECT release artifacts or production acceptance.

## Review 1 — teaching material correction

The [returned review](sprint_E.27_handover_review-1.md) is preserved. Its [engineering response](sprint_E.27_handover_review-1-response.md) and [disposition](sprint_E.27_handover_review-1-decisions.md) record four agreed corrections for the novice audience, standalone start, visible checkpoints and current E.28/E.29/E.30 sequence. [Review checks](tests/review-1-checks.json) distinguish developer rehearsal from unperformed first-time teammate usability. Runtime source and functional acceptance are unchanged. Managed handover acceptance remains pending.

## Accepted handover and manual — 2026-12-07

The Product Owner explicitly stated: “I accept the E.27 handover and user manual. Close E.27.” This records acceptance of the revised novice-user guide/manual and developer handover after review 1 and its guarded-Oracle continuation. The decision supersedes earlier pending-acceptance statements, which remain historical. PBI-127 and PBI-128 and E.27 are Done; later sprints remain Planned. A first-time teammate usability study was not performed and is not invented as part of this acceptance. [Closure](sprint_E.27_closure.md) owns the final disposition.
