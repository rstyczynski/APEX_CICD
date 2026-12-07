# E.27: move a change between two version repositories

## The problem you will solve

A greeting name contains unwanted spaces. The 1.x team has already fixed its SQL. You want that one fix in 2.x without taking every other change. Then you will bring three related SQL changes from 2.x back to 1.x while leaving a separate diagnostic change behind.

The sender owns the original change. The receiver is the local copy you update. In the first exercise 1.x sends and 2.x receives; in the second those roles reverse. A commit is one recorded change. A diff shows changed lines. Fetch reads another repository's history without applying it. Cherry-pick applies only the commit IDs you select. Its -x option records where each came from. Main is the line of work used throughout E.27.

## Begin from an ordinary terminal

Have Git, authenticated GitHub CLI and access to both private repositories. The [training-area step](../../docs/foundation-partner-transfer-guide.md#1-prepare-a-training-area-from-an-ordinary-terminal) works from any terminal directory and creates a fresh temporary folder. Keep the same terminal open for both lessons. No APEX_CICD checkout or Oracle service is needed to practice the Git selections. No lesson command pushes to GitHub.

## Exercise 1: receive one fix in 2.x

Follow [the single-fix exercise](../../docs/foundation-partner-transfer-guide.md#2-receive-the-single-fix-in-2x). Each command group names its receiver and says whether it reads GitHub or changes local files. Start with a clean local 2.x main, fetch 1.x as partner, inspect the trim-name diff, then apply its one selected commit. Stop at each checkpoint. Success is a count of **1**, the intended SQL expression, and a source ID in the receiving commit message. The recorded Oracle assertion fails before the fix and passes afterward.

## Exercise 2: receive related changes in 1.x

Follow [the dependent-change exercise](../../docs/foundation-partner-transfer-guide.md#3-receive-the-related-changes-in-1x). Start from 1.x with its own whitespace fix already present. The selected sequence defines a length limit, uses it in the formatter, and installs those pieces in the right order. The diagnostics commit is deliberately omitted. Success is a count of **3**, only the three intended SQL files in the diff, source attribution on every receiving commit, and **PASS: diagnostics.sql was left behind**.

## Check the SQL with the prepared lab operator

The local Git lesson proves which changes you selected. [The complete SQL and validation section](../../docs/foundation-partner-transfer-guide.md#reference-receiving-sql-and-real-validation) explains the separate Oracle qualification and shows the full SQL before its test invocation. This stage requires the existing APEX_CICD project terminal and prepared lab service. Its file checks catch the wrong starting directory. Expect COMMON_PASS, the appropriate line marker, E27_COMPLETE and a final zero-failure summary. It checks four source-bound releases and preserves the original greeting/settings.

## If something differs

Stop when a checkpoint is missing. Do not publish a guessed resolution. A conflicted cherry-pick can be aborted back to its starting state; ask the maintainer to review any deliberate resolution and rerun receiving checks. The historical training copies stay local. For a future transfer, start from the current receiver and recheck an advancing main before a normal push.

E.27 uses direct SQL transfers on main. E.28 adds receiving pull requests. E.29 adds the running APEX page and migration. E.30 adds feature, develop and release branches. The [walkthrough](sprint_E.27_increment_demo.md) supports the managed handover. The Product Owner accepted this manual and the handover on 2026-12-07. No first-time teammate usability study is claimed. See the [closure record](sprint_E.27_closure.md).
