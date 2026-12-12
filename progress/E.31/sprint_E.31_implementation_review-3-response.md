# E.31 construction round 3 response

Round: E.31 Phase 3, 3, engineering response. Revision: ec5356ae909bbbd2c6c95e6c6856e53ab4a4fe4b plus working corrections. Reviewer: manager. Scope: R3-H1, R1-M2 and R3-M1. Inputs: [review](sprint_E.31_implementation_review-3.md), current adapter/tests/implementation.

R3-H1 agreed. stack_env now explicitly supplies both selected DB_IMAGE and ORDS_IMAGE, overriding inherited environment values before the shell sources its defaults. The boundary test launches Bash with conflicting synthetic inherited values and the actual image defaults file, then asserts both selected digests survive. No arbitrary caller image crosses into the native installation.

R1-M2 agreed. Before any deletion planner discovery or mutation, retry directly inspects every original receipt name and accepts only confirmed absence or the original native identity. Identity includes an ownership-label digest. Changed labels cannot hide a replacement from the original-name check. The new non-Foundation fixture removes one object, replaces the database volume with a different native creation identity and foreign label, and requires zero further mutations with the same receipt and resource set.

R3-M1 agreed. The actual wrapper now runs its tools test in an initially empty synthetic checkout selected through intercepted Git discovery. Synthetic curl/tar/unzip produce the expected archive/client fixture files; Podman remains a failing sentinel, and no real checkout tool cache is read as a prerequisite. The test asserts the generated fixture and no Python/lifecycle delegation. This is a unit dispatch test, not a claim that real tools were installed on a new desktop.

Marked the earlier 24.1 implementation paragraph as superseded and explicitly unqualified. APEX 26.1 installation is still in progress; the final real acceptance sequence remains mandatory.

Checks performed: Python compilation and all three focused unit groups pass. No formal phase-4 acceptance claim. Independent recheck pending.
