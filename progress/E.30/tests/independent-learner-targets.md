# E.30 independent learner targets

The 4.0.1 setup replay covered PBI-130 and the local Podman path for [BUG-189](../../../BUGS.md#bug-189--e30-fresh-runs-compete-for-one-training-schema). The training PDB already contained the legacy `E30_LEARNER` schema, owner ID 196, and app 830016 with the World-name policy table. Setup on the v4 starting tag refused with `ORA-20401` on the reported learner attempt.

Two new exercise folders provisioned separate schema and app pairs, `E30_RUN_830176` / 830176 and `E30_RUN_830147` / 830147. SQLcl 25.4.2.0 build 25.4.2.37.1654 saved each connection separately. The published baseline 1.1.4 ZIP applied 36 changesets using each exercise’s generated mapping, and both app URLs opened their respective sign-in pages. Cleanup of the first new target left the second app accessible. Cleanup of the second left app 830016 accessible. The legacy target was never a cleanup input.

The published v5 receiver tag resolves to `107f7dceb703c190623bf2176d33b8683d3729aa`. Git verified zero differences from v4 in `src`, `dist`, `.dbtools` and `.github`. The downstream native package and receiving workflow are unchanged. The live replay here covers the collision, baseline and scoped cleanup on the local Podman route.
