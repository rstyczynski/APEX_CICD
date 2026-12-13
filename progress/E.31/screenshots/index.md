# E.31 screenshots

[Offline gallery](index.html)

1. [Alpha: rendered Administration Services starting state](alpha-administration-start.png) — Actual alpha ORDS/APEX sign-in page rendered with blank Username/Password fields. No authenticated browser login is claimed.. Requirements: R7 native APEX access; P3 actual UI starting state and readable screenshot. [Evidence](../tests/browser-interactions.html#alpha-start)

2. [Gallery: first capture rendered](gallery-overview.png) — The offline gallery displayed its navigation, thumbnail and first actual capture. This historical screenshot precedes the remaining captures.. Requirements: P3 readable gallery. [Evidence](../tests/browser-interactions.html#gallery-first-render)

3. [Alpha: authenticated Administration Services](alpha-administration-authenticated.png) — ADMIN sign-in succeeded on alpha port 38080; Administration Services displayed management controls and workspace summary. AX independently read Oracle APEX 24.2.0.. Requirements: R7 usable APEX access; P3 actual authenticated outcome. [Evidence](../tests/browser-interactions.html#alpha-authenticated)

4. [Beta: rendered Administration Services starting state](beta-administration-start.png) — Beta port 38081 displayed the APEX 26.1 Administration Services sign-in page with empty fields.. Requirements: R7 usable independent second target; P3 starting state. [Evidence](../tests/browser-interactions.html#beta-start)

5. [Beta: authenticated Administration Services](beta-administration-authenticated.png) — ADMIN sign-in succeeded on beta port 38081; Administration Services displayed workspace summary and Oracle APEX 26.1.0 footer.. Requirements: R7 usable independent second target; P3 actual authenticated outcome. [Evidence](../tests/browser-interactions.html#beta-authenticated)

6. [Prerequisites: local pre-release desktop preview](prerequisites-local-preview.png) — Actual local Pages preview displayed readable desktop prerequisites, backlink and the truthful unpublished-draft banner before release. Detailed warning/preservation/cache headings were read back separately; this viewport is the page start.. Requirements: P3 affected prerequisites rendered inspection; draft is not live-release evidence. [Evidence](../tests/browser-interactions.html#prerequisites-local-preview)

7. [Prerequisites1.3.0: live initialization warning and guarded clone block](prerequisites-live-initialization.png) — Actual published Pages chapter shows the default all-stack/data deletion warning before the guarded clone/sparse/install block, qualified catalog and private-cache explanation.. Requirements: P3 affected edition live rendered verification; default-deletion safety. [Evidence](../tests/browser-interactions.html#live-prerequisites)

8. [User-provided Podman Desktop: containers](podman-desktop-containers.png) — apex-another-db RUNNING on port 1523; apex-another-ords RUNNING on port 8082; capture time unavailable; received 2026-12-13. Requirements: PBI-136 / FR-26 operating guidance; user observation only, no new functional qualification. [Evidence](../tests/podman-desktop-user-observation.html#containers)

9. [User-provided Podman Desktop: volumes](podman-desktop-volumes.png) — Three named another volumes are present; sizes N/A; capture time unavailable; received 2026-12-13. Requirements: PBI-136 / FR-26 operating guidance; user observation only, no new functional qualification. [Evidence](../tests/podman-desktop-user-observation.html#volumes)

10. [User-provided Podman Desktop: networks](podman-desktop-networks.png) — apex-another-net and bridge are present with bridge driver; capture time unavailable; received 2026-12-13. Requirements: PBI-136 / FR-26 operating guidance; user observation only, no new functional qualification. [Evidence](../tests/podman-desktop-user-observation.html#networks)

11. [Live prerequisite2.0.0 replacement instructions](prerequisites-live-replace-2.0.0.png) — Actual published page explains existing-stack reporting and explicit selected --replace; no installer was run. Requirements: PO revised operating contract / FR-26 / tutorial publication guidance. [Evidence](../tests/replace-publication.html#live-replacement-guidance)
