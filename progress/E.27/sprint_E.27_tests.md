# E.27 verification

## Final ordered gates

Executed after final implementation, in order A2, A3, B2, B3. All pass: new unit 1/1 and integration 1/1; existing regression unit 3/3 and integration 2/2. Counts are registered runner entries. A3 executes all four published archives on fresh Oracle schemas. No smoke gate was selected. No assertion failure or disabled case is waived.

[A2 unit: 1 passed](tests/test_run_A2_unit_20261207_144233.log).

[A3 integration: 1 passed](tests/test_run_A3_integration_20261207_144233.log).

[B2 unit: 3 passed](tests/test_run_B2_unit_20261207_144233.log).

[B3 integration: 2 passed](tests/test_run_B3_integration_20261207_144233.log).

## Proof boundaries

The new unit test uses actual temporary Git histories to test named remotes, same-file comparison, out-of-order refusal, selective attribution and exclusion. The new integration test downloads releases, verifies SHA-256 and tag/source identity, compares each archived file with Git source, and executes the actual SQLPlus installer/contracts against fresh Oracle. This is separate from hosted validation; neither a release record nor an earlier historical pass substitutes for execution. Existing bridge/window regression runs in an isolated source copy so original E.13/E.14 evidence is not overwritten. Its generated outputs are retained under tests/regression-generated.

[Release inventory](tests/releases.json) records 1.1.0, 1.1.1, 2.0.0 and 2.0.1. [Transfer map](tests/transfer-map.json) records exactly one forward receiving commit, three ordered reverse receiving commits and the excluded diagnostics commit. Both current partner main revisions and all four release workflows passed genuine hosted Oracle validation. [Peer snapshots](tests/peer-before-release-1.json) match their corresponding after snapshots; the original Oracle baseline schemas remain unchanged in [read-only inspection](tests/retained-baselines-readonly.log). The 1.x main had an unreleased maintenance commit when 2.0.0 published, while its selected release and deployed fixture stayed at 1.1.0. No claim is made that every main branch stayed forever at its initial SHA.

## Retained failures and corrections

The registered unit skeleton failed before implementation. The actual forward whitespace assertion fails on baseline 2.x and passes after its one-commit fix. A real missing-prerequisite run fails through SQLPlus WHENEVER OSERROR; the first result matcher was corrected to recognize its O/S Message. An initial isolated regression launcher path failed preflight and the absolute-path retry passed; both development logs remain. Earlier development runs are distinct from the final ordered gates above. These expected negatives and setup corrections are not mislabeled successful acceptance attempts.

Presentation finalization initially required explicit runtime module configuration, the project-approved Courier font exception and unique output/receipt paths. The final package/layout/import receipt passes after those tooling corrections. All twelve final slide images were inspected individually, including dedicated dividers, changed failure explanation and the closing Q&A. Native PowerPoint execution is not claimed.

## Live observations and review

[Actual query output](tests/live-review.log) shows original ID 0, accepted ID 1, language=en and normalized Hello World in both released receiving schemas. The developer also rehearsed both transfers in fresh clones using the recorded source SHAs. The [guide](../../docs/foundation-partner-transfer-guide.md) contains complete SQL and reproducible commands. Managed Product Owner handover acceptance remains pending; no browser, APEX migration or production-readiness proof is claimed.

## Review 1 documentation rehearsal

The revised Git lesson is executed in seven separate command groups from an ordinary non-repository directory, with a temporary training folder and explicit success messages. The eighth, prepared-project block separately passes the real Oracle integration check. [Rehearsal checks](tests/review-1-checks.json) record those outcomes and the refreshed twelve-slide validation. All qualified runtime source hashes are unchanged; the original ordered gates remain applicable. No full regression rerun, novice-human usability pass or independent expert recheck is claimed for a documentation-only correction.

## Commit identities for the tagged walkthrough

The tags below were checked against the public Foundation repositories. Retain the full commit IDs here for traceability. The walkthrough uses the tag names.

- Foundation 1.x `training/e27/trim`: `1c12d620f2263e3962493669cd31bd6c1ff5e966`.
- Foundation 2.x `v2.0.0`: `c590048f59519821a6e6a8ab02b3b39677b60840`.
- Foundation 2.x `training/e27/limit`, `training/e27/formatter`, and `training/e27/install`, in that order: `fee54cf54c91240186d4ca5923de02922ad5246c`, `83c6bfbaa1bebf6943be953df62397d5910aa17c`, and `a2df0c83fd6cee92fa245895c0a7aedb0d9175f6`.
- Foundation 2.x `training/e27/diagnostics`, excluded from the receiving sequence: `874ab1719dfc288a5440eedb8edf1b6d6786f972`.

The [transfer map](tests/transfer-map.json) records the source-to-receiver mapping. The [release receipts](tests/releases.json) record the exact revision and archive SHA-256 for each training release.
