# E.26 native verification results

## Scope and actual outcome

PBI-104 remains unmet. [Design](sprint_E.26_design.md) owns the P15 selection and [checklist](requirements-evidence.md) owns requirement coverage. These are fresh native feasibility executions on the frozen synthetic E.25 branch inputs in the new E.26 checkout, not a new successful combined release. SQLcl release 26.3.2.0/build 26.3.2.330.1443 matched project metadata before every lifecycle command through the existing guarded invocation helper. Private saved profile e25-target remains outside checkout. No deployment, import, schema mutation or data changes were performed.

## Executed checks

Classic branch b714a54 and APEXlang branch cb2575f each pass native verification with zero errors: [Classic](tests/classic-verify-corrected.log), [APEXlang](tests/apexlang-verify.log). This proves independently valid stages only. First Classic verification failed because bundle cloning created only remote main, and native PROJECT required local refs/heads/main. Creating local main at the frozen baseline fixes that reproducibly. [Initial diagnostic](tests/classic-verify-verbose.log) is retained, not counted as a product defect or final outcome.

Combined pre-overlap revision 7e2c40a fails in [APEXlang mode](tests/combined-apexlang-verify.log): `ApexChangelogFilesValid`, missing `f812103/`. [Classic mode](tests/combined-classic-verify.log) fails the same check, missing `e24-qualify.sql`. Each run reports exactly one error. Source/stage matching and SQLcl version checks otherwise pass. These failures directly prevent R2 successful verification, and leave R1/R3/R4/R5 unverified.

Native [Classic restage](tests/restage-classic.log) completes but verify still fails. Native [APEXlang restage](tests/restage-apexlang.log) warns to remove the legacy source/stage directories and still fails verify. Removing that independent stage would violate R1/R6. No fake file, generated-controller edit or check suppression was attempted.

[Built-in help](tests/native-inspect.log) exposes native options. Configuration display fails in scripted sessions with a native `String.repeat` negative-count exception, retained in [debug output](tests/config-mode-help.log). Specific-property, full, verbose, nonverbose, wider-lines and connected retries do not repair its renderer. Metadata remains readable directly and native config set/verification work. This convenience display defect does not establish a delivery blocker.

## Mandatory gates and remaining work

A3 success branch cannot pass because combined native verification fails. IT-1 deployment/repeat/preservation and IT-2 corrected mixed revalidation have no qualified upstream composition. IT-3 cannot pass without the explicit applicable documentation passage. Dependent B1/B2/B3 qualification has not run, preserving mandatory order. No passing historical gate is reused to attest this candidate. Independent document/gallery/archive/package checks are recorded separately and do not replace functional gates.

See the [remaining-requirement audit](remaining-requirements.md), [Oracle source review](oracle-sources.md), [walkthrough](sprint_E.26_increment_demo.md) and [gallery](screenshots/index.html). No sprint closure or successful handover acceptance is recorded.

## Fresh overlap diagnostic on continuation

The preserved overlap branch f790630 passes native APEXlang compilation, but [native verification](tests/overlap-diagnostic.log) reports two errors: the existing mixed-format missing-path error and an APEXlang source/staged payload-hash mismatch. Returning through Git to the pre-overlap combined source removes the stale edit. [Reverification](tests/overlap-return-to-combined.log) retains the mixed native boundary. This diagnostic establishes same-format source/stage hash checking only. It does not prove semantic conflict detection across formats, successful corrected mixed revalidation, deployment or data preservation.

[Direct current source inspection](tests/source-intentions.json) hashes each inspected source/staged file and records the two intentions separately. The Classic SQL carries the Hello edit without the World rename. APX carries the World rename without the Hello edit. No target overwrite was performed or inferred. The [manual](user_manual.md) and [walkthrough](sprint_E.26_increment_demo.md) remain the operating entry points.

The [native diagnostic index](tests/native-diagnostics-index.json) checks exact hashes and counts for all eleven qualification/rehearsal/overlap observations. Four independent-format runs report zero errors, six mixed runs report one, and the overlap run reports two. These counts describe the experiment and do not make a failed combined acceptance test pass.
