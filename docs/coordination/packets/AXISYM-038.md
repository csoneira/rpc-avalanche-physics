# AXISYM-038: charge verification and first five-interval batch

Owner CODEX. Review [AXISYM-037 execution record](../../research_log/2026-12-16_17-31-00_codex_axisym_037_partial.md) and [review](../../research_log/2026-12-16_17-32-43_axisym_037_review.md). The revised guard passed 20 focused tests, zero-step import preserved the original anchor exactly, and first scientific interval reached 35.5 ns in 62 new steps. Charge analysis was skipped. This packet authorizes analysis first, then one batch of five 0.5 ns save intervals (35.5–38 ns), then conditional charge-only analysis. No repeated tests, import, refit, extra advance, automatic retry, full regression suite, online science, data transfer, dependency/host configuration changes or CI dispatch.

## Preconditions

Require Sequence 76 READY AXISYM-038, descendant of 465bf23f36799d79221aacb95de10ad9d6249eb7; clean principal checkout and non-forced fast-forward. Accepted numerical candidate 51a5be9f1367e2630f169100c7e47a221b17c68b; revised guard/tests accepted in AXISYM-037. Only outer helper changed this turn to permit an explicit advance segment count 1–5 (default 1). No checkpoint-pinned source changed. Verify source hashes, including guard daa50632be720fe52ebf035071958b6c27c9c975cabd98700f0f091deecd0ceb; record new helper SHA-256. Run bash -n on helper. Shell-only invalid argument checks (fresh empty external log directories, invalid segment 0 or 6, expected exit 20 before cgroup access) permitted; no scientific tests. Main 821087811e8ba9247712fbac53985287dea85b49 and test a61ef06934a28258513746d2131ecce25281f83f unchanged.

Use historical and prefix paths from AXISYM-034. Use the existing AXISYM-037 store and import receipt under $HOME/.local/state/rpc-avalanche-physics/axisym-evidence/AXISYM-037-20261216T172442/; resolve exact store path from receipt. Verify with streaming SHA-256 and JSON (no unprotected NPZ load): receipt c7a92ce2af44d935566b4f23491a7c64c3a8c52f6f968c41777b9fb9e854e3cd; plan faddef0826bb23248ea4e934900c32c51ff3b2d58a8a8f7b09908f7df4dac6af; frame0 de6d4c6a209bd3a5b18c1a4f9cf4b5f27579d97e645aeafdc0a539df31b83032; payload0 093c40305e921e11bbccfc477b099c3004489b2cf840242a886dbccf2cd919c5; frame1 a936d827166b2e065be8d7249ea60253fc4372caa68536b2d291489c8251f6d2; payload1 450fac75ef9ed4f53f06e282a218ea8dbae3359c2542b9d1360b60c5d262f7d8. Anchor digest 82d8f381c8b514d7df20b9e6eb31747a9a4e1e045f747b869b565d8daaea4647. Exactly two contiguous frames, 35/35.5 ns, 4115/4177 cumulative steps, no terminal, lock free, no competing worker. Preserve every existing byte; no new import. New external JOB for logs/reports only.

All phases use the validated direct argv scope wrapper from AXISYM-037, with separate unique unused SCOPE and empty LOGS each time. Same verified cgroup memory.max=536870912 and memory.swap.max=0, 60s command timeout, single-thread env, low priority, MemAvailable >=1572864 KiB, PSI avg10 some <1.0%, full <0.1%, disk >=800 MiB, swap occupancy advisory. Wrapper checks in-scope gates and events before/after; driver checks at each interval. Record actual external snapshots before/after, no poll loops or repeat attempts. Stop if pressure, max/high/oom/oom_kill/oom_group_kill increment, missing required resource evidence, error or timeout. Preserve committed/terminal/orphan evidence. No global memory changes. Report actual resource observations.

## 1. Analyze the existing 35.5 ns state first

Run exactly one charge-only analysis with fresh REPORT="$JOB/charge-35p5.json" and phase analyze; no advancement or growth/field reconstruction.

