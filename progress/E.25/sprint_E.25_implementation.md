# Sprint E.25 implementation

Status: under_construction. [Accepted design](sprint_E.25_design.md) owns implementation choices; [checklist](requirements-evidence.md) owns acceptance progress. No closure or production-readiness claim.

## BUG-1

New private sprint source c6377e6 and public synthetic controller 5ec1dc6 retain the E.22-derived shared algorithms. A native workflow condition requires successful upstream execution/cleanup before green publication; report artifacts precede the condition. A dispatch-only fault after actual cleanup makes the upstream job fail. actionlint passes; real hosted fault run 46970171898 is pending. Independent trust pins controller and exact workflow blob.

## Native replay environment

An owned E25PDB clone of the prepared E24PDB preserves the original PDB. Native registry reports VALID APEX 26.2.0. Transient SQLcl profiles use the exact pinned 26.3.2.330.1443 build and live outside checkout scratch. E24 names remain fixture identities. A distinct loopback ORDS container on 8185 initially lacked its copied wallet password secret (HTTP 571); native ORDS secret configuration on this owned clone repaired it. Actual application login and separate developer workspace login work. A classic Hello-facing page-title edit was saved in App Builder, with starting/edit/saved captures; native capture/stage follows. This is diagnostic authoring, no accepted managed merge/release or new component ownership enforcement claimed. Existing operational controls remain required for accepted delivery.

Native_sqlcl.py is reused one-command glue: it selects/compares the release/build before lifecycle operations and preserves guarded output. It does not sequence or implement PROJECT. All native operations remain visible in commands/workflow steps. Media are cropped to remove address bars/session tokens before versioning. The exact screenshot index and functional assertions are pending.
