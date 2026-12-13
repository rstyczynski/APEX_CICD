# E.32 folded-in defects and operational failures

## BUG-199: SQLcl cask executable discovery assumes the command is sql

Item: PBI-137. Severity: high. Status: open pending final-candidate formal native gate.

Symptom: the initial native latest-stable setup completed Homebrew’s SQLcl cask but its final probe refused `/opt/homebrew/bin/sql` as unavailable. [Original run](tests/dev-latest.log) and [snapshot](tests/dev-latest.json) retain the refusal.

Root cause: the native cask exposes `sqlcl`, pointing at the vendor payload’s `sqlcl/bin/sql`; the initial adapter assumed a prefix/bin/sql link.

Fix: resolve the native cask’s actual `sqlcl` target to its vendor `bin/sql` executable. Environment export then adds that real native bin directory, making the lesson’s sql command available without a custom shim/package manager. [Source](../../scripts/foundation.py).

Verification: actual [native retry](tests/dev-latest-retry.log) reports SQLcl26.3.2.0 build26.3.2.330.1443 at the native cask payload path; [E.29 check](tests/dev-readiness.log) selects the separate qualified25.4.1.0/build25.4.1.022.0618. Formal current-candidate A2/A3 and independent construction review remain pending. No PBI completion is inferred from this development retry.

ID audit: highest previously issued ID198 was checked across root registers, sprint bug logs and their available Git history in both original and isolated repositories before allocating199.

## Native Homebrew dependency-link conflict

The original setup also reports `Could not symlink include/libkrun.h` because a native libkrun-efi installation owns that link. Homebrew installed the updated Podman client but returned nonzero for the dependency link. The adapter correctly refused to save configuration. It did not unlink/overwrite the existing virtualization helper or start/reset a VM. The native retry recognized installed current packages and passed actual client probes. Subsequent read-only use of the existing apex-cicd VM succeeds. This does not qualify creating a new VM with the conflicting helper; the learner retains native Homebrew diagnostics and must explicitly resolve such a host conflict before that separate operation.

## UI access failure

[Capture gap](screenshots/capture-gap.md) records failed app reacquisition, CUA reset, IAB and native Chrome attempts. It is an evidenced external access dependency for visual/print checks, not a reason to stop independent functional or document work.
