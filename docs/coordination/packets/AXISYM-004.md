# AXISYM-004: isolate axial and radial mesh sensitivity in collection

Owner CODEX. One objective: measure mesh sensitivity of the accepted synthetic 6 kV/cm collection trajectory at fixed 1 mm radius, 2.5 mm gap, neutral seed and transport. No solver changes, dependency installs, extra cases, previous case reruns, physical claims, or promotions. Radial-domain sensitivity is a separate later objective. Compare to the accepted AXISYM-003 online reference; do not compare near-zero final electron shape.

1. Confirm principal checkout ~/REPOSITORIES/rpc-avalanche-physics, clean state, upstream origin/develop, no competing writer. Fetch explicit develop/test/main without pruning or force, pin remote develop and read AGENTS, adapter and CONTINUATION from it. Require Sequence 10 READY AXISYM-004, descendant of 590c75dfc730a5e66d6fd68df653091483cd54ec; main 821087811e8ba9247712fbac53985287dea85b49, test a61ef06934a28258513746d2131ecce25281f83f. Fast-forward only. Verify exact solver, transport, analyzer and legacy focused test hashes against fonte1996/results/axisymmetric_charge/online_reference.json; the charge driver alone is refactored for parameterized case selection, verify committed source and new launcher/test hashes and record them. Existing Python/dependencies only. Inspect exact-source CI first; stop and report if failed.

2. Run once with single-thread environment and plugin autoload disabled:
```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 MPLBACKEND=Agg
python3 -B -m pytest -q -p no:cacheprovider fonte1996/tests/test_axisymmetric.py fonte1996/tests/test_axisymmetric_charge.py fonte1996/tests/test_axisymmetric_mesh_plan.py
```
If 16 tests pass, run one driver and one independent persisted-data analysis:
```bash
python3 -B fonte1996/software/run_axisymmetric_mesh_check.py --output "$OUTPUT"
python3 -B fonte1996/software/analyze_axisymmetric_charge.py --input "$OUTPUT" --output "$ANALYSIS"
```
OUTPUT is new absolute external directory under registered axisym-evidence; ANALYSIS is a new absolute external file. At least 200 MB free; finite 20,000 step budget per case, two cases only: 24x250 and 48x250, 85 ns, 2.5 ns saves, CFL .4, MUSCL, fixed physical setup. Preserve stdout/stderr, timing, manifests and raw histories outside Git. Target 3 min agent work, review/stop by 5 min; if still running preserve bounded durable job with exclusive lock, log and PID/start identity and publish RUNNING, never terminate a writer simply for timing. No extra cases or retries.

3. Verify both histories and SHA-256, exact case inventory, accepted horizons, source/input identity and all finite metrics. Require maximum normalized signed-charge, moment and eventual-count residuals <1e-10, final N/peak <1e-6 and Ca>0, report first saved qualifying time. Compare 24x125 accepted online reference -> 24x250 (axial) -> 48x250 (radial at fixed axial). Report Qe, Qtot, ratio, sampled peak N, anode/cathode/radial escapes, first collection time, and N, R_rms, centroid at 10, 25, 47.5 ns where N/peak>1e-6; absolute and relative differences for nonzero quantities, absolute for near-zero values. Report timings, steps, exact source and payload hashes, PCHIP warning, provenance. Use 1% relative endpoint sensitivity as a provisional diagnostic, not a mandatory pass criterion; if exceeded report which direction and metric, do not claim convergence. CFL .4 fixed, timestep changes coupled to mesh, only one refinement per direction, no formal convergence order or physical validation. Do not equate ideal planar weighting or projected eventual charge with dielectric RPC signals or ion waveforms.

4. Publish one timestamped exchange record and replacement CONTINUATION, Sequence 11, actual status and Owner CHATGPT (or RUNNING owner CODEX if durable job active), Base exact fetched head, packet/evidence links and actual offset-aware time. Validate shared checker with previous/expected base and proposed tree. Expected-parent push, verify changed paths (only report and handover), remote/local SHA, main/test unchanged. No source fixes or next READY from Codex. End common two-line footer, last line actual time. Stop.
