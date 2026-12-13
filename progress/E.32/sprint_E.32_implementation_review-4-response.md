# E.32 construction round4 engineering response

**Round:** E.32 construction4 response.
**Revision:** 7140ac0e318b1a2139c5bc0a0d4223146e102c7c plus current working correction.
**Reviewer:** Manager response to independent gpt-6.2-astra high.
**Scope:** selected PR access and malformed-reference correction; no lifecycle mutation.
**Inputs:** [original](sprint_E.32_implementation_review-4.md), [next prompt](sprint_E.32_implementation_review-5-prompt.md).

| Finding | Status |
|---|---|
| R4-H1 | agreed; correction awaiting independent recheck |
| R4-M1 | agreed; correction awaiting independent recheck |

R4-H1: Review now requires an explicit actual PR number with one selected repository. Native API independently reads PR metadata/head, diff-file visibility and check-run visibility; this qualifies access, not a substantive diff review or passing checks. Native Git content/transport and publish authority remain independent. Companion PR1 is a harmless unmerged acceptance fixture. Hosted jobs use a contents-only token for the expected PR-access refusal, and one token with contents/pull-requests/checks read scopes for successful review then denied publication. No write permission is granted and no push occurs during readiness.

R4-M1: Response/field types and exact40/64-hex object IDs are validated before use. Wrong type/list/null/non-string/41-character cases preserve an independent Git result. Git HEAD parsing also accepts only exact supported lengths. Malformed results remain failure/unconfirmed, not permission-denial proof.

Checks performed: development unit selectors pass nineteen methods; formal A2/A3 and final source-bound hosted run will repeat after this construction recheck. UI access remains unavailable, so no quality exit is claimed.
