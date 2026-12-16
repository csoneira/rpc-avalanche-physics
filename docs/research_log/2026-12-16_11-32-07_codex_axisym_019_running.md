# AXISYM-019 running handoff

Recorded: 2026-12-16T11:32:07+02:00 (Europe/Bucharest).

## Request and preparation

The user requested continuation from remote ownership. Fetched develop/test/main, then fast-forwarded the clean principal checkout from `2f1610587d33c1d288f9749dcbbc46b3c2234c61` to pinned `origin/develop` `29ccc8309c2dcbc4502be2541b942a64d8699234`. Remote Sequence 44 was READY, owner CODEX, packet AXISYM-019. `origin/test` remains `a61ef06934a28258513746d2131ecce25281f83f`; `origin/main` remains `821087811e8ba9247712fbac53985287dea85b49`. Exact-source push and pull-request CI succeeded (workflow run IDs 49763646331 and 49763658796). No competing trajectory writer was present; available memory was 809 MiB and free disk 5001 MiB, above packet thresholds.

The preserved AXISYM-016 artifacts were rehashed and matched their report: manifest `91bda3672823ad70d673c6cab6073fc3d55dec2bd55be1cb1ba3f1d5c8bfe1ba`, NPZ `69f48b8867ee1e9ed84f05ee813b34d753e7990562a114072319786d50af81b6`, charge analysis `d83de74fefac17d297ac52ad3241f40222d84385dd689cb23d7a9dda8787079c`, growth analysis `cb2f5832722734a82d2bb09f50df14a5a6fead29fe23184a002c588dfbe9bf58`. AXISYM-018 analyzer result SHA-256 `5330210e1d7a511816731b1abcf1a8ee79c76516a613bdda368fd5e7a3bbd8e7` also matches. The old AXISYM-016 charge-driver hash `84b09c89707013b9dd264dea5d54812d10ebe4384e4069b957b2bf589a7613a4` matches its preserved manifest and historical source commit. The current charge driver retains default gap 2.5 mm and adds only a `gap_m` argument used in manifest construction.

Pinned source hashes: solver `31eabe568856e7b6faf195ce4fced3d025804651068f14fbec281e3bc1966a83`; modern transport `6be36ab83f0ef1435d9c06b5f86cf92a6b1b193b4bc8f400b6085192c3d6ade2`; smoke driver `a99aa55357da0e2634d850db87e8eacb3b9583674b8a2f1911468c1a64be74b2`; current charge driver `5527c0d518834166e9223592079dde1f6bfa0600162db0afd7c47ed5d7f29126`; growth analyzer `67a98fde4c3eaa23355582ef4390851ec45948e682b7f200094d683402c6ceb6`; gap launcher `5e8a20d1ed84982e8ee24b677d8906fc9eb2fb7be2fefb0bc65bc6d1a505ed2d`; gap test `555e149e9ef686095f72b4b128b6c69d8604c2a7f8ec2ed0bf4964d43e3a72d3`. All 43 specified tests passed in 5.85 s; three existing SciPy PCHIP overflow warnings appeared in the domain, growth and nondefault-gap persistence tests.

## Durable run

One locked invocation is active; do not relaunch or terminate it. Evidence directory: `/home/csoneira/.local/state/rpc-avalanche-physics/axisym-evidence/AXISYM-019-20261216T113128/`. Command: `python3 -B fonte1996/software/run_axisymmetric_gain_gap_check.py --output <directory>/output`, with single BLAS/OMP threads and source commit `29ccc8309c2dcbc4502be2541b942a64d8699234`. Job identity is PID 20067, `/proc` start ticks 3347153, started `2026-12-16T09:31:58Z`. At handoff its status file says `state=RUNNING`; stdout, stderr, timing and lock files are retained beside output. Planned case is the sole 48x700, 3.5 mm, 900 kV/m, 35 ns trajectory at .5 ns saves. Do not analyze until successful completion; then run the existing charge and growth analyzers each exactly once.

On continuation, verify this same PID/start identity and status first. Preserve partial evidence and actual failure if incomplete. No extra case, fit, source fix, extrapolation or physical claim.
