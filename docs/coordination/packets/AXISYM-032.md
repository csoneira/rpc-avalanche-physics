# AXISYM-032: protected historical import only

Owner CODEX. Verify whether the original AXISYM-016 35 ns endpoint can be imported and its scalar seam verified under independent OS resource protection. **Zero integration steps authorized.** No new regression suite on local host, scientific advance, Poisson reconstruction, retry, dependency change, global host configuration change, privilege escalation, release or promotion. If any gate fails, publish BLOCKED or PARTIAL, preserve evidence and stop. A successful import does not authorize advancement.

## 1. Read-only preflight

AXISYM-031 stopped before any numerical import or scope creation: [blocked report](../../research_log/2026-12-16_14-57-06_codex_axisym_031_blocked.md). Last measured MemAvailable 2,477,608 kB, SwapFree 19,676 kB. This packet permits one fresh resource observation and, only if all original gates now pass, the first actual protected import attempt. Do not execute merely to reproduce the known blocked state: user should first confirm recovered headroom via free -h or /proc/meminfo. No assumption that resources have recovered. No automatic polling, repeated preflight or retry. Low swap occupancy alone is not evidence of active paging; the gate remains binding. Do not use swapoff, drop_caches, terminate applications, change host settings or force a reboot.

Fetch explicit develop/test/main without pruning or force, verify principal checkout clean/upstream and no competing scientific worker or held evidence lock. Require Sequence 65 READY AXISYM-032, descendant of 01772a9a186ff2cd70a3be7a9027832db5181eec. Adopt local-first policy from docs/coordination/DEVELOPMENT.md. Reuse accepted exact numerical candidate 51a5be9f1367e2630f169100c7e47a221b17c68b, hosted push 49786869031 and PR 49786881966 (93 tests passed). Verify all changes since that candidate are only coordination documentation or the previously approved CI trigger policy; require unchanged numerical source, tests, dependencies and reference evidence. Do not require a new automatic develop CI run, dispatch hosted CI, or repeat local regressions. A skipped CI job is not additional acceptance evidence. Main 821087811e8ba9247712fbac53985287dea85b49 and test a61ef06934a28258513746d2131ecce25281f83f unchanged. Fast-forward only. Record actual boot ID, available RAM, swap, disk and current pressure, relevant available kernel logs without sudo. If host unstable or MemAvailable <2 GiB, free swap <256 MiB with swap enabled, or disk <800 MiB, BLOCKED before scientific imports or NPZ reads. Do not close applications, kill processes or change global settings. Record available historical environment metadata without importing numerical packages outside the protected scope; the loader compares exact Python, NumPy and SciPy versions with the pinned manifest inside the protected process. Do not substitute assumed version numbers. Do not install packages.

Only use existing user-delegated cgroup-v2 functionality, without privilege escalation. Require a dedicated transient scope containing only this job and its children, finite memory.max <=536870912 bytes and memory.swap.max=0; verify actual cgroup files, not just requested properties. If unavailable, BLOCKED; do not substitute a virtual-memory ulimit or unbounded execution. No deliberate memory stress test. Record scope identity and memory.events before/after, memory.peak if available, peak RSS via /usr/bin/time -v, exact command and exit status. Resource preflight does not certify high-gain advancement safety.

## 2. One bounded import

Use preserved paths from AXISYM-016 and AXISYM-021:
- HISTORICAL = $HOME/.local/state/rpc-avalanche-physics/axisym-evidence/AXISYM-016-20261216T091046/output
- PREFIX = $HOME/.local/state/rpc-avalanche-physics/axisym-evidence/AXISYM-021-20261216T120803/result.json

