# E.31 implementation record

## Current increment

PBI-136 is under construction. No acceptance or closure claim. Native installer and cache/cleanup adapter are implemented and fast checks pass; real integration and independent construction review remain pending. [Design](sprint_E.31_design.md) and [requirement checklist](sprint_E.31_requirements_evidence.md) define scope.

## Implementation

`apex-lab.py` validates the supported catalog and creates labelled, separate Podman resources through the existing native installer scripts. The default initializer selects all owned lab resources for removal; preservation retains them and requires an unused target name/ports. Standalone cleanup supports selected stacks or all. It inventories consumers before removal and refuses ambiguous legacy or foreign ownership. It never uses Podman prune or deletes host history. A home-directory mode 0600 cache saves generated passwords before installation; updates use a hidden prompt or private stdin, atomic replacement and an exclusive lock. Native verification compares actual database/APEX/ORDS versions, registry validity, invalid objects, HTTP/static files and privately authenticates cached accounts.

The Foundation wrapper routes installation, provisioning and checks through the selected connection and resource names. Existing tools installation stays explicit/reused. SQLcl PROJECT is not invoked. Native APEX/ORDS installation stays in the existing SQL*Plus and ORDS CLI tools. No GitHub Actions scheduler or competing deployment framework is introduced.

## Decisions and observed corrections

Superseded candidate decision: initially selected database 23.26.3 with APEX 24.2 and 24.1/ORDS 25.3. The 24.1 candidate later failed native qualification and is excluded; see Native version-candidate revision below. Only native evidence establishes qualification. PBI-136 names no exact requested version numbers; the catalog bounds the promise and rejects unsupported requests before deletion. Image pins reuse scripts/apex-images.env. APEX 24.2's existing SHA-256 pin is retained. The APEX 24.1 archive came from Oracle's HTTPS download URL on 2026-12-12 and SHA-256 is 619b16ba751312cc75fc8275aad648ebfdf90dda5702623560488f822ac43b9c. This is a downloaded-byte pin, not a separately fetched Oracle checksum claim. Compatibility sources are in the design.

Fast cache tests initially failed because macOS's temporary directory alias differed from its resolved path in the test fixture. Corrected the synthetic fixture to use the resolved home path; all three focused groups now pass. This was a development check, not the final quality gate. Image metadata labels exist on legacy containers, so recognition distinguishes installer ownership labels from inherited image metadata rather than rejecting all metadata.

Live acceptance order refines IT-1 to reduce repeated APEX installs while preserving R1–R8: install alpha, preserve beta, selective beta cleanup, recreate beta, default gamma initialization deleting both alpha/beta, standalone all cleanup deleting gamma. The all cleanup command and default cleanup share the same native deletion logic; live default removal exercises multiple stacks, and standalone --all removes every remaining stack. No stricter requirement that every cleanup command start with two stacks is inferred. All retained/unrelated assertions still run at each stage. Before/after retained-workspace timestamps start before the first wrapper call, as requested by the design review.

## User documentation

Operating instructions and recovery will be delivered in [user manual](sprint_E.31_user_manual.md) and the [walkthrough](sprint_E.31_increment_demo.md). Until their copyable blocks and live evidence are verified, they remain pending. Supported host: existing Apple Silicon Podman lab, Bash/Python and pinned native images/archives. No independent clean-desktop acceptance is claimed. Private password values are never demonstration or test-log content.

## Construction review corrections in progress

The independent construction review identified nine issues. Corrections route external-target checks before every local dispatch, retire the unsafe historical rebuild route without reading or modifying the protected credential record, validate complete legacy topology and ownership metadata, serialize by canonical engine/lab independently of cache paths, preserve native identities for interrupted-cleanup recovery, separate inventory/preservation from deletion-only consumer checks, validate the full private-cache schema and mark removed records historical. The live specification now exercises standalone all cleanup with two real stacks, a real unrelated network consumer, and exact negative diagnostics. The original source observations and responses are retained in review records. These working corrections await independent recheck.

A native discovery check found this Podman release returns an empty result for secret label filtering even though secret inspect reports the stored labels. The adapter now uses native secret list followed by native inspect to filter stored labels. No password data is read or logged by discovery. This is an API adapter using supported native operations, not a custom resource authority. Final cleanup checks must prove secret removal as well as containers/volumes.

## Native version-candidate revision

APEX 24.1 was an implementation-selected candidate, not an accepted fixed Product Owner version. Its native installation on 23.26.3 failed with missing SYS.RESOLVE_SYNONYM grant and INVALID registry. The adapter stopped; no undocumented grant or internal patch was applied. Replaced that catalog candidate with native APEX 26.1/ORDS 26.1.1 as required by Oracle's 26.1 compatibility documentation. APEX archive SHA-256 after the completed Oracle HTTPS download is 06df14e7c8465747ee45c36c5a0b09821bf2b244db0e201d3cc44abb0403f023. ORDS's pulled native ARM64 manifest digest is e5e8a592e9e1845681b79a99784d443fe788332c1471da3a631c91cb1ebef4b0; native --version reports 26.1.1.r1321130. Actual new installation remains pending. Earlier 24.1 records stay historical. This changes neither the PBI outcomes nor the selected core technologies.

The failed beta stack was selectively removed through the current native adapter; the redacted cleanup log confirms its database container, three persisted volumes, network and secret were removed. The original alpha and unrelated workload were outside the selection. The new beta attempt retains alpha and uses separate ports/volumes.

## First formal A3 failure and focused corrections

The first A3 attempt ended nonzero after 517.28 seconds. Both real stacks installed and verified, invalid expected-release refusal matched its exact diagnostic, foreign-name collision and real network-consumer refusal preserved state, and preserved SQL sentinels passed. The password-change fixture failed with ORA-65066 because SYSTEM is common and the test attempted its change from FREEPDB1. The archive checker also found a missing export-method.md link. These were recoverable failures, not an external blocker or completed acceptance. The fixture now performs its actual global SYSTEM change from CDB$ROOT with CONTAINER=ALL; the export-method page records the actual archive interface/coverage.

Quality review of the cache identified a real account distinction: the image provides the same initial SYS/SYSTEM password, and native APEX REST configuration provides the same initial listener/REST-public-user password. Independent SYS_PASSWORD and APEX_REST_PUBLIC_USER_PASSWORD fields now retain the unchanged account values when SYSTEM or the listener is manually changed. Native verification authenticates SYS as SYSDBA through the published service as well as SYSTEM and both REST accounts. The new fields preserve known unchanged generated values in the disposable test cache; the failed ORA-65066 mutation changed no server password. No PDBADMIN default is claimed. Targeted actual password recovery and the full affected sequence must pass before acceptance.

IT-2 does not impose an arbitrary minimum screenshot count because the Product Owner explicitly permits a documented unavailable-capture gap. It validates metadata or a visible truthful gap, local links/anchors and readable archive pairs; browser rendering/navigation and final slide inspection remain separate handover checks. This structural test cannot approve those pending manual observations.
