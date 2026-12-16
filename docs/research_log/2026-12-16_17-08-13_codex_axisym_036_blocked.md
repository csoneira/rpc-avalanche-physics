# AXISYM-036 protected test setup blocked — execution record

Created: 2026-12-16T17:08:13+02:00 (Europe/Bucharest).

## Request and synchronization

The user asked Codex to continue the remote AXISYM-036 packet. Fetched Sequence 72 READY, owner CODEX, based on `0988743f02667764ac4b9696c495233f0ae415c6`. The principal checkout was clean and fast-forwarded to `cbc67530060577f5e4312432aac33cc9d9766a4e`; `origin/test` remained `a61ef06934a28258513746d2131ecce25281f83f` and `origin/main` remained `821087811e8ba9247712fbac53985287dea85b49`.

The accepted numerical candidate remains `51a5be9f1367e2630f169100c7e47a221b17c68b`. The only source/test changes relative to it are the packet-authorized resource guard and its focused tests; other changes are coordination/README and the previously approved CI trigger policy. No test cases were executed, no CI was dispatched, and no scientific code changed. New source SHA-256 values: `axisymmetric_resource_guard.py` `daa50632be720fe52ebf035071958b6c27c9c975cabd98700f0f091deecd0ceb`; `test_axisymmetric_resource_guard.py` `ddc014cd711d8f2dd088fb82a15835bce76b7bacefda776b4f665999e59e8eaf`.

## Preflight and protected test attempt

External job: `$HOME/.local/state/rpc-avalanche-physics/axisym-evidence/AXISYM-036-20261216T170507/`. One preflight at `2026-12-16T17:05:07+02:00`: boot ID `577dddc7-b5ba-41b8-b271-cc941766d436`; MemAvailable 2,339,172 KiB; SwapFree 588 KiB (advisory under revised policy); PSI avg10 some/full 0.02%/0.02%; disk free 5,695 MiB. No checkpoint driver process was visible; the existing store lock was available. Thresholds passed.

The fresh user systemd scope was created and its cgroup path, `memory.max=536870912`, and `memory.swap.max=0` were verified. `memory.events` before the command was all zero. However, nested single quotes in the submitted wrapper split the `bash -c` body. The timed command actually executed was `timeout 60s bash -c` with no command argument; `/usr/bin/time` recorded exit 2 and 0.00 s. The resource-inspection fragment then ran outside the scope in the terminal cgroup, reported no finite memory/swap limits, and correctly failed closed. It did not launch pytest. The attempted invocation, observed output, timing, cgroup identity/limits and the missing after-events/peak limitation are preserved in the external job directory. There was no retry.

A post-attempt snapshot at `2026-12-16T17:07:10+02:00` recorded MemAvailable 2,294,224 KiB, SwapFree 8,448 KiB, PSI avg10 some/full 0.00%/0.00%, disk free 5,690 MiB. The original AXISYM-033 receipt, plan, frame 0 and NPZ payload were checked by streaming SHA-256 before and after; all four hashes match the pinned values. JSON checks confirmed the imported 35 ns / 4,115-step anchor, without loading the NPZ. The old store remains unchanged.

## Stop and publication

No numerical packages, NPZ payload, pytest cases, fresh import, continuation interval or charge analysis ran. The setup/gate failure and missing after-events/peak evidence block all further phases under AXISYM-036. This report and Sequence 73 handover are the only repository changes for this execution. Validate with the shared checker against previous Sequence 72 and expected parent `cbc67530060577f5e4312432aac33cc9d9766a4e`; publish non-forced and verify remotely.
