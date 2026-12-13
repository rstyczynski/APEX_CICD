# E.31 operating manual version history

## 1.1.0

Updated 2026-12-13 11:54 UTC

1. Add default local printable HTML instance pages alongside the terminal summary, --no-html opt-out and offline summary regeneration.
2. Add --delete/--destroy aliases for guarded selected-stack cleanup through the setup wrapper, with optional --dry-run and no reinstall.
3. Record actual cached document generation and document-layout inspection separately from unrun installer, deletion and browser-control checks.

## 1.0.0

Updated 2026-12-13 10:45 UTC

1. Assign the first explicit version to this previously unversioned operating manual.
2. Replace implicit all-stack initialization and --preserve-existing/--overwrite with informative existing-stack reporting and explicit selected --replace.
3. Retain the VM/Desktop, connection/password, capacity and partial-cleanup guidance; identify cached hints and absent-cache behavior.
4. Runtime checks were not run at the Product Owner’s request; document artifact checks are separate. See [current decision](replace-contract-20261213.md).
