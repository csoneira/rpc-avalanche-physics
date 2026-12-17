# AXISYM-037 focused validation and one interval — execution record

Created: 2026-12-16T17:31:00+02:00 (Europe/Bucharest).

## Request, source and checkout

The user asked Codex to continue AXISYM-037. Fetched Sequence 74 READY, owner CODEX, based on `401160aef40c2b25c004c537911c8072a7d3d729`. The clean principal checkout fast-forwarded to `5330b1e830576e1cfc7d90a2bc49159aa2455b47`; test stayed `a61ef06934a28258513746d2131ecce25281f83f`, main stayed `821087811e8ba9247712fbac53985287dea85b49`. The accepted numerical candidate `51a5be9f1367e2630f169100c7e47a221b17c68b` remains unchanged except the authorized resource guard, its focused tests and phase wrapper. No CI or broad regression suite ran.

SHA-256: guard `daa50632be720fe52ebf035071958b6c27c9c975cabd98700f0f091deecd0ceb`; focused test `ddc014cd711d8f2dd088fb82a15835bce76b7bacefda776b4f665999e59e8eaf`; protected phase helper `77696dd87139a444b5da91994373072616127e6ba3a6229bb8a9967bc43ed7c9`. `bash -n` passed. The helper used direct argv arrays, not nested command strings.

All external job artifacts are under `$HOME/.local/state/rpc-avalanche-physics/axisym-evidence/AXISYM-037-20261216T172442/`; each phase has distinct logs and a unique systemd user scope.

## Protected focused tests

Preflight at `2026-12-16T17:24:42+02:00`: MemAvailable 2,708,964 KiB, SwapFree 4,020 KiB (advisory), PSI avg10 some/full 0.00%/0.00%, disk free 5,642 MiB; cgroup v2 present, original store lock available, no active checkpoint worker, no current-boot kernel OOM entries. The protected scope `rpc-axisym037-test-20261216T172442-21492.scope` verified memory.max 536,870,912 and memory.swap.max 0. Both in-scope gates passed. Exactly 20 focused tests passed in 0.35 s; peak RSS 29,344 KiB, cgroup peak 25,452,544 bytes, all memory.events counters unchanged at zero. Post snapshot at 17:25:06+02:00: 2,646,936 KiB available, PSI 0.00/0.00%, 5,641 MiB disk.

## Fresh protected import

Before import, the prior AXISYM-033 receipt/plan/frame/payload hashes matched their pins; JSON confirmed one 35 ns frame with 4,115 steps and no terminal record. The original store lock was available. Preflight at 17:25:48+02:00: 2,524,788 KiB available, 4,472 KiB swap free, PSI 0.00/0.00%, disk 5,641 MiB, no current-boot OOM entries.

Scope `rpc-axisym037-import-20261216T172611-21605.scope` had verified 512 MiB/zero-swap limits; in-scope gates passed before and after. Import exited 0 in 1.20 s, peak RSS 76,604 KiB, cgroup peak 96,780,288 bytes, no memory event increments. New receipt `c7a92ce2af44d935566b4f23491a7c64c3a8c52f6f968c41777b9fb9e854e3cd`; plan `faddef0826bb23248ea4e934900c32c51ff3b2d58a8a8f7b09908f7df4dac6af`; frame 0 `de6d4c6a209bd3a5b18c1a4f9cf4b5f27579d97e645aeafdc0a539df31b83032`; payload `093c40305e921e11bbccfc477b099c3004489b2cf840242a886dbccf2cd919c5`.

JSON/streaming-hash verification showed the new plan is structurally identical to the old plan except the authorized `axisymmetric_resource_guard.py` source hash; `anchor_sha256` is unchanged (`82d8f381c8b514d7df20b9e6eb31747a9a4e1e045f747b869b565d8daaea4647`), and the receipt anchor dict matches exactly. Environment remains Python 3.10.12 / NumPy 2.2.6 / SciPy 1.14.1; all pinned historical inputs match. A first standalone verifier had a syntax error before reading data; a corrected stdlib-only verifier passed, and the failed attempt is retained in `import-verification-error.txt`. No unprotected numerical import or NPZ load was used.

## One bounded interval

Preflight at 17:27:42+02:00: 2,256,124 KiB available, PSI 0.00/0.00%, disk 5,605 MiB; lock available. Scope `rpc-axisym037-advance-20261216T172759-21874.scope` verified the 512 MiB/zero-swap cap and passed before/after gates. Driver exited 0 in 3.54 s, status `paused`, index 1, cumulative steps 4,177 (increment 62), absolute endpoint 35.5 ns. Frame 1 SHA-256 `a936d827166b2e065be8d7249ea60253fc4372caa68536b2d291489c8251f6d2`; payload `450fac75ef9ed4f53f06e282a218ea8dbae3359c2542b9d1360b60c5d262f7d8`. No terminal record; store has exactly frame 0 and frame 1 with their payloads, the unchanged plan and writer lock. Final independent streaming hash comparison confirmed receipt, plan, frame 0 and original payload unchanged.

Cgroup peak was 94,277,632 bytes; peak RSS 86,516 KiB; all memory.events counters remained zero. Post snapshot at 17:28:33+02:00: 2,088,360 KiB available, SwapFree 256 KiB (advisory), PSI some/full avg10 0.03%/0.02%, disk 5,603 MiB. The driver emitted SciPy `RuntimeWarning: overflow encountered in divide` at `scipy/interpolate/_cubic.py:313`, but exited successfully; warning is retained for review. The optional separate charge-only analysis was skipped because the packet time budget was exhausted and the warning requires review. No second interval, field/growth reconstruction or additional numerical work ran. No charge scalars at 35.5 ns are claimed.

## Publication

This timestamped report and replacement Sequence 75 handover are the only repository changes. Status is PARTIAL for ChatGPT review; no next phase is authorized by this report. Validate with the shared checker using previous Sequence 74 and expected parent `5330b1e830576e1cfc7d90a2bc49159aa2455b47`; push non-forced and verify remote presence and unchanged test/main.
