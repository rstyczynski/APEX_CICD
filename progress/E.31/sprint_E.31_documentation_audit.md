# E.31 documentation and pre-commit audit

## Current audit

PBI-136 is implemented/tested on exact immutable source 039605493c3614f089c338c2602a81589952825f. A2 3/3 and complete A3 2/2 pass; all 16 source/test hashes match. Construction round 7 and quality round 2 verify corrections. Independent Phase 5 review, live publication and final lifecycle recording remain the exit gates. [Summary](sprint_E.31_documentation.md), [checklist](sprint_E.31_requirements_evidence.md).

Reconciled the PBI Test paragraph, PLAN focused unit/integration and Regression:none, accepted design, FR-26 and local method. No stricter fixed-version/fresh-desktop or new production SLA is invented. Native Podman owns resources, Oracle/APEX owns installation, ORDS owns its install/wallet/runtime. Scripts support selection, input/privacy and ownership; no native Git/GitHub Actions/SQLcl PROJECT control plane is replaced. No PROJECT operation or toolchain upgrade is in scope.

Private settings/credentials are outside checkout scratch, with only narrow disposable test diagnostics/downloads in scratch. The protected historical e1-secrets.json is untouched. All seven original native container identities and recorded workspace fingerprint survived qualification; the latter does not prove every database row. Post-gate alpha/beta targets are newly prepared handover data, intentionally retained, loopback-only.

Manual SQL/source matching, Bash parsing and local references are checked; actual generic default Foundation commands were not pasted against protected existing stacks. Real e31lab equivalents provide functional evidence. Both browser ADMIN logins passed, direct viewport images are inspected at intended gallery size, actual navigation was clicked, and the deck uses the beta outcome rather than a mock. Earlier missing captures and automation errors remain in their exact scope. Native archive access retains coverage limits and explicit redactions.

## Git and publication scope

Primary historical HEAD ec5356ae has extensive unrelated dirty work; isolated sprint-e31-delivery worktree preserves it. Origin de8d7614 was integrated with concurrent E.30 origin 0fddbbfb by native merge e4037de7. Only installer dependencies, scoped tests/E.31 artifacts and E.31 sections of shared files/managed artifacts are copied. Existing origin FR-25 is preserved; installer is FR-26. Submodule is unchanged. Backlog traceability links are included. Before push, inspect native diff/stat/check and fetch origin again; never force remote history. Shared prerequisite release must agree with the new destructive default and must be live-verified.

Historical checkpoint audits and intermediate statements remain in native commit history and original review/attempt evidence. This current audit supersedes their current-state descriptions without claiming they were complete at the time.
