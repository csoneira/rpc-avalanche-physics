# AXISYM-002: independently verify reduced artificial diffusion

Owner CODEX. One objective: verify the limited MUSCL transport implementation on manzanita and reproduce the four matched 2 ns numerical checks. No science beyond these tests, no source changes, dependencies, new cases, reruns of AXISYM-001, or branch promotion. Online evidence: fonte1996/docs/AXISYMMETRIC_TRANSPORT.md and fonte1996/results/axisymmetric_muscl/online_manifest.json.

1. In principal checkout ~/REPOSITORIES/rpc-avalanche-physics, confirm origin, clean tracked/untracked/ignored state, upstream origin/develop and no competing writer. Fetch explicit develop/test/main without pruning or force. Pin exact fetched develop head; read AGENTS, adapter and root CONTINUATION from it; require Sequence 6 READY, AXISYM-002, ancestor de043fe7db686794426bb0fc70530697e9087bd8; main 821087811e8ba9247712fbac53985287dea85b49, test a61ef06934a28258513746d2131ecce25281f83f. Fast-forward develop only, stop on conflict. Verify source/transport hashes against online manifest; use existing Python 3.10+ and installed dependencies, no installs.
2. Run once with single-thread environment and disabled plugin autoload:
```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 MPLBACKEND=Agg
python3 -B -m pytest -q -p no:cacheprovider fonte1996/tests/test_axisymmetric.py
```
If nine tests pass, execute exactly one committed driver:
```bash
python3 -B fonte1996/software/run_axisymmetric_transport_check.py --output "$OUTPUT"
```
OUTPUT is an absolute, new path outside repo under the registered axisym-evidence directory, with >=100 MB free. Four fixed 2 ns cases: 40x250 and 80x500, each upwind and MUSCL. Finite step budgets. Retain stdout/stderr, timing, manifest and raw NPZ outside Git, including any incomplete evidence. Never interrupt a writer merely to satisfy the agent-work target. No extra cases or retries. If necessary use a bounded single durable job with exclusive lock, log and PID/start identity; publish RUNNING and wait for user-requested check, never launch a second job.
3. Compare four actual results with committed online manifest: completion, exact cases and schemes, N relative agreement <=1e-6, radius, centroid and sigma_z <=1e-5 relative, charge residual <1e-10. Verify payload checksums, source/input hashes, and report actual steps, integration time, wall time, per-step cost, N, radius, centroid, width, losses, residual and evidence path. Require smaller sigma_z with MUSCL on both meshes and refinement change relative to coarse <3% for MUSCL. Record failures and inherited PCHIP warning; no criterion weakening. No physical validation claim, no long trajectory speed inference. Python 3.10 legacy workflow test remains outside this focused packet.
4. Publish one timestamped exchange record in docs/research_log plus replacement CONTINUATION, Sequence 7, actual status and Owner CHATGPT (or RUNNING owner CODEX if durable job active), Base exact fetched head, packet/evidence links and actual offset-aware time. Validate shared checker with previous/expected base and proposed tree. Expected-parent push, verify changed paths (only report and handover), remote/local SHA, main/test unchanged. No source fixes or next READY from Codex. End common two-line footer, last line actual UTC completion timestamp. Stop.
