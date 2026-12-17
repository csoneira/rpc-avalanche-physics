# AXISYM-022: C2 bounded reference collection extension

Owner CODEX. One objective: extend the original AXISYM-016 2.5 mm reference to 65 ns, verify its repeated 35 ns prefix, and establish whether the collected electronic signal and conditional ionic projections meet the predefined completion criteria. Read [charge-validation programme](../../reports/AXISYMMETRIC_CHARGE_VALIDATION_PLAN.md). No new reduced model, fit, extra trajectory, discretionary fix, dependency change, promotion or release. Ions stationary; no actual ionic waveform. The duration is a bounded observation horizon, not proof of collection.

1. Confirm principal checkout ~/REPOSITORIES/rpc-avalanche-physics clean upstream origin/develop, no competing writer. Fetch explicit develop/test/main without pruning or force, pin remote develop; read AGENTS, adapter and CONTINUATION. Require Sequence 51 READY AXISYM-022 descendant of 22083f1658f729a5729d3d78c34f467f7460dc82; main 821087811e8ba9247712fbac53985287dea85b49 and test a61ef06934a28258513746d2131ecce25281f83f. Fast-forward only. Inspect exact-source push/PR CI; stop if failed. Verify original solver, modern transport, smoke, charge/growth analyzer and planar charge helper against reviewed hashes. Current gap-configurable driver is 5527c0d518834166e9223592079dde1f6bfa0600162db0afd7c47ed5d7f29126; original AXISYM-016 driver identity is 84b09c89707013b9dd264dea5d54812d10ebe4384e4069b957b2bf589a7613a4 at historical commit bf579c4b21d00e61890c66620f04c355ec75df30; do not require new driver hash to equal historical. Verify preserved AXISYM-016 manifest/NPZ/charge/growth hashes per AXISYM-021 RAW/RUNS and C1 result hash f34d93bb34b82a81b13ac0c47fee0cef35b2c3be2680863ffababc8e91a0313b. Locate actual external paths AXISYM-016-20261216T091046 and AXISYM-021-20261216T120803. No raw regeneration except authorized repeated prefix as part of single longer run; no separate reference rerun. Record launcher/test hashes. Existing dependencies; >=800 MB available memory and >=800 MB free disk.

2. Run once with single-thread settings and plugin autoload disabled:
```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 MPLBACKEND=Agg
python3 -B -m pytest -q -p no:cacheprovider fonte1996/tests/test_axisymmetric.py fonte1996/tests/test_axisymmetric_charge.py fonte1996/tests/test_axisymmetric_mesh_plan.py fonte1996/tests/test_axisymmetric_domain_plan.py fonte1996/tests/test_axisymmetric_axial_plan.py fonte1996/tests/test_axisymmetric_temporal_plan.py fonte1996/tests/test_axisymmetric_sampling_plan.py fonte1996/tests/test_axisymmetric_growth.py fonte1996/tests/test_axisymmetric_gain_plan.py fonte1996/tests/test_axisymmetric_gain_radial_plan.py fonte1996/tests/test_axisymmetric_gain_axial_plan.py fonte1996/tests/test_axisymmetric_gain_temporal_plan.py fonte1996/tests/test_axisymmetric_gain_domain_plan.py fonte1996/tests/test_axisymmetric_reduced.py fonte1996/tests/test_axisymmetric_gain_extension_plan.py fonte1996/tests/test_axisymmetric_gain_extension_axial_plan.py fonte1996/tests/test_axisymmetric_anode.py fonte1996/tests/test_axisymmetric_gain_gap_plan.py fonte1996/tests/test_axisymmetric_geometry_law.py fonte1996/tests/test_axisymmetric_charge_budget.py fonte1996/tests/test_axisymmetric_gain_collection_plan.py
```
If 50 tests pass, run one driver:
```bash
python3 -B fonte1996/software/run_axisymmetric_gain_collection.py --output "$OUTPUT"
```
OUTPUT new absolute external directory under registered axisym-evidence. 48x500, radius 1 mm, gap 2.5 mm, Eapp 900000 V/m, CFL .4, MUSCL, original neutral 100 seed z=.2 mm, sigma_r=sigma_z=50 um, identical synthetic transport, 65 ns, .5 ns saves, existing 20,000 accepted-step budget. Single durable locked job from launch, PID/start ticks, logs, status and timing. Target 3 min agent work, review/stop by 5 min; if active publish RUNNING owner CODEX with job identity; next Codex continue checks same job, never relaunch. Never kill a writer merely for timing. No extra cases or retries. Stop honestly on support/step budget or any failure, preserve partial evidence, no forced completion or completed-case growth analysis of incomplete trajectory.

