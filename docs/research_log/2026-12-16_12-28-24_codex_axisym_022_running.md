# AXISYM-022 running collection extension

Recorded: 2026-12-16T12:28:24+02:00 (Europe/Bucharest).

## Request and preparation

The user requested continuation of authorized AXISYM-022. Remote Sequence 51 was READY, owner CODEX, based on `22083f1658f729a5729d3d78c34f467f7460dc82`; fetched and fast-forwarded the clean principal checkout to `00e0ca826495880fde471992d502764619c25ad5`. `test=a61ef06934a28258513746d2131ecce25281f83f`, `main=821087811e8ba9247712fbac53985287dea85b49`. Exact-source CI runs `49774050773` and `49774036359` passed. Available memory was 946 MiB and free disk 4920 MiB; no competing writer or AXISYM-022 output existed.

Verified existing solver, modern transport, smoke/hash helper, current charge launcher, charge/growth analyzers, planar charge helper, and preserved AXISYM-016 artifact hashes against the packet and prior reports. The original 2.5 mm charge launcher SHA-256 `84b09c89707013b9dd264dea5d54812d10ebe4384e4069b957b2bf589a7613a4` was verified at its historical source commit `bf579c4b21d00e61890c66620f04c355ec75df30`; the current gap-enabled launcher remains separately pinned. Preserved AXISYM-021 budget output SHA-256 is `f34d93bb34b82a81b13ac0c47fee0cef35b2c3be2680863ffababc8e91a0313b`. New collection launcher/test SHA-256 values are `62dfa89b3e3cf0c174102b28af8418ed492a32b1aa40b14b845c923d9c195608` and `59955f70f65386ed805498f1640d5e62df6e0c800f849f082f6243037797e956`.

The exact 50-test packet suite passed in 6.80 s; three inherited SciPy PCHIP overflow warnings occurred. One detached wrapper was terminated before the driver created any output directory or manifest; this pre-launch operational failure is preserved in `/home/csoneira/.local/state/rpc-avalanche-physics/axisym-evidence/AXISYM-022-20261216T122615/` and is not a trajectory execution. The only authorized physics run is active in a managed foreground session under a durable flock.

## Active job identity

Evidence directory: `/home/csoneira/.local/state/rpc-avalanche-physics/axisym-evidence/AXISYM-022-20261216T122751/`. PID `24095`, `/proc` start ticks `3684579`, source commit `00e0ca826495880fde471992d502764619c25ad5`, started `2026-12-16T10:28:13Z`. Its external lock is held; status is RUNNING and the output manifest exists. The one authorized 48x500, 2.5 mm, 900 kV/m trajectory uses the original seed and transport, CFL .4, MUSCL, saves every .5 ns through the bounded 65 ns horizon, with the existing 20,000 accepted-step budget. Do not relaunch or terminate it. After successful completion, continue the packet’s exact prefix checks and run existing charge and growth analyzers once each; then extract the species budget through its specified external helper.
