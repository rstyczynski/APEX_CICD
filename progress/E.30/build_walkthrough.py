"""Keep the presentation walkthrough complete and synchronized with the operating manual."""
from pathlib import Path
r=Path(__file__).parent
intro="""# Sprint E.30 complete demonstration walkthrough

## Goal and real starting state

PBI-130 demonstrates a selected partner change moving through reviewed develop, release and tagged main to a real native deployment and running app. Both public sprint repositories began README-only, then received explicit native and fixture provenance, identical tagged baseline branches, attributed transfers and checked promotions. This entry point contains the full operating instructions and SQL source below; the reader need not assemble a procedure from raw logs or slide notes.

Open the paired [31-slide editable presentation](sprint_E.30_increment_demo.pptx). The [handover](sprint_E.30_handover.md) records the actual developer-led demonstration and YOLO decision. The [gallery](screenshots/index.html), [requirements](sprint_E.30_requirements_evidence.md) and [chat archive](chat/index.html) retain evidence and coverage limits. Safe read-only inspection uses the retained completed targets. Fresh deployment/recovery variations use separate owned targets and the exact one-time sequence in the full reference.

## Presenter stages and slide map

1. Slides1–4: explain the promised PBI-130 outcome, agenda, inputs/outputs and native technology responsibilities.
2. Slides5–7: acquire the actual repository, inspect v1.0.0 and the branch/return model.
3. Slides8–12: inspect the original red feature/refused merge and correction on the same PR, linked receiving PRs in both directions, prerequisite order and excluded diagnostic. The retained failure remains visible even though the live original PR is now green/merged.
4. Slides13–16: walk the pinned SQLcl native export/stage/verify/release/ZIP sequence, frozen-candidate/protected-branch failures and supported repairs, separate checked promotions, exact tag/tree/ZIP identity.
5. Slides17–20: explain the real original control/row, native update, single actual browser save and refreshed exact persisted result. On the completed app inspect the report without submitting again.
6. Slide21: inspect the next native feature, checked minor promotion, actual80/81 guard and preserved data after the released patch returned to development.
7. Slides22–27: follow the fresh migration baseline, Foundation expansion, sequential Hello/World interruption/recovery with unaffected traffic, visible components/configurations/original histories and zero-changeset native repeat. Each supported old/mixed/new/window/recovery path has its explicit source and expected result below.
8. Slides28–31: inspect the current manual, evidence, finite limits, PBI-130 outcome and closing questions. No new backlog item or unreceived Product Owner reaction is invented.

## Preflight, rehearsal and safe repeat

The prepared host supplies loopback Oracle/APEX, authenticated LAB_USER access, qualified SQLcl/Java and private role input outside the checkout. The source/tag/artifact and native boundary/preservation checks pass in the linked test record. Every below command marked one-time needs its fresh empty clone or owned target. The successful browser greeting and fixed request IDs already exist; do not replay them on the retained targets. Actual browser/VS Code observations, local mode switching and gallery navigation were exercised. All31 slides are rendered and individually inspected; the final package receipt and audit record any repaired titles/framing.

## Complete shared operating journey

"""
(r/'sprint_E.30_increment_demo.md').write_text(intro+(r/'sprint_E.30_user_manual.md').read_text())
