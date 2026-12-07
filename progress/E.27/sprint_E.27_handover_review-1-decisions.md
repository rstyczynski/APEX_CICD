# E.27 handover review 1 — selected documentation corrections

**Round:** E.27, round 1, decisions/disposition.

**Revision:** Uncommitted E.27 handover; baseline ec020c36a65a0a882b61faf73d2ff8c1ef89706c. See [preserved inputs](tests/review-1-inputs/source.json). Reviewer supplied no SHA.

**Reviewer:** Codex assistant, model unknown. Engineering owner: this Codex session. Product Owner direction: use the linked review.

**Scope:** Novice-user documentation and current sprint references, with no change to functional scope or source.

**Inputs:** [Original review](sprint_E.27_handover_review-1.md), [engineering response](sprint_E.27_handover_review-1-response.md), [guide](../../docs/foundation-partner-transfer-guide.md), [handover](sprint_E.27_handover.md).

| Finding | Current status | Owner and closing evidence |
|---|---|---|
| R1-M1 | agreed | Codex: revised explanation; Product Owner reviews novice accessibility |
| R1-M2 | agreed | Codex: ordinary-terminal rehearsal and explicit checkpoints pass |
| R1-M3 | agreed | Codex: guide/deck revised and slide/package checks pass |
| R1-M4 | agreed | Codex: references match current E.28/E.29/E.30 plan |

The Product Owner's instruction to use the review authorizes these concrete documentation corrections. All are applied locally. They are not represented as committed or independently expert-verified changes. The proposed first-time teammate acceptance exercise remains unperformed: identify sender/receiver, replay both transfers, explain the one/three selection and show diagnostics stayed behind. Do not equate developer rehearsal with that human observation.

The round and managed handover remain pending acceptance/recheck. No later sprint, new requirement, source change or reviewer contact is authorized by the review text itself. A further feedback prompt is unnecessary unless the Product Owner wants another expert pass; the engineering response supplies the actual evidence and current limitations.

## Continuation — R1-M2 guard correction

[Feedback](sprint_E.27_handover_review-1-feedback.md) confirms the earlier revisions and reports an independent local-Git replay. The remaining directory-check defect retains R1-M2 rather than starting another round. Engineering owner: Codex. Status: agreed, correction applied in the working tree. Acceptance evidence is the no-errexit negative/missing-marker checks, preservation of a runner's real failure status and the separate passing prepared Oracle path in tests/review-1-feedback-guard-checks.json. The user instruction to use the continuation authorizes this documentation correction. The [response](sprint_E.27_handover_review-1-response.md) explains why a conditional guard avoids reporting SQL failures as directory errors. Human novice usability, final guard expert recheck and managed handover acceptance are not claimed.
