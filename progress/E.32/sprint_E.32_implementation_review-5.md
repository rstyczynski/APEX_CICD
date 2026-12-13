**Construction recheck passed. R4-H1 and R4-M1 are closed in the reviewed source.** I found no remaining defect in the two corrections.

- **R4-H1.** E.28 review now requires an explicit repository and PR number. The CLI separately reads the selected PR metadata, changed-file data and check runs for its head commit. A failed metadata read leaves the independent file probe active and marks the dependent check-run probe blocked. The hosted workflow specifies a contents-only refusal and a second case where the same read-only token must pass review and refuse publication.
- **R4-M1.** The reference fallback validates the response and nested object types before reading the SHA. It accepts exactly 40 or 64 hexadecimal characters. The unit cases cover an array, a null object, a numeric SHA and a 41-character SHA. Each requires a failed API result alongside the independent successful Git result.

I inspected `7140ac0e` plus the scoped working changes without editing files, running tests or contacting external services. Fresh hosted artifacts and formal A2/A3 results remain necessary for runtime qualification. UI acceptance remains open.
