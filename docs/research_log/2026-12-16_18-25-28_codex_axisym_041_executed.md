# AXISYM-041 bounded continuation execution

Created: 2026-12-16T18:25:28+02:00 (Europe/Bucharest).

## Request and scope

The user asked to continue the active AXISYM-041 packet. Executed only its authorized two five-interval advances and final charge-only analysis; no tests, source edits, imports as a separate task, further advancement, or new scientific investigation. Principal checkout was clean at fetched `develop` base `8531a50fc0301080e992af57c5a26f9aaffa936d`. Current owner changes to ChatGPT for review.

## Evidence and protected runs

External evidence directory: `$HOME/.local/state/rpc-avalanche-physics/axisym-evidence/AXISYM-041-20261216T181927`. Historical input, prefix and store paths are recorded in its `paths.txt`. Receipt SHA-256 `c7a92ce2af44d935566b4f23491a7c64c3a8c52f6f968c41777b9fb9e854e3cd`; plan SHA-256 `faddef0826bb23248ea4e934900c32c51ff3b2d58a8a8f7b09908f7df4dac6af`. Protected helper and guard matched the packet pins: `4b253fc0cf555a7ecb40130630507dfac4260d9c3db1caf8a373af5c5888a4da` and `daa50632be720fe52ebf035071958b6c27c9c975cabd98700f0f091deecd0ceb`.

Both advances used separate systemd user scopes capped at 536870912 bytes and zero cgroup swap, nice 10 / ionice class 3, 60-second timeout, one numerical thread. Batch 1 ran 18:19:46+02:00 for 9.95 s, exit 0, paused at index 11 / 4,829 steps (40.5 ns), peak RSS 88,736 KiB, cgroup peak 101,744,640 bytes, all memory events zero. Batch 2 had a fresh passing preflight at 18:20:44+02:00 (MemAvailable 2,173,200 KiB, PSI some/full avg10 0.00/0.00%, disk 5,497 MiB; swap advisory); scope `rpc-axisym041-advance43-20261216T182101-26381.scope` ran 9.89 s, exit 0, paused at index 16 / 5,173 steps (43 ns), peak RSS 88,648 KiB, cgroup peak 56,606,720 bytes, all memory events zero. In-scope gates passed before and after each run. Batch 1 preflight was 18:19:27+02:00 and passed; complete gate snapshots are retained in the logs.

Both advances emitted only the exact previously accepted SciPy warning: `_cubic.py:313 RuntimeWarning: overflow encountered in divide`, expression `whmean = (w1/mk[:-1] + w2/mk[1:]) / (w1 + w2)`. No warning was emitted by analysis. The initial standalone resource probe for analysis was outside the dedicated cgroup and therefore could not pass the cgroup portion; it did not launch science. The one authorized analysis invocation then used its own capped scope and its fresh in-scope gates passed at 18:24:01+02:00 (MemAvailable 2,552,315,904 bytes, PSI some/full 0/0%, disk 5,724,704,768 bytes). Analysis scope `rpc-axisym041-charge43-20261216T182401-26637.scope` ran 1.67 s, exit 0, peak RSS 77,416 KiB, cgroup peak 134,819,840 bytes, memory events zero.

## Validation and findings

Advance reports: `advance-40p5.json` SHA-256 `34fcd81771ceccefc0693148047732e2b1950b0a431feb55ea154114de899eb1`; `advance-43.json` SHA-256 `39c6871f00298ea92688cb61115ecdf1cfc853bf51d40d9632f6656ced3bc3f1`. The analysis report `charge-43.json` SHA-256 is `70a01df60c9ec0390bbe77a519ec675d39a75831bc17de29a6a24d70f3d19d80`.

Validated 17 contiguous frames at 35.0–43.0 ns, indices 0–16, with strictly increasing cumulative steps `[4115,4177,4240,4303,4367,4431,4496,4561,4627,4694,4761,4829,4897,4966,5035,5104,5173]`; no terminal record. The final analysis report contains 87 unique scalar rows, the 35 ns seam once, all 17 matching suffix record and payload hashes, the pinned plan hash, finite seven charge terms, monotone losses and suffix charge/moment/eventual residuals below `1e-10`. Post-analysis store inventory has exactly these 17 frame/payload pairs, `plan.json`, and `writer.lock`; record and payload hashes match the report. The initial pinned 38 ns report, its seven record/payload pairs, receipt and plan were revalidated and preserved through the first batch; the inventory snapshot before and after batch 1 matched.

At 43 ns: `N=55,936,351.8163`; accumulated electron charge `Qe=2.1892699606 pC`; projected `Qe=2.6344033289 pC` including remaining `0.4451333683 pC`; projected ionic charge `Qi=23.4769464759 pC`; projected total `26.1113498047 pC`. Change 38–43 ns: accumulated Qe `+0.2780101225 pC`, projected Qe `-0.0228481567 pC`, remaining Qe `-0.3008582793 pC`, Qi `+0.2010671509 pC`, total `+0.1782189941 pC`. Change 35–43 ns: accumulated Qe `+0.8488451716 pC`, projected Qe `+0.1713896970 pC`, remaining Qe `-0.6774554746 pC`, Qi `+2.5545707136 pC`, total `+2.7259604106 pC`. The report's fractions use the common observed-endpoint denominator and are retained in full with the report. Collection remains unstable/unverified: no qualifying time, persistent suffix, verified reference collection or complete horizon. Ionic quantities remain conditional projections; temporal changes do not establish causal recovery or experimental validation.

No blocking failure occurred. The uncapped standalone preflight limitation is documented above; the actual capped analysis wrapper gate passed. No source or simulator files changed. No branch promotion, merge or release occurred.

## Publication handoff

This research entry and root `CONTINUATION.md` Sequence 83 are the only repository changes. They report status `EXECUTED`, owner `CHATGPT`, base `8531a50fc0301080e992af57c5a26f9aaffa936d`, link this result and request ChatGPT review. Raw phase logs and reports remain at the external evidence directory above; the report SHA-256 values identify the outputs. Publication and remote verification are to be recorded in the response after the non-forced develop push.
