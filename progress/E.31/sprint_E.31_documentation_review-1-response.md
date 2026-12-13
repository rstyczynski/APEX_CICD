# E.31 documentation round 1 response

**Round:** E.31 Phase5 round1 response/decisions.
**Revision:** native039605493c3614f089c338c2602a81589952825f, working documentation-only corrections.
**Reviewer:** manager engineering validation; independent recheck requested next.
**Scope:** all five report findings, no native product source changes.
**Inputs:** [original report](sprint_E.31_documentation_review-1.md), manual, deck, handover, prerequisites, traceability and inspection receipts.

| Finding | Disposition | Check |
|---|---|---|
| R1-H1 | agreed, selected, corrected in working docs | Separate labelled manual blocks and visibly separated slide15 alternatives; exact e31lab/cache dry-run and removal in handover. Slide15 re-rendered and inspected1280×720. |
| R1-M1 | agreed, selected, corrected in working docs | Retired old custom-helper/config-in-checkout recipe. Official Podman repair, native machine inventory, conditional named start without changing default connection, then explicit foundation inspection; absent/running/stopped paths explained. |
| R1-M2 | agreed, selected, corrected | Current manual/walkthrough/prerequisite identify qualified26.1/26.1.1 and generated LAB_USER; actual catalog is scripts/apex-lab.py, low-level defaults separate. |
| R1-M3 | agreed, selected, corrected | Analysis-named symlink targets actual sprint_E.31_setup.md; all5 resolve in both checkouts. Scoped sync is idempotent and refuses non-symlink replacement. |
| R1-L1 | agreed, selected, corrected | Walkthrough says textual reference, receipt acknowledges actual screenshot and exact current deck/render hashes. |

Recovery correction deliberately avoids promoting a checkout-scratch configuration as authoritative, per PO environment policy. Native installed CLI help and official Podman machine-start documentation confirm named start, stopped-machine purpose and --update-connection=false. No retained VM was stopped/restarted to manufacture a recovery claim, and repair of a broken external Podman distribution is not claimed tested. The instructions now require native repair before proceeding rather than claiming helper version output establishes engine reachability. [Native CLI source](https://docs.podman.io/en/latest/markdown/podman-machine-start.1.html). This changes documentation, not the tested installer or PBI scope.

Await independent recheck before release/Phase5 exit.
