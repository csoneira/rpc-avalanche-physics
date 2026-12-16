# AXISYM-016: extend observed population support and test frozen reduced laws

Owner CODEX. One objective: extend the original AXISYM-010 synthetic configuration from 25 to 35 ns, then test the four frozen reference full-window fits from AXISYM-015 on newly observed qualifying states, without refitting. The existing driver does not implement a restart contract, so this one authorized extended trajectory repeats the initial 25 ns once; compare that prefix with the preserved reference. Do not separately rerun the reference, change the gas, seed, field, domain, resolution or solver, perform other scientific cases, extrapolate transport, fit additional laws, promote or release. A half-coefficient state is a target of observation, not an expected or required outcome. Electrode collection may limit useful support; do not identify a population peak with intrinsic saturation.

1. Confirm principal checkout ~/REPOSITORIES/rpc-avalanche-physics, clean state, upstream origin/develop, no competing writer. Fetch explicit develop/test/main without pruning or force, pin remote develop; read AGENTS, adapter and CONTINUATION from it. Require Sequence 37 READY AXISYM-016, descendant of 891005ad4bd537aba1df42284bf793eb0439ac8c; main 821087811e8ba9247712fbac53985287dea85b49 and test a61ef06934a28258513746d2131ecce25281f83f. Fast-forward only. Inspect exact-source push/PR CI; stop if failed. Verify exact solver, transport, driver, charge/growth analyzer and input hashes against AXISYM-010/014 reports; reduced analyzer SHA-256 a76ad02e6b16bd4bd7cf9b00ea43582ab73ce61aba181e1745a3b286006e7f72. Record new launcher/test hashes. Existing Python/dependencies only. Verify original AXISYM-010 manifest, payload, charge and growth analysis hashes against its published result. Verify frozen fit result /home/csoneira/.local/state/rpc-avalanche-physics/axisym-evidence/AXISYM-015-20261216T084922/result.json SHA-256 f0f99ea353b5563fe102ed6185d2edd043fd8545368a4844179d3fc28604568a. Check data_kind, exact five input hashes, source identity and reference full-window fit counts; use its unrounded stored parameters. No regeneration if absent; report BLOCKED. Require >=500 MB available memory and >=500 MB free disk.

2. Run once with single-thread settings and plugin autoload disabled:
```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 MPLBACKEND=Agg
python3 -B -m pytest -q -p no:cacheprovider fonte1996/tests/test_axisymmetric.py fonte1996/tests/test_axisymmetric_charge.py fonte1996/tests/test_axisymmetric_mesh_plan.py fonte1996/tests/test_axisymmetric_domain_plan.py fonte1996/tests/test_axisymmetric_axial_plan.py fonte1996/tests/test_axisymmetric_temporal_plan.py fonte1996/tests/test_axisymmetric_sampling_plan.py fonte1996/tests/test_axisymmetric_growth.py fonte1996/tests/test_axisymmetric_gain_plan.py fonte1996/tests/test_axisymmetric_gain_radial_plan.py fonte1996/tests/test_axisymmetric_gain_axial_plan.py fonte1996/tests/test_axisymmetric_gain_temporal_plan.py fonte1996/tests/test_axisymmetric_gain_domain_plan.py fonte1996/tests/test_axisymmetric_reduced.py fonte1996/tests/test_axisymmetric_gain_extension_plan.py
```
If 37 tests pass, run one driver:
```bash
python3 -B fonte1996/software/run_axisymmetric_gain_extension.py --output "$OUTPUT"
```
OUTPUT is a new absolute external directory under registered axisym-evidence. One 48x500 mesh, dr=20.833333 um, dz=5 um, radius 1 mm, gap 2.5 mm, 900000 V/m, CFL .4, MUSCL, duration 35 ns, .5 ns saves, original 100-electron neutral seed at z=.2 mm, sigma_r=sigma_z=50 um, identical synthetic transport. Existing finite 20,000 accepted-step budget. Use single durable locked job from launch, PID/start identity, stdout/stderr/timing logs and exit-status record. Target 3 min agent work, review/stop by 5 min; if still running publish RUNNING owner CODEX with job identity; next Codex continue checks same job, never relaunches. Never terminate a writer merely for timing. No extra cases or retries. Preserve partial evidence and actual failure; on incomplete driver do not invoke completed-case analyzers or force completion.

3. After successful driver completion, run each existing analyzer exactly once:
```bash
python3 -B fonte1996/software/analyze_axisymmetric_charge.py --input "$OUTPUT" --output "$CHARGE_ANALYSIS"
python3 -B fonte1996/software/analyze_axisymmetric_growth.py --input "$OUTPUT" --output "$GROWTH_ANALYSIS"
```
Outputs new absolute external files. Verify 71 unique increasing times from 0 to 35 ns by .5 ns within 1e-9 ns absolute, exact case inventory, all provenance and finite values or explicit null ratios, population agreement between analyzers within 1e-12*max(sampled peak,1). Require four charge/moment/eventual/instantaneous residual maxima <1e-10, initial F=1 within 1e-12, no extrapolation. Compare exact saved coordinate arrays and initial densities to AXISYM-010 with allow_pickle=False. Report whether full first 51 saved states and integrated histories are exactly identical, and max absolute differences even if not. Require matching prefix times within 1e-9 ns absolute; max abs prefix N difference/reference peak <=1e-10, max abs prefix F difference <=1e-10, and max abs prefix Qe difference/reference endpoint abs Qe <=1e-10. If not, report PARTIAL, preserve results, no frozen-fit comparison presented as a verified extension. No requirement of complete electron collection or reaching F=.5.

