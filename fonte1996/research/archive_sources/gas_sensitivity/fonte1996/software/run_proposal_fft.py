"""Simulation entry point. Never calls analysis."""
import argparse
import platform
from pathlib import Path
import numpy as np
import scipy
import fonte_sim_fft as solver
from workflow import ROOT, plan, sha256, write_json

GAS = dict(gap_m=solver.D, radius_m=solver.R, sigma_m=solver.SIGMA, x0_m=solver.X0,
           ne0=solver.NE0, vmax_m_s=solver.VMAX, ev_V_m=solver.EV,
           reference_E_V_m=solver.E0, reference_gain=solver.G0,
           townsend_C_V_m=solver.C, photon_lambda_m=solver.LAMBDA)

def run_point(point, directory):
    p, c = point['physical'], point['computational']
    E = p['E_V_m']
    if not (0 < E < 2e6 and 0 <= p['M'] <= 1 and p['photo'] in ('signed', 'symmetric')
            and type(p['space']) is bool and type(c['n']) is int and c['n'] >= 3
            and c['duration_ns'] > 0 and 0 < c['cfl'] <= .5):
        raise ValueError('Invalid experimental input')
    a0 = np.log(solver.G0)/solver.D * np.exp(solver.C*(1/solver.E0-1/E))
    gain = solver.G0 if E == solver.E0 else float(np.exp(a0*solver.D))
    if not np.isfinite(gain) or gain <= 1:
        raise ValueError('Gain outside numerical domain')
    r = solver.simulate(n=c['n'], duration=c['duration_ns'], photo=p['photo'],
                        space=p['space'], gain=gain, cfl=c['cfl'], Mval=p['M'])
    if not np.isclose(r['Eapp'], E, rtol=1e-12):
        raise RuntimeError('Applied field round trip failed')
    directory.mkdir(parents=True, exist_ok=False)
    raw = directory/'result.npz'
    solver.save(r, raw)
    return point | {'gas': GAS, 'status': r['status'], 'last_ns': float(r['t'][-1]),
                    'steps': int(r['steps']), 'sha256': sha256(raw),
                    'raw': str(Path('raw')/point['point_id']/'result.npz')}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('proposal', type=Path); ap.add_argument('--run-id'); ap.add_argument('--plan', action='store_true')
    ap.add_argument('--point', action='append', help='Select resolved point ID(s)')
    args = ap.parse_args(); manifest = plan(args.proposal)
    if args.plan:
        import json
        print(json.dumps(manifest, indent=2)); return
    if not args.run_id or Path(args.run_id).name != args.run_id or args.run_id in ('.','..'):
        ap.error('Supply a unique single-component --run-id')
    points = manifest['points']
    if args.point:
        if not set(args.point) <= {p['point_id'] for p in points}: ap.error('Unknown point')
        points = [p for p in points if p['point_id'] in args.point]
    folder = ROOT/'results'/manifest['proposal_id']/args.run_id
    folder.mkdir(parents=True, exist_ok=False)
    manifest |= {'run_id': args.run_id, 'selected_points': [p['point_id'] for p in points],
                 'solver_backend': 'fft_toeplitz_hankel', 'solver_sha256': sha256(Path(solver.__file__)), 'python': platform.python_version(),
                 'numpy': np.__version__, 'scipy': scipy.__version__, 'executions': [], 'state': 'running'}
    write_json(folder/'run_manifest.json', manifest)
    for point in points:
        try:
            record = run_point(point, folder/'raw'/point['point_id'])
        except Exception as exc:
            record = point | {'status': 'failed', 'error': repr(exc)}
        manifest['executions'].append(record)
        write_json(folder/'run_manifest.json', manifest)
        print(point['point_id'], record['status'], flush=True)
    manifest['state'] = 'completed' if all(r['status']=='completed' for r in manifest['executions']) else 'incomplete'
    write_json(folder/'run_manifest.json', manifest)
    if manifest['state'] != 'completed': raise SystemExit(2)

if __name__ == '__main__': main()
