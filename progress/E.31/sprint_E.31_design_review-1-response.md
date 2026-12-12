# E.31 design review response

Round: E.31 Phase 2, 1, engineering response. Revision: ec5356ae909bbbd2c6c95e6c6856e53ab4a4fe4b plus revised working design. Reviewer: manager. Scope: all four findings. Inputs: [review](sprint_E.31_design_review-1.md).

R1-H1 agreed. Design now routes selected connection/container/version/port into every helper and check, preserves workspace provisioning for wrapper callers, and tests routing before live execution plus retained-target fingerprint preservation.

R1-H2 agreed. Shared prerequisites revision and live publication are mandatory affected documentation work. Default deletion, preservation/retry options and cache retrieval must be explicit; no blind destructive retry instructions.

R1-H3 agreed. Names alone are insufficient. Added complete legacy image/mount/network/secret recognition, zero-mutation refusal on partial/foreign sets and preflight checks of untargeted resource consumers. New stack labels must agree with canonical names. Required fast cases are explicit.

R1-M1 agreed. Verification SQL now explicitly planned to consume expected release and discover actual registered schema; shell checks also use expected release. Both positive releases and negative expected-release mismatch require evidence.

Checks performed: source inspection of wrapper, provisioning helper and SQL verifier. No code implemented or live installation yet. Independent recheck pending.
