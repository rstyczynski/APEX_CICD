# E.27 handover review 1 — engineering response

**Round:** E.27, round 1, response to the novice-user handover review.

**Revision:** Reviewer did not supply a commit SHA. The findings concern the uncommitted E.27 handover against current project baseline ec020c36a65a0a882b61faf73d2ff8c1ef89706c, not content claimed committed at that SHA. [Pre-correction inputs](tests/review-1-inputs/source.json) preserve source hashes and original files.

**Reviewer:** Codex assistant in the linked review thread; model unknown. Coordinator/responder: this Codex session.

**Scope:** Guide, user manual, presenter walkthrough, deck and current sprint references. No SQL, Git transfer, release workflow, test implementation or acceptance criterion is changed. The linked user's request explicitly identifies readers without Git experience; that governs this teaching artifact while the technical SQL reference remains available.

**Inputs:** [Original review](sprint_E.27_handover_review-1.md), codex://threads/01a250d5-10e9-7bd0-9d0f-28c7f29b1c5d, [revised team guide](../../docs/foundation-partner-transfer-guide.md), [manual](user_manual.md), [current PLAN](../../PLAN.md#sprint-e27---produce-the-foundation-partner-transfer-guide).

| Finding | Engineering status | Current correction |
|---|---|---|
| R1-M1 (review item 1) | agreed | Beginner explanation before the first command, implemented in working tree |
| R1-M2 (review item 2) | agreed | Ordinary-terminal start and separate visible checkpoints, rehearsed |
| R1-M3 (review item 3) | agreed | Concrete fix first, complete SQL beside later execution, refreshed slides |
| R1-M4 (review item 4) | agreed | E.28 PR / E.29 APEX / E.30 branch references reconciled |

## R1-M1 — explain the job before the Git terms

Agreed. The earlier manual delegated too quickly to another document and assumed Git vocabulary. It now opens with the whitespace problem and explains sender/receiver, commit, main, fetch, diff and cherry-pick where the lesson needs them. The canonical guide uses the same explanation. No global user preference was rewritten: the linked user's explicit novice-audience request applies to this guide.

Acceptance evidence: the revised manual identifies both sending/receiving roles before sending the reader into either exercise. A developer walkthrough verifies the commands; this does not establish a first-time teammate usability pass.

## R1-M2 — dependable start and visible checkpoints

Agreed. The local Git lesson starts from an ordinary terminal using a newly created temporary training folder; it does not depend on git rev-parse discovering a project from elsewhere. Seven separately explained command groups label the receiver and read/local-write effects. The forward count is visibly 1, the reverse count is 3, and the exclusion check prints PASS: diagnostics.sql was left behind. The later Oracle section explicitly requires the prepared APEX_CICD terminal and checks two files before invoking tests.

Acceptance evidence: [ordinary-terminal rehearsal](tests/review-1-novice-rehearsal.log) starts in a non-repository directory and completes both transfers. [Prepared Oracle block](tests/review-1-oracle-rehearsal.log) passes separately. Local rehearsal commits use a documented fictitious training identity and are not pushed.

## R1-M3 — lead with the actual before-and-after

Agreed. Both the guide and the deck now start with the spaced name and the trim fix. The first exercise completes before the reverse exercise begins. The reverse sequence explains why defining the limit, using it and installing it in order belong together, and why diagnostics is excluded. More than 200 lines of complete SQL no longer stand before the first Git lesson. They remain in the SQL reference immediately before its explained verification command.

Acceptance evidence: the revised deck preserves existing editable layouts and fonts, has the same twelve-slide count, and passes package/layout/import validation. Every revised slide was rendered and individually inspected. Native PowerPoint execution was not performed. The source SQL and published simulation assets are unchanged.

## R1-M4 — current sprint sequence

Agreed. Current PLAN is authoritative: E.28 introduces receiving SQL transfer PRs, E.29 the APEX/page/migration demonstration, and E.30 the full branch workflow. Updated the guide, manual, walkthrough, opening/closing deck content and relevant maintained E.27/README references. PLAN, BACKLOG and board assignments were not changed during this response. The original reviewer text and pre-correction snapshot retain their original wording.

Acceptance evidence: current links/anchors and maintained prose align with PLAN. Earlier audit snapshots are historical and are not silently rewritten.

## Checks performed and remaining review

Executed the standalone Git lesson from outside any repository, including selected commit counts and the explicit exclusion message. Executed the prepared Oracle validation block against all four existing published releases. Rechecked relative links/anchors, source/SQL preservation, runtime source hashes, presentation hash/notes/layout/import and whitespace. The original ordered functional gates remain applicable to unchanged runtime source; this response does not claim a new full regression run.

All four corrections are implemented in the working tree. No fixed@ or verified@ commit status is invented. A first-time teammate has not independently attempted the lesson, and Product Owner handover acceptance is pending. No new expert round is forced: there is no factual dispute requiring clarification; the useful next review is whether the revised teaching steps meet the stated audience need. [Review disposition](sprint_E.27_handover_review-1-decisions.md) records ownership and remaining evidence.

## Continuation feedback — residual R1-M2

The [reviewer feedback](sprint_E.27_handover_review-1-feedback.md) reports all four earlier findings addressed and independently replays the two Git lessons from archived histories with counts 1 and 3 and the explicit exclusion message. That recheck excludes private GitHub authentication and Oracle execution. It does not establish a first-time teammate usability pass.

Agreed with the remaining R1-M2 starting-directory correction. The earlier rehearsal invoked Bash with -e, which concealed the difference from an ordinary interactive terminal. Two standalone test commands could fail silently and allow the next command to run. The guide now combines them with && inside an if guard. Only the successful branch runs Oracle verification; the failure branch prints Open a terminal in the APEX_CICD folder, returns a nonzero status and leaves the terminal open. An actual Oracle/test failure keeps its own status instead of being mislabeled as a directory error.

**Checks performed:** Ran the exact revised block under bash -c without errexit. An empty non-repository directory and a directory with only the first marker both print the directory message, return 1 and never call the runner. A synthetic runner failure after valid file checks returns its own status 9 and does not print the directory message. The prepared-project positive path separately passes the real integration entry against four published archives. [Guard checks](tests/review-1-feedback-guard-checks.json) and [actual Oracle output](tests/review-1-feedback-oracle.log) record the distinction between shell-guard isolation and real SQL verification. Runtime source and the slide deck are unchanged by this continuation. No full regression rerun or new expert verification of this final guard correction is claimed.

Current disposition remains agreed with the correction applied locally; no committed fixed@/verified@ status, handover acceptance or sprint closure is invented.