```bash
systemd-run --user --scope --unit="$SCOPE" \
  -p MemoryAccounting=yes -p MemoryMax=512M -p MemorySwapMax=0 \
  nice -n 10 ionice -c 3 bash "$SCRIPT" "$SCOPE" "$LOGS" \
  analyze "$HISTORICAL" "$PREFIX" "$STORE" "$REPORT" \
  > "$LOGS/scope-stdout.txt" 2> "$LOGS/scope-stderr.txt"
```

Set absolute SCRIPT to checked-out fonte1996/software/run_axisymmetric_protected_phase.sh; all data/report paths absolute. Record outer exit. Require exit 0/status analyzed, exactly 72 unique rows from seed to 35.5 ns at half-ns cadence, seam once at 35 ns, preserved steps, correct suffix plan/record/payload hashes, horizon_complete=false, reference_collection_verified=false. Verify finite species, seven charge terms, monotone losses and suffix relative charge/moment/eventual residuals each <1e-10. No new warnings in this charge-only phase. Report scalar rows at 35 and 35.5 ns and delta, N/peak and Qe_remaining/Qe_accumulated where defined, common observed-endpoint fractions and collection status. Verify all existing artifact hashes/inventory unchanged.

## 2. Conditional five-interval advance

Only if analysis and resource checks pass and time budget permits. Known SciPy PCHIP overflow warning in interpolation derivative construction has also been recorded in AXISYM-016 and earlier regression tests. Pinned transport.csv contains positive subnormal ionization rates near zero field; reciprocal-slope overflow is a plausible explanation, not a proven diagnosis. Do not suppress warning or change table/interpolator. The prior 35.5 ns frame passed solver/checkpoint validation, but charge-only verification above is required before further integration. During new advance accept the known warning only if identical category, message and SciPy interpolation location as AXISYM-037 (SciPy 1.14.1 _cubic.py:313, overflow encountered in divide) and all numerical/resource checks pass. Preserve full stderr. Any new/different warning or failed check: stop at committed boundary evidence, no additional phase or retry; PARTIAL for review.

Use direct scope wrapper as above with fresh REPORT="$JOB/advance-38.json" and final arguments:
```bash
advance "$HISTORICAL" "$PREFIX" "$STORE" "$REPORT" 5
```
One invocation, 60s timeout, at most five segments, absolute targets 36, 36.5, 37, 37.5, 38 ns. Driver checks resource gate and validates/publishes each frame independently. Require exit 0/status paused/index=6/no reason, 7 contiguous committed frames 0–6, absolute endpoint 38 ns, strictly increasing cumulative step counts >4177 and <=20000, no terminal. Hash all records/payloads, verify old receipt/plan/frame0/frame1 and both original payloads unchanged. Stop after this batch even if time remains. Do not extrapolate resource envelope from first interval.

## 3. Conditional final read-only analysis

If batch and resource checks pass and time permits, analyze once more as in section 1 with fresh scope/logs and REPORT="$JOB/charge-38.json". Require 77 unique rows, original seam once, correct source/plan/record hashes, finite valid charge identities and residuals <1e-10 for all suffix states. Report scalar rows at 35, 35.5, 36, 36.5, 37, 37.5, 38 ns: populations, seven pC terms, cumulative loss components, residuals, collection criteria and observed-endpoint budget fractions. Include 35–38 ns absolute deltas and common endpoint fractions; compare to 0–35 ns without claiming causal recovery contribution. Ionic quantities remain conditional projections, not measured current. No growth reconstruction. Verify no store mutation during analysis. If skipped, explicitly state why and preserve all results.

## Publication

Report exact executed phases, actual source hashes, resource snapshots, cgroup limits/events, RSS/cgroup peak, wall times, warnings, checkpoint/receipt/analysis hashes and external paths. Keep raw artifacts outside Git. Target 3 min agent, review/stop by 5 min; do not start phase without enough time. No repeated imports/tests, source fixes or extra advance. Publish execution and exchange records and CONTINUATION Sequence 77, actual status owner CHATGPT, base exact fetched parent, packet/evidence links and actual offset-aware time. Shared checker previous/expected base/proposed tree; non-forced publication and remote verification; main/test unchanged. Stop.