Create one fresh external job directory under registered axisym-evidence, with new STORE child (must not yet exist) and REPORT receipt.json (must not yet exist). Preserve original historical inputs read-only. Verify source hashes from checked-out files and record them; loader verifies pinned historical manifest, payload, physics source, transport, versions and seed inside protected process. Record job command, timestamp and all logs in job directory. Ensure no simultaneous writer to the selected store. Use single-thread environment before Python starts. A permitted user-scope invocation is the following (only if actual user scope support and host preflight are satisfactory; use fresh unique scope name and absolute paths). Set HISTORICAL, PREFIX, STORE, REPORT, JOB, SCOPE to those verified paths/name, and export them. Run from repository root.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
systemd-run --user --scope --unit="$SCOPE" \
  -p MemoryAccounting=yes -p MemoryMax=512M -p MemorySwapMax=0 \
  nice -n 10 ionice -c 3 bash -c '
    set -u
    cg=$(sed -n "s/^0:://p" /proc/self/cgroup)
    test -n "$cg" && test "$cg" != / || exit 20
    case "$cg" in *..*) exit 20;; esac
    dir="/sys/fs/cgroup$cg"
    test "$(basename "$dir")" = "$SCOPE.scope" || exit 20
    test "$(cat "$dir/memory.max")" = 536870912 || exit 20
    test "$(cat "$dir/memory.swap.max")" = 0 || exit 20
    cat "$dir/cgroup.procs" > "$JOB/cgroup-procs-before.txt" || exit 20
    cat "$dir/memory.events" > "$JOB/memory-events-before.txt" || exit 20
    printf "%s\n" "$cg" > "$JOB/cgroup.txt"
    cat "$dir/memory.max" "$dir/memory.swap.max" > "$JOB/cgroup-limits.txt" || exit 20
    /usr/bin/time -v -o "$JOB/time.txt" timeout 60s python3 -B \
      fonte1996/software/run_axisymmetric_checkpoint_collection.py \
      --phase import --historical "$HISTORICAL" --prefix "$PREFIX" \
      --store "$STORE" --report "$REPORT" --segments 0
    rc=$?
    cat "$dir/memory.events" > "$JOB/memory-events-after.txt"
    if test -r "$dir/memory.peak"; then
      cat "$dir/memory.peak" > "$JOB/memory-peak.txt"
    fi
    printf "%s\n" "$rc" > "$JOB/import-exit.txt"
    exit "$rc"
  ' > "$JOB/stdout.txt" 2> "$JOB/stderr.txt"
```

SCOPE is the unit base name without .scope (e.g. rpc-axisym032-<unique timestamp>), dedicated solely to this invocation. Verify before invocation that name is unused; do not reuse an existing scope. If systemd-run, nice, ionice, timeout, time, cgroup limits or guard unavailable, stop and report actual failure; no retry or cap relaxation. Do not launch any advance/analyze phase. Driver import uses zero segments and mesh-only object. 60 s execution limit for import, 3 min agent target, review/stop by 5 min; do not kill another writer. No separate loading of entire historical NPZ. If driver blocked after partial checkpoint publication, retain all files, no retry.

## 3. Verification and report

On success require exit 0, receipt status imported, exactly one frame-000000.json and its matching payload, no terminal record or other committed frame, verify receipt/plan/frame/payload SHA-256 and identity from JSON (stdlib streaming hash only, no unprotected NumPy load). Compare receipt historical_inputs and budget hash to AXISYM-021; historical manifest 91bda3672823ad70d673c6cab6073fc3d55dec2bd55be1cb1ba3f1d5c8bfe1ba, payload 69f48b8867ee1e9ed84f05ee813b34d753e7990562a114072319786d50af81b6, budget f34d93bb34b82a81b13ac0c47fee0cef35b2c3be2680863ffababc8e91a0313b. 71 historical frames, 4115 cumulative steps, anchor 35 ns, 61 absolute target times 35–65 ns, max_steps 20000, original mesh 48x500, radius .001 m, gap .0025 m. No step count reset. Compare receipt's N,Npositive,Nnegative, all seven pC terms and cumulative losses to exact pinned coarse 35 ns scalar row using driver tolerances (counts rtol 1e-12 atol 1e-10, charge rtol 1e-12 atol 1e-14 pC, losses rtol 1e-12 atol 0); report values and max discrepancies. Balance residuals <1e-10, collection_verified false. Verify original manifest/payload/prefix unchanged with streaming hashes only if resource headroom remains; otherwise explicitly report not rehashed outside the protected invocation. Report actual resource observations, source hashes, versions, cgroup limits, event increments (particularly oom/oom_kill/max), memory.peak if available and measured peak RSS, duration, exit and receipt; distinguish missing observations. If any memory.events max, oom, oom_kill increment, missing required resource evidence, or cap-pressure warning occurs, PARTIAL and no advance recommendation. If host pressure increases, do not launch another process; record observations and stop. No stress test is authorized. No claim of full collection or scientific restart equivalence yet. Record actual job paths and preserve all evidence outside Git.

Publish only timestamped exchange/result and replacement CONTINUATION Sequence 66, actual status owner CHATGPT, Base exact fetched head, packet/evidence links and actual offset-aware time. Validate shared checker with previous/expected base and proposed tree. Expected-parent push, verify changed paths (only report and handover), remote/local SHA, main/test unchanged. No source fixes or new READY from Codex. End common two-line footer, last line actual UTC time. Stop.
