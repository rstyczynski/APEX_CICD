# E.29 implementation record

[Design](sprint_E.29_design.md) owns choices; [checklist](sprint_E.29_requirements_evidence.md) owns acceptance. Work remains in progress.

## Isolated actual application and compatible bridge

Created task-owned E29_AUTHOR/E29_TARGET with transient generated credentials held outside the checkout. Bound schemas to existing E1_DEV_C solely for APEX hosting/authentication. Imported the actual root apex/f810001 application as 829001 and exported with pinned SQLcl 25.4.1.0 / 25.4.1.022.0618. Original source/isolation changes are recorded in tests/app-source-provenance.json. The application remains the root Hello/World UI and actual greeting_history/configuration schema. Added the domain bridge and independent Hello/World consumer procedures; their legacy/template API calls use the actual lab_runtime persisted greeting implementation. This is an Elaboration experiment, not production qualification.

## Observed failures and corrections

Native stage on protected main was refused; a slash-containing branch then produced native source/dist verification errors. Those logs remain failures even though native exit was zero. The narrow invocation helper now removes ANSI styling before rejecting ERROR/Errors summaries. Release verification passes with the native current release comparison, but does not erase the earlier comparison failure. Independent executable-body comparison excludes SQLcl snapshot metadata and checks the actual SQL bodies.

The first baseline deployment failed at seed with ORA-20302. Source review found that a text replacement intended to expand the original runtime's supported component versions did not match SQLcl-formatted spacing. The package therefore retained its 1.0.x-only version guard while fixture metadata said 1.1.0. No baseline UI, native deployment or consumer success is claimed for that candidate. Its native tag/history/logs are retained. Correct the actual author package explicitly, export again, regenerate from the pre-distribution source state on a slashless branch and qualify a fresh isolated target. This changes accepted domain behavior rather than bypassing SQLcl's client compatibility requirement. No earlier sprint schema or application is reset.

## UI and archive

The browser host is unavailable, Chrome/Safari native capture returns cgWindowNotFound and VS Code control timed out. There are no fabricated screenshots. Native history read succeeded outside the sandbox after the sandboxed attempt failed; exact coverage is in the chat index.