3. After successful driver completion, run each existing analyzer once:
```bash
python3 -B fonte1996/software/analyze_axisymmetric_charge.py --input "$OUTPUT" --output "$CHARGE_ANALYSIS"
python3 -B fonte1996/software/analyze_axisymmetric_growth.py --input "$OUTPUT" --output "$GROWTH_ANALYSIS"
```
Fresh external paths. Verify 131 unique increasing times 0–65 ns by .5 ns within 1e-9 ns absolute, exact case inventory, all provenance and finite values or explicit null ratios, population agreement between analyzers within 1e-12*max(sampled peak,1). Four charge/moment/eventual/instantaneous residual maxima <1e-10, initial F=1 within 1e-12, no extrapolation. Compare first 71 saved states and integrated histories with hash-verified AXISYM-016. Report exact coordinates, initial densities, time/density/loss/signal arrays and exact or maximum differences. Prefix criteria: max abs N discrepancy/ref sampled peak <=1e-10, max abs F discrepancy <=1e-10 where defined (null statuses must match), max abs Qe discrepancy/abs ref endpoint Qe <=1e-10, max abs Qtot discrepancy/abs ref endpoint Qtot <=1e-10, times within 1e-9 ns. If prefix not verified, PARTIAL and no verified extended-reference claim.

4. Derive species budget once from new saved NPZ via existing analyze_axisymmetric_charge_budget.components, without re-running Poisson or simulator. The existing series() is deliberately pinned to old 71-state inputs; do not alter it. Use this exact extraction core in a new external read-only helper (record helper SHA-256, full command, stdout/stderr and result hash; no tracked source change):
```python
# Run with PYTHONPATH=fonte1996/software, absolute OUTPUT, CHARGE_ANALYSIS, GROWTH_ANALYSIS, BUDGET_RESULT.
import json, sys
from pathlib import Path
import numpy as np
from axisymmetric import Mesh
from analyze_axisymmetric_charge_budget import components
from run_axisymmetric_smoke import digest
root, cp, gp, out = map(Path, sys.argv[1:])
root, out = root.resolve(), out.resolve()
from run_axisymmetric_smoke import ROOT
assert not out.is_relative_to(ROOT.parent)
mp = root/'manifest.json'
manifest = json.loads(mp.read_text())
c, = manifest['cases']
raw = (root/c['file']).resolve()
assert raw.is_relative_to(root) and digest(raw)==c['sha256']
assert c['status']=='completed'
m = Mesh(c['nr'],c['nz'],manifest['outer_radius_m'],manifest['gap_m'])
cr, gr = json.loads(cp.read_text()), json.loads(gp.read_text())
assert cr['complete'] and cr['manifest_sha256']==digest(mp)
assert gr['input_manifest_sha256']==digest(mp) and gr['payload_sha256']==digest(raw)
ch, = cr['cases']
rows=[]
with np.load(raw,allow_pickle=False) as data:
    y=data['densities']; ts=data['times_s']*1e9
    np.testing.assert_array_equal(data['r_m'],m.r)
    np.testing.assert_array_equal(data['z_m'],m.z)
    np.testing.assert_allclose(ts,np.arange(131)*.5,rtol=0,atol=1e-9)
    assert y.shape==(131,3,m.nr,m.nz)
    for i,t in enumerate(ts):
        q=components(m,y[0],y[i],data['losses_e'][i],data['electron_signal_e'][i],data['radial_weighted_loss_e'][i])
        a,b=ch['history'][i],gr['history'][i]
        np.testing.assert_allclose([a['t_ns'],b['t_ns']],t,rtol=0,atol=1e-9)
        np.testing.assert_allclose([m.integral(x) for x in y[i]],[a['N'],a['Npositive'],a['Nnegative']],rtol=1e-12,atol=1e-10)
        np.testing.assert_allclose([q['Qe_accumulated_pC'],q['Qtotal_projected_pC']],[a['Qe_C']*1e12,a['Qtotal_eventual_C']*1e12],rtol=1e-12,atol=1e-14)
        rows.append(dict(t_ns=float(t),N=a['N'],Npositive=a['Npositive'],Nnegative=a['Nnegative'],losses_e=a['losses_e'],F=b['F_reaction'],loss_over_net_reaction=b['loss_over_net_reaction'],**q))
result=dict(schema_version=1,data_kind='synthetic_test',input_sha256=dict(manifest=digest(mp),payload=digest(raw),charge=digest(cp),growth=digest(gp)),history=rows)
with out.open('x') as stream:
    stream.write(json.dumps(result,indent=2,allow_nan=False)+'\n')
```
Report exact source and payload hashes, verify 131 finite or explicit null rows, charge identity maxima and no modification of inputs. Use direct saved flux integrals, not quadrature of sparse instantaneous rates.

