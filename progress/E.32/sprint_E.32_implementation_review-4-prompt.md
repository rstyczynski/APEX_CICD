# E.32 construction correction — round4 prompt

**Round:** E.32 construction round4 prompt.
**Revision:** 7140ac0e318b1a2139c5bc0a0d4223146e102c7c plus working scripts/foundation.py nine-line limited-token content-read fallback and unit test. Product source changes since round3 are restricted to check_repositories read authority; no native lifecycle changes.
**Reviewer:** independent gpt-6.2-astra high; read only.
**Scope:** recheck changed implementation before repeated formal qualification. Inputs under /private/tmp/APEX_CICD_E32: scripts/foundation.py check_repositories; tests/foundation_readiness.py limited-token fallback and two-record crossing cases; sprint-work/E.32/readonly-token.yml same-token review/publish; tests/foundation_readiness_live.py current artifact assertions. No external actions or test mutation.
**Inputs:** current Git diff, implementation rounds1–3, quality round1 and documentation round1. Hosted run49122490375 at companion38fccdb reproduced a new defect: contents:read installation token returned repository permissions.pull=false while Git HTTPS succeeded, so the valid review refused. The correction calls native GET /repos/OWNER/REPO/git/ref/heads/DEFAULT_BRANCH on absent/false read-role flag and validates exact ref/SHA. GitHub documents this endpoint requires Contents:read: https://docs.github.com/en/rest/git/refs#get-a-reference . Failed/malformed native response remains failure/uncertain; selected Git HTTPS remains separate. No write operation or substituted authorization system added.
**Status table:** No new findings yet; prior six findings stay verified subject to changed-boundary review.

Return findings severity/location/observed impact and verification limits, or explicit no findings. A2 development18methods pass. Fresh hosted run49122699461 is in progress; native/artifact final freshness will be repeated. UI gates remain pending. This review is construction only, not sprint/quality exit.
