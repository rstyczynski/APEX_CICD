# E.21 verification

## Results currently established

Initial red skeleton failed before CLI implementation. New-code A1 smoke and A2 unit passed; twenty-six synthetic unit cases establish pure selection/verifier contracts and equivalent CLI/action authenticity decisions. They do not prove Oracle or hosted behavior. The [real local matrix](tests/local-matrix/matrix.json) separately establishes actual E5/E6 selective/bulk execution, native failures and correction, incomplete single-test refusal, dependency staleness/tampering and execution-race refusal. The native run discovered six E5 and eight E6 tests across two packages per API, with zero failures/errors/disabled tests in valid full runs.

Hosted runs and native packaged-migration qualification remain pending. Full smoke/unit/integration regression remains pending. No PBI-089 completion or sprint closure is asserted.

## Commands and prerequisites

Run from the progress repository root with Node and pinned dependencies installed. The gate wrapper invokes the repository's existing tests/run.sh, retaining timestamped logs and preserving historical generated evidence byte-for-byte; it does not orchestrate a product pipeline.

```bash
python3 progress/E.21/run_gate.py A1_smoke --smoke --new-only progress/E.21/new_tests.manifest
python3 progress/E.21/run_gate.py A2_unit --unit --new-only progress/E.21/new_tests.manifest
```

These executed commands return gate exit zero. The actual Oracle matrix requires the current dedicated candidate checkout, explicit prepared-host Podman SQL transport and the isolated E21_APP context application. Its receipt records exact source and commands. The final manual will give the complete reproducible preparation sequence; that sequence is not yet a handover-ready claim.

## Artifacts

[Initial red](test_run_initial_red.log), [A1 smoke](test_run_A1_smoke_20261201_155328.log), [A2 unit](test_run_A2_unit_20261201_155328.log), [real matrix](tests/local-matrix/matrix.json), [native bulk pilot](tests/local-bulk-pilot.log), [isolated application import](tests/app-prepare.log). Subsequent timestamped logs are retained alongside this report and will be reconciled in the final audit.
