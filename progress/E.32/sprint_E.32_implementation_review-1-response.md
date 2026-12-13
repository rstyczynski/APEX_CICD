# Construction review response

Round:E.32 construction1 response. Revision:e8d5f96f933bb6c8e84c94dd22e2125246d2302d plus current working corrections. Reviewer:manager. Scope:[original review](sprint_E.32_implementation_review-1.md), source, focused contracts/native selectors and maintained prerequisites. No finding is attributed to the UI outage.

| Finding | Status |
|---|---|
| R1-H1 | agreed; corrected working candidate; independent recheck pending |
| R1-H2 | agreed; corrected working candidate; independent recheck pending |
| R1-M1 | agreed; corrected working candidate; independent recheck pending |
| R1-M2 | agreed; corrected working candidate; independent recheck pending |
| R1-M3 | agreed; corrected working candidate; independent recheck pending |
| R1-M4 | agreed; corrected working candidate; independent recheck pending |

R1-H1: `validate_handoff` checks every selected native command’s executable identity and JAVA_HOME before environment output; setup/check also expose handoff conflict. Stale and shadowed selections refuse. Unit cases cover both and a valid handoff; native selector applies exports in fresh Bash and compares every command with its selected executable. No shims or package-management layer added.

R1-H2: explicit database/project/target options with E.27/E.28 now produce an actionable route failure instead of silently checking Git only. The optional local Oracle route is not implemented here; supported Git-only operation remains target-free. Unit/native scenarios cover supported E.27 transfer and explicit database refusal. This is a declared implementation boundary, not a passed database claim.

R1-M1: both maintained prerequisites exports now apply the private selected environment, version2.1.0 source draft documents the change and explicitly instructs learners to retain it through the next check instead of the older prepared-cache blocks. `FOUNDATION_SQLCL_BIN` carries the selected native client into the existing shared target helper without changing its fallback/pin when no explicit selection is supplied. Existing sprint manuals remain historical. Live publication/visual checks remain phase4/handover gates and are not claimed passed.

R1-M2: target fields are type/identity validated before report serialization. Credential-file and native VM/stack checks are separate from an independently valid ORDS HTTP URL, so missing credentials and unreachable HTTP are both reported, with SQL blocked. Null/list/numeric fields cannot trigger uncaught regular-expression errors. Unit cases check each and escaped HTML rendering; actual CLI/native cases remain formal qualification.

R1-M3: successful repository API observations record intended repository, permission and boolean grant separately from an unavailable response. One shared test assertion requires specifically false write authority after API success plus a passing exact Git HTTPS observation; generic network/authentication uncertainty cannot satisfy it. Workflow/native selector use that assertion; a unit outage case fails it. Native harness adds E.27, wrong PDB in addition to wrong database, and actual existing next-check refusal under wrong Java. Current-source hosted rerun is required, not the earlier development receipt.

R1-M4: link checking now resolves same-page and cross-page fragments, Markdown heading anchors, all generated archive HTML navigation/assets and archive indexes. Only verbatim historical Markdown chat/tool content is excluded. Unit mutations removing a same-page anchor or archive destination fail. Actual browser/print/navigation observations remain separate mandatory evidence.

## Checks performed

`python3 -m py_compile` passes for changed Python. The two focused development unit selectors pass17 methods. No formal native/visual gate or independent verification is inferred from those contracts. Formal A2/A3 are next after construction exit.
