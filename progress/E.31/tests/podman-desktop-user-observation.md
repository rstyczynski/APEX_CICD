# User-provided Podman Desktop observation — 13 December 2026

The Product Owner reported “perfect” after the cleanup recovery changes and supplied these three screenshots for the manual and deck. No agent installer execution or tests were performed for this update. Capture times and the precise executed source revision were not supplied. The images are ordered by the supplied inspection scenario: containers, volumes, networks; no chronological capture timestamps are inferred.

## Containers

The supplied Containers view shows apex-another-db RUNNING / PORT 1523 and apex-another-ords RUNNING / PORT 8082. This supports the displayed native status and published-port observations. It does not prove a SQL login, installed version, APEX page or the new summary output.

## Volumes

The supplied Volumes view shows apex-another-data, apex-another-images and apex-another-ords-config. Sizes are N/A. Presence does not establish contents, preservation equality, usage or capacity.

## Networks

The supplied Networks view shows apex-another-net and bridge, both with driver bridge. It does not prove consumer isolation or every cleanup branch. All three GUI views label the environment podman; the screenshots do not independently identify its machine as apex-cicd.

## Scope and provenance

The requested documentation maps to PBI-136 / SRS FR-26, the installation/preservation/cleanup and privately saved-default behaviors. This update adds operating guidance; it does not add acceptance gates. Earlier native qualification remains tied to source03960549. BUG-193–198 runtime verification remains unclaimed under the no-tests instruction. The revised connection/password summary is source-inspected only.

The original attachments are preserved alongside deterministic pixel crops. No UI was recreated or altered. Crop coordinates and hashes are in ../screenshots/podman-desktop-provenance.json. Crops were inspected at 1200px display width and contain no password values. The user separately reported an HTTP curl request to database port1523 returning an empty reply; protocol-specific guidance now separates Oracle Net from browser HTTP.
