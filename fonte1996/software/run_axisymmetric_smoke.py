"""Bounded synthetic 2D simulation driver; persists data, never fits or plots."""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import time
import numpy as np
import scipy
from axisymmetric import Mesh, Avalanche, neutral_seed
from modern_transport import TransportTable

ROOT = Path(__file__).resolve().parents[1]
TABLE = ROOT/'research/archive_sources/paired_electrode_scan/paired_electrodes'
# Baseline three-mesh smoke cases; original donor-cell control.
CASES = ((50, 375, 'upwind', 2e-9, 2e-9),
         (100, 375, 'upwind', 2e-9, 2e-9),
         (200, 750, 'upwind', 2e-9, 2e-9))


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda: f.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()


def main(cases=CASES, entrypoint=Path(__file__).name):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', type=Path, required=True, help='new external result directory')
    args = p.parse_args()
    out = args.output.resolve()
    if out.is_relative_to(ROOT.parent):
        p.error('Output must be outside repository')
    out.mkdir(parents=True, exist_ok=False)
    table = TransportTable(np.loadtxt(TABLE/'transport.csv', delimiter=',', skiprows=1),
                           json.loads((TABLE/'transport.json').read_text()))
    manifest = dict(schema_version=1, data_kind='synthetic_test', diffusion='isotropic D_T=D_L',
                    python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                    transport_sha256={f: digest(TABLE/f) for f in ('transport.csv', 'transport.json')},
                    source_sha256={f: digest(ROOT/'software'/f) for f in
                        ('axisymmetric.py', 'run_axisymmetric_smoke.py', 'modern_transport.py', entrypoint)},
                    Eapp_V_m=750000., gap_m=.0025, outer_radius_m=.001,
                    seed_N=100., seed_z_m=.0002, seed_sigma_r_m=.00005, seed_sigma_z_m=.00005,
                    cfl=.4, space=True, cases=[])
    def save_manifest():
        tmp = out/'manifest.tmp'
        tmp.write_text(json.dumps(manifest, indent=2, allow_nan=False)+'\n')
        tmp.replace(out/'manifest.json')
    save_manifest()
    for i, (nr,nz,scheme,duration,interval) in enumerate(cases):
        mesh = Mesh(nr,nz,manifest['outer_radius_m'],manifest['gap_m'])
        start = time.perf_counter()
        sim = Avalanche(mesh, table, manifest['Eapp_V_m'], cfl=manifest['cfl'], advection=scheme)
        setup_s = time.perf_counter()-start
        y = neutral_seed(mesh,manifest['seed_N'],manifest['seed_z_m'],
                         manifest['seed_sigma_r_m'],manifest['seed_sigma_z_m'])
        times, states, losses = [0.], [y.copy()], [np.zeros(3)]
        steps, t, status, residual = 0, 0., 'completed', 0.
        start = time.perf_counter()
        for target in np.linspace(interval,duration,round(duration/interval)):
            result = sim.advance(y, float(target-t), max_steps=20000-steps)
            t += result['time_s']; steps += result['steps']; y = result['state']
            times.append(t); states.append(y.copy()); losses.append(losses[-1]+result['losses_e'])
            residual = mesh.integral(y[1]-y[2]-y[0])-losses[-1].sum()
            status = result['status']
            if status != 'completed' or steps >= 20000:
                if status == 'completed' and t < duration:
                    status = 'stopped: case step budget'
                break
        runtime = time.perf_counter()-start
        file = f'case_{i:02d}.npz'
        np.savez_compressed(out/file, r_m=mesh.r, z_m=mesh.z, times_s=times,
                            densities=np.asarray(states), losses_e=losses)
        N = mesh.integral(y[0]); total = mesh.integral(y[1])
        case = dict(file=file,sha256=digest(out/file),nr=nr,nz=nz,advection=scheme,duration_s=duration,
                    save_interval_s=interval,actual_s=t,steps=steps,status=status,
                    setup_s=setup_s,integration_s=runtime,ms_per_step=1000*runtime/max(steps,1),
                    N=N,R_rms_m=result['R_rms_m'] if N>0 else None,
                    z_centroid_m=result['z_centroid_m'] if N>0 else None,
                    sigma_z_m=float(np.sqrt(mesh.integral(y[0]*(mesh.z[None,:]-result['z_centroid_m'])**2)/N)) if N>0 else None,
                    losses_e=losses[-1].tolist(),charge_residual_e=residual,
                    relative_charge_residual=abs(residual)/max(total,1))
        manifest['cases'].append(case)
        save_manifest()
        print(json.dumps(case, allow_nan=False),flush=True)
    return int(any(c['status']!='completed' for c in manifest['cases']))

if __name__ == '__main__':
    raise SystemExit(main())
