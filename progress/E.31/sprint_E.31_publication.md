# E.31 prerequisite publication

## Released edition

Foundation prerequisites1.3.0 is live at https://rstyczynski.github.io/APEX_CICD/training/foundation/prerequisites/. Main source commit e65986f06182644faaaa72c3910d3b385235c154 and Pages commit a5864de35fe7e178c375b228a092c617d06f3fba preserve prior native history. Pages build completed2026-12-13 00:22:40 UTC. Served HTML exactly equals the reviewed source: SHA2566f3141494b5be5a262abc4ab766c0bda0da20e06481a64b633d18fb2ba151044. [Build](tests/pages-build.json), [verification](tests/publication-verification.json).

## Review and real verification

Independent documentation round2 verified all corrections and declared content ready for coordinated main/Pages publication. The local browser preview preceded release; only final version/date/banner and reviewed corrections changed. Native source and complete acceptance remain03960549, unchanged by documentation. Published source/footer history are in the same main commit. Pages changes only training/foundation/prerequisites/index.html, based on7025ac7d; concurrent E.30 pages remain unchanged.

Native Chrome opened the actual live page, followed its local-lab chapter, rendered the deletion warning before install, and captured the readable real viewport. The version-only footer1.3.0 opened the matching rendered GitHub#130 changelog and date. Back to training index and Prerequisites return both worked. [Actual UI observation](tests/browser-interactions.html#live-prerequisites), [capture gallery](screenshots/index.html). The same page serves both lesson modes; its shared setup is not a mode-switching tutorial. No copy buttons exist on this page and no clipboard execution is claimed.

## Scope and coverage

The accepted design requires affected initialization, preservation, cache, sparse dependencies and recovery to agree with the new installer, with live publication verified. Complete real native e31lab replay qualifies the affected behavior; scoped fresh sparse acquisition checks source dependencies, not a clean operating-system/client-tool or external-PDB learner run. The old custom helper/config-in-scratch recipe was retired in favor of official Podman repair, conditional named startup and inspection before destructive initialization. No retained VM was stopped/restarted to manufacture a recovery result.

## Release handling

Incomplete checkpoints stayed local while old live instructions still recommended --install retry and platform.env. After independent content readiness and complete native/UI evidence, source and Pages were pushed as one coordinated release. Main push completed to e65986f0; Pages immediately followed to a5864de3, then the actual build/served bytes/navigation were checked. No force push or history rewrite. The short build/cache propagation interval is not represented as instant atomic publication. Final lifecycle/evidence commits follow separately; source push alone was never treated as proof of live publication.

## Current prerequisite2.0.0 — explicit --replace contract

The PO superseded implicit all-stack replacement with existing-stack reporting and explicit selected --replace. Main12b9447b publishes source/manual/deck and matching prerequisite2.0.0; Pages645a7a0e changes only the prerequisite index. Pages build completed2026-12-13 11:09:36UTC. Served bytes equal the source exactly. Native Chrome visibly verified the changed local-lab instructions and followed the2.0.0 footer to the matching rendered GitHub#200 changelog. [Publication observation](tests/replace-publication.html), [receipt](tests/replace-publication.json), [gallery](screenshots/index.html).

No installer or tests ran at the PO’s request. Earlier1.3.0/native qualification remains historical. Current runtime paths and intentionally unrun checks are enumerated in [the contract decision](replace-contract-20261213.md). The closed sprint and qualification companion remain unchanged. The final evidence/archive bunch records completed delivery without claiming runtime testing.
