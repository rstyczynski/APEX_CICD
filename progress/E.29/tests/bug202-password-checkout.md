# E.29 3.3.1 password checkout correction

BUG-202 / PBI-129. The Product Owner's 3.3.0 execution failed before opening apex-lab.py because the password example assumed a separate, absent setup checkout. E.32's actual foundation-setup checkout exists and supplies that exact helper. Both sign-in points now reuse FOUNDATION_CHECKOUT and preserve a custom selection; a fresh terminal defaults to the E.32 acquisition path.

Applicable requirements: SRS FR-11 (runnable developer journey), FR-14 (both modes), FR-15 (versioned live correction), NFR-1 (private credentials) and NFR-4 (explicit configuration authority). [Tutorial checklist](../../../docs/tutorial-quality-guide.md#release-checklist) · [Changelog](../sprint_E.29_lesson.md#version-history).

The native helper's password --help command succeeded at the corrected existing path. Verification intentionally does not retrieve or record a password. No SQL, application, package, target mapping, setup implementation or cleanup behavior changes; 3.3.0's native and browser qualification remains applicable to those unchanged operations. Source/static checks, both rendered copy blocks and live deployment receipts are recorded below after execution. No new database provisioning or teardown is required for this path-only correction.

## Local qualification

Markdown expansion, self-contained HTML generation, shell syntax, links/anchors, displayed SQL and complete walkthrough synchronization passed. Isolated Chrome copied both sign-in blocks in each mode. Each copied block executed the real password subcommand with only its final secret-reading action replaced by --help. Default E.32 checkout and a different existing custom checkout both resolved and ran successfully. The custom FOUNDATION_CHECKOUT was preserved. Both viewports and the sole 3.3.1 footer passed. [Structured receipt](bug202/candidate-checks.json). No platform, database or credential state was changed.