5. Completion test: for each saved time use global sampled peak of this 65 ns run; qualifying completion requires N/peak<=1e-6, nonzero cumulative anode escapes, accumulated Qe>0, 0<=Qe_remaining/abs(Qe)<=1e-5, valid balances. Record first sampled time satisfying all, whether all later samples satisfy, and endpoint changes of Qe/Qplus/Qminus/Qi/Qtot from first completion sample to 65 ns. Require endpoint and persistent suffix criterion and relative charge changes across suffix <=1e-5 for Qe and Qtot before calling effectively collected/stable within this horizon (if first completion at endpoint, state no observed post-completion stability interval; PARTIAL for stability). No interpolation of threshold crossings, no absolute exact-zero claim. If no qualifying sample or stability fails, PARTIAL, preserve results, no new run.

6. Report at t=25,30,32.5,35,40,45,50,55,60,65 ns and first qualifying completion sample if available: N,Nplus,Nminus,F,loss/net, all seven charge components pC, cumulative escapes all three walls, charge ratios, N/peak, remaining/accumulated, field extrema and centroid/RMS from saved analyses. Report sampled peak/time, first sampled loss/net>=.01 with positive net, dN/dt<=0, net<=0 and nonincrease N if any. Report full trajectory field extrema, normalized residual maxima, integration steps/timings and inherited warnings. End projected Qplus/Qminus/Qi remain conditional stationary-ion projections, not measured signals. Compute absolute changes and fractions of endpoint-minus-seed for 25,30,32.5,35 ns to 65 ns. For disjoint intervals 0–25,25–30,30–32.5,32.5–35,35–65 use common denominator Q(65)-Q(0), signed, null if near-zero denominator (1e-14 pC). AXISYM-021 disjoint report percentages were normalized to each interval's endpoint, not 35 ns; correct interpretation explicitly without modifying original. Recompute the coarse 35 ns disjoint shares from preserved C1 JSON with common 35 ns denominator; compare to the 65 ns fractions. Temporal increments are not causal rebound effect. No reduced-model charge predictions yet. C3 numerical refinement and C4 reduced dynamics remain separate tasks.

7. Publish timestamped exchange record and replacement CONTINUATION, Sequence 52 actual status and Owner CHATGPT (or RUNNING owner CODEX if durable job active), Base exact fetched head, packet/evidence links and actual offset-aware time. If already RUNNING, advance sequence from actual remote handoff. Validate shared checker with previous/expected base and proposed tree. Expected-parent push, verify changed paths (only report and handover), remote/local SHA, main/test unchanged. No source fixes or next READY from Codex. End common two-line footer, last line actual UTC time. Stop.
