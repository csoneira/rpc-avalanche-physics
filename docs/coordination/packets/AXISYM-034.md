# AXISYM-034: first protected scientific continuation interval

Owner CODEX. One new save interval, 35–35.5 ns, only; conditional separate charge-only analysis of its committed result. Review [import evidence](../../research_log/2026-12-16_16-16-40_codex_axisym_033_import.md) and [AXISYM-033](AXISYM-033.md). No repeated import, second advance, automatic retry, parameter change, refit, growth/field reconstruction in analysis, regression suite, CI dispatch, host configuration, privilege escalation or promotion. Stop on any failure and retain evidence. The 65 ns plan is not authorization to complete it.

## 1. Preconditions

Require remote Sequence 69 READY AXISYM-034, descendant of 326b2fbf146198c496abcb812d24dd9e373593ca; clean principal checkout, non-forced fast-forward, no competing worker or evidence lock. Verify accepted numerical candidate 51a5be9f1367e2630f169100c7e47a221b17c68b and unchanged numerical sources/tests/dependencies/reference evidence; reuse hosted acceptance (93 tests), local-first policy, no new CI. Main 821087811e8ba9247712fbac53985287dea85b49 and test a61ef06934a28258513746d2131ecce25281f83f unchanged.

Read-only preflight: same gates as AXISYM-033, actual MemAvailable >=2097152 KiB, SwapFree >=262144 KiB if swap enabled, evidence disk >=800 MiB, stable host/no scientific worker, record boot ID, memory PSI, available kernel OOM evidence without sudo. Require dedicated user cgroup v2 scope, actual memory.max=536870912 and memory.swap.max=0, no global settings changes. Single-thread environment and reduced priority. If any gate fails, BLOCKED before numerical imports. Do not retry or lower cap. Import peak 76,824 KiB RSS and 150,241,280 bytes cgroup peak is not a measured solver envelope.

Use original inputs:
- HISTORICAL = $HOME/.local/state/rpc-avalanche-physics/axisym-evidence/AXISYM-016-20261216T091046/output
- PREFIX = $HOME/.local/state/rpc-avalanche-physics/axisym-evidence/AXISYM-021-20261216T120803/result.json
- IMPORT = $HOME/.local/state/rpc-avalanche-physics/axisym-evidence/AXISYM-033-20261216T161257

Verify immutable import receipt (receipt.json, SHA256 5eb39185fc19f709518793e50cc071b1b8d0d36e2f1c7733bd5bc8744349dac4); use its exact external store path contained within IMPORT, not a new store. Verify plan a19cf2e95f5162072be64c7f744a78cdb280006925846edcb81aa588cd12bb8b, frame-000000.json 182cc4d23af3d75784b9ac0c5742f2c605a36b119bdef5e686e1fbf847fa2161 and matching payload 093c40305e921e11bbccfc477b099c3004489b2cf840242a886dbccf2cd919c5. Require exactly one committed frame at 35 ns, 4115 cumulative steps, no terminal record, unchanged plan, original seed and cumulative losses/charge. Verify hashes using streaming SHA256 and JSON, not unprotected NPZ loads. Preserve import receipt/anchor and original inputs; only append frame 1 in the existing store. Create fresh external job directory for this packet, distinct from IMPORT; save all command lines, stdout/stderr, timing, resource logs and fresh reports there.

## 2. One advance

Reuse the successful AXISYM-033 scope wrapper verbatim except unique unit/job name and these changes: STORE is the verified existing store, REPORT is new JOB/advance.json, phase advance, segments 1, same 60 s timeout; write advance-specific logs. Require the exact scope verification before starting Python. Command inside scope:

```bash
/usr/bin/time -v -o "$JOB/advance-time.txt" timeout 60s python3 -B \
  fonte1996/software/run_axisymmetric_checkpoint_collection.py \
  --phase advance --historical "$HISTORICAL" --prefix "$PREFIX" \
  --store "$STORE" --report "$JOB/advance.json" --segments 1
```

As in AXISYM-033, export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg; systemd-run --user --scope with MemoryAccounting=yes MemoryMax=512M MemorySwapMax=0, nice -n 10 ionice -c 3. Record actual cgroup identity, cgroup.procs, limits, before/after memory.events and memory.peak if available; peak RSS and wall time, exit code. Record host memory/pressure immediately after invocation. Never launch another advance. Do not replace plan, anchor or payload. On failure/timeout/cap event/pressure/invalid status stop, preserve any committed or terminal evidence, report PARTIAL or BLOCKED. No retry.

Require exit 0, report status paused (planned bounded pause), phase advance, index=1, no reason, exactly two contiguous committed records, no terminal, frame 1 absolute time within 1e-18 s of 35.5 ns, cumulative steps strictly >4115 and <=20000. Verify record and payload digests, receipt/plan/frame0/payload0 unchanged. This establishes one numerical continuation interval, not full collection.

## 3. Conditional read-only analysis

Only if advance passed every check, no max/high/oom/oom_kill/oom_group_kill event increment or missing required resource evidence, actual post-advance host gates pass, and time budget permits: launch exactly one separate charge-only analysis in a fresh dedicated scope with the same cap, zero swap, low priority, threads, resource checks and separate logs. No growth reconstruction. Use same verified inputs/store, new JOB/charge.json, phase analyze, segments 0, timeout 60s, /usr/bin/time -v. Record before/after memory events and peak RSS/cgroup peak independently. Verify analysis leaves checkpoint inventory and all hashes unchanged. If not authorized by these conditions, skip analysis and report why; no extra scientific work. Do not use another advance to obtain charge diagnostics.

Require analysis exit 0/status analyzed, horizon_complete=false, reference_collection_verified=false, 72 unique scalar states 0–35.5 ns, 35 ns seam once, original cumulative steps retained, seven charge terms/species counts/losses at 35 and 35.5 ns, and three relative residuals <1e-10. Report absolute changes and original-seed cumulative values, sampled peak and remaining-electron ratios; projected ionic charges conditional, not actual ionic current, and temporal changes not causal attribution. If analysis cannot complete, retain successful frame and report partial with reason.

## 4. Report and handover

Record actual resource observations, cgroup limits/events/peak, process RSS, wall times, accepted-step increment, hashes, full external paths, warnings, pre/post integrity, and scalar values if analysis performed. No memory envelope extrapolation to full 65 ns. No new scientific run or tests. Target 3 min agent, review/stop by 5 min; each process limited to 60 s, do not kill another writer. No background job. Publish timestamped execution report and CONTINUATION Sequence 70, actual status owner CHATGPT, base exact fetched parent, packet/evidence links, actual offset-aware time. Include separate exchange record per repository rules if required. Validate shared checker with previous handover and proposed tree, non-forced expected-parent publication, verify remote SHA, main/test unchanged. No source fixes or new READY from Codex. Stop.
