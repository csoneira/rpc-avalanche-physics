# AXISYM-012 running status

Created: 2026-12-15T17:27:03+02:00 (Europe/Bucharest).

## Request

Continue from the remote Sequence 28 owner handover and execute the single authorized axial refinement against preserved AXISYM-010 results. Preserve evidence and publish the current execution status.

## Synchronization and preflight

Fetched develop/test/main and fast-forwarded the clean principal checkout from c677fff7878d2697cfd21dfe0bb2fbf07f2ee028 to `ac2d53071ca18c481c5d191a15d01c424b690e81`. Sequence 28 was READY, owner CODEX, AXISYM-012, based on c677fff7878d2697cfd21dfe0bb2fbf07f2ee028. Exact-source push and PR checks 49567146405 and 49567159997 succeeded. `test` remains a61ef06934a28258513746d2131ecce25281f83f; `main` remains 821087811e8ba9247712fbac53985287dea85b49.

The original solver, transport, smoke and charge drivers, charge/growth analyzers, and paired synthetic input hashes matched AXISYM-010/011 records. The new launcher hash is 4b80cf851aad2a446fc04935e7a56a8dd23918f1322d6158cdc9c02fac0935d1; its plan-test hash is 1ffb38f92f5931df1d2162131bacb3923a9cef50e7d4231e49568a56280ea0ec. Both preserved reference directories were verified in place: each has matching manifest, NPZ, charge-analysis and growth-analysis SHA-256 identities, exactly one completed case, and 51 matching times from 0 to 25 ns at 0.5 ns cadence. No reference trajectory was rerun.

The packet's specified focused regression command passed: 28 tests in 6.10 s. Two existing SciPy PCHIP overflow warnings appeared in the domain-plan and growth tests.

## Durable job, still running

One locked radial-fixed axial-refinement driver was launched once at 2026-12-15T15:23:36Z. Job identity: PID 16168, `/proc` start ticks 773785, source commit `ac2d53071ca18c481c5d191a15d01c424b690e81`. External job directory: `/home/csoneira/.local/state/rpc-avalanche-physics/axisym-evidence/AXISYM-012-20261215T172316/`; output target is its `output/` child. At handoff, `exit-status.txt` reports RUNNING; the Python driver is active and no trajectory payload or analyzer output is present yet. Lock, identity, stdout/stderr, timing and status paths are established. Planned case is the single 48×1000 trajectory at the packet settings. Do not relaunch or terminate this PID; next executor must inspect this same job/lock and continue only after its exit status is known. Do not analyze until successful completion, and then run each existing analyzer exactly once.

## Answer and publication

This is an interim RUNNING handoff, not a result. Regression tests and reference provenance checks passed; the axial trajectory and paired analysis remain incomplete. No source changes, fitting or additional scientific case was made.
