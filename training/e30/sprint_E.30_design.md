# E.30 design

Status: Accepted under the Product Owner YOLO authorization.

## PBI-130

[Setup](sprint_E.30_setup.md) and [checklist](sprint_E.30_requirements_evidence.md) own analysis and mandatory acceptance. Use two version repositories with explicit baseline provenance, native feature/develop/release/main histories and merge commits. GitHub required checks enforce failed-candidate refusal and passing revalidation on the same PR. Preserve source/receiving PR links and cherry-pick attribution. Never manufacture an independent review identity. Promotion PRs validate their exact integration candidates. Tag only resulting main revisions after tests. Merge released history back to develop and assert ancestry before the next feature.

Reuse approved E.29 native SQLcl source and E.28 SQL selections after inspecting revision identity. E.30 release labels are training repository versions, distinct from component/API and SQLcl PROJECT package versions. Do not silently downgrade project metadata or claim tag identity from filenames. GitHub Actions exposes job sequencing; SQLcl PROJECT owns verify/release/package/deploy. Mismatch in actual SQLcl release/build stops before native processing. No custom release substitute is authorized.

### Testing Strategy

Retain PLAN Test: none and Regression: none for stock generated shell suites because this is an operational guide/experiment iteration. No new shell skeletons are required. Explicit plan experiments remain mandatory. Early checks inspect source/toolchain identity and trust before target changes. Real hosted PR checks and native receiving fixture tests qualify each changed candidate; passing source checks cannot substitute receiving checks. Fresh E.28/E.29 paths qualify regression. Reuse unchanged historical results only as historical context. Source, workflow, SQLcl, target or trust changes invalidate affected evidence. No runtime savings are claimed.

## Test Specification

R1–R7 require exact source SHAs, ordered selected commits, PR URLs, blocked merge refusal, same-PR correction, checks/candidate identity, native package checksum, deployed target readback/preservation and released ancestry. R8–R10 require actual isolated UI operations captured as they occur, local/published modes and gallery navigation/link inspection. R11 requires supported native history snapshots with limitations. R12 requires walkthrough/deck rehearsal, documentation reconciliation, commit and truthful lifecycle closure. Each result links into the checklist. Pending checks are not passing checks.

## Decisions and limits

Perform roles serially. Preserve the existing checkout changes and prior sprint artifacts. Use scratch checkouts for disposable repositories only; credentials/configuration remain under existing compliant authorities. Required access and baseline fidelity are still being verified; design acceptance does not assert their availability.

## FR-18 handover refinement

During final reconciliation the shared SRS gained [FR-18](../../docs/srs.md#fr-18--copy-a-chapter-link-in-the-current-manual-mode), explicitly applying chapter Copy link buttons to the completed E.30 walkthrough at handover. Adopt the same small native browser Clipboard API/fallback implementation already published for the previous manuals. Each h2 chapter uses its existing published anchor and current CLI/VS Code mode, confirms Copied or exposes a manual-copy prompt. This is a YOLO documentation refinement within E.30; earlier sprint artifacts remain unchanged. Verify every E.30 chapter button on Pages in both modes and open copied chapter URLs in fresh tabs after mode changes. Preserve exact tested URL/anchor/mode results.