4. Report N, F, alpha_reaction, alpha_population, I, A, L, P, dN/dt, L/(I-A), RMS radius, axial centroid and electron-weighted field (V/m) at 25,27.5,30,32.5,35 ns. Report whole-history field extrema, N sampled peak/time, min/max F on qualifying states, first sampled F<=.5 (if any), first sampled L/(I-A)>=.01 with positive net reaction, first sampled net reaction<=0, first sampled population nonincrease or dN/dt<=0 (report each separately, unavailable if absent), cumulative escapes and endpoint Qe, conditional eventual Qtot, Qe/Qtot and residuals. Null if undefined; no exact crossing, continuous peak or true equilibrium claim. Report steps, integration/driver/analyzer timings, hashes and warnings. New high-gain part has not undergone spatial/temporal/domain sensitivity checks.

5. Score frozen fits with the existing reduced analyzer's branch, predict and errors functions, no fit call. Use verified unrounded AXISYM-015 reference equal_time_fits['reference']['25.0'] parameters. Define initial contiguous increasing-N, reaction-dominated branch exactly as reduced.branch (N/extended sampled peak>1e-6, positive net, finite defined F and loss ratio, 0<=L/net<.01); if the initial sample fails the cutoff, report empty branch, no bridging or changing criteria. Report last branch sample and first excluded sample with reason, or no exclusion if branch covers full history. Holdout requires t>25 ns (t>25+1e-9) AND N>reference sampled peak; report number of new qualifying states, first/last N and time, min F, and whether half coefficient reached in this branch. Use all such states without extra selection. With no qualifying additional states, scores are null; no forced fit. Execute the following frozen scoring logic once, using absolute verified input paths and a new external JSON output, no overwrite:
```python
# Run with PYTHONPATH=fonte1996/software, after setting env REF_GROWTH,
# GROWTH_ANALYSIS, FROZEN_RESULT, SCORE_RESULT to the verified paths.
import os, json
from pathlib import Path
import numpy as np
from analyze_axisymmetric_reduced import INPUTS, MODELS, branch, predict, errors, digest
old, new, frozen = [Path(os.environ[k]).read_bytes() for k in
                    ('REF_GROWTH', 'GROWTH_ANALYSIS', 'FROZEN_RESULT')]
assert digest(old) == INPUTS['reference'][1]
assert digest(frozen) == 'f0f99ea353b5563fe102ed6185d2edd043fd8545368a4844179d3fc28604568a'
ref, ext, fit_result = map(json.loads, (old, new, frozen))
assert ext['data_kind'] == fit_result['data_kind'] == 'synthetic_test'
assert ext['case'] == 'growth_9kvcm_extended'
assert fit_result['input_sha256'] == {k:v[1] for k,v in INPUTS.items()}
q = branch(ext['history'])
t, n, y = q.T
keep = (t > 25.+1e-9) & (n > ref['sampled_peak_N'])
p = fit_result['equal_time_fits']['reference']['25.0']
pred = {m:predict(m,n[keep],p[m]['parameters']) for m in MODELS}
rows = [dict(t_ns=float(t[keep][i]),N=float(N),F=float(y[keep][i]),
             predicted={m:float(pred[m][i]) for m in MODELS})
        for i,N in enumerate(n[keep])]
result = dict(data_kind='synthetic_test', input_sha256={'reference':digest(old),
              'extension':digest(new),'frozen':digest(frozen)}, branch_points=len(q),
              rows=rows, scores={m:errors(pred[m],y[keep]) for m in MODELS})
output = Path(os.environ['SCORE_RESULT']).resolve()
assert not output.is_relative_to(Path.cwd().resolve())
with output.open('x') as stream:
    stream.write(json.dumps(result,indent=2,allow_nan=False)+'\n')
```
Report SHA-256, full holdout row table and RMSE/max abs/bias for each model, compare to AXISYM-015 heldout and full-window residual scales, and distinguish curve evaluations at observed N from a population/charge prediction. No extrapolation of numerical data; frozen model evaluation is out-of-training support. Report whether M3 remains the best of these laws by holdout RMSE; do not refit or interpret extrapolated N_half as a physical saturation scale. This is a same-trajectory extension, not independent predictive validation.

6. Publish one timestamped exchange record and replacement CONTINUATION, Sequence 38, actual status and Owner CHATGPT (or RUNNING owner CODEX if durable job active), Base exact fetched head, packet/evidence links and actual offset-aware time. If already RUNNING, advance sequence from actual remote handoff by one on completion. Validate shared checker with previous/expected base and proposed tree. Expected-parent push, verify changed paths (only report and handover), remote/local SHA, main/test unchanged. No source fixes or next READY from Codex. End common two-line footer, last line actual UTC time. Stop.
