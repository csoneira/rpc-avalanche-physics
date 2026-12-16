"""Persist bounded synthetic trajectories and accepted-stage signal integrals."""
import argparse
import json
from pathlib import Path
import platform
import time
import numpy as np
import scipy
from axisymmetric import Mesh, Avalanche, neutral_seed
from modern_transport import TransportTable
from run_axisymmetric_smoke import digest, ROOT, TABLE

# A time-step pair and one finite-gap collection control.
CASES = (
    dict(name='growth_cfl04',nr=32,nz=200,Eapp_V_m=750000.,cfl=.4,duration_ns=10.,save_ns=2.),
    dict(name='growth_cfl02',nr=32,nz=200,Eapp_V_m=750000.,cfl=.2,duration_ns=10.,save_ns=2.),
    dict(name='collection',nr=24,nz=125,Eapp_V_m=600000.,cfl=.4,duration_ns=85.,save_ns=2.5),
)


def main(cases=CASES, entrypoint=Path(__file__).name, *, outer_radius_m=.001, gap_m=.0025):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    out=args.output.resolve()
    if out.is_relative_to(ROOT.parent):
        parser.error('Output must be outside repository')
    out.mkdir(parents=True,exist_ok=False)
    table=TransportTable(np.loadtxt(TABLE/'transport.csv',delimiter=',',skiprows=1),
                         json.loads((TABLE/'transport.json').read_text()))
    manifest=dict(schema_version=1,data_kind='synthetic_test',weighting='ideal planar z/g',
                  diffusion='isotropic D_T=D_L',advection='muscl',space=True,
                  python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
                  gap_m=gap_m,outer_radius_m=outer_radius_m,seed_N=100.,seed_z_m=.0002,
                  seed_sigma_r_m=.00005,seed_sigma_z_m=.00005,max_steps=20000,
                  transport_sha256={f:digest(TABLE/f) for f in ('transport.csv','transport.json')},
                  source_sha256={f:digest(ROOT/'software'/f) for f in
                      ('axisymmetric.py','modern_transport.py','run_axisymmetric_smoke.py','run_axisymmetric_charge_check.py',entrypoint)},
                  planned_cases=list(cases),cases=[])
    def save():
        tmp=out/'manifest.tmp'; tmp.write_text(json.dumps(manifest,indent=2,allow_nan=False)+'\n')
        tmp.replace(out/'manifest.json')
    save()
    for spec in cases:
        m=Mesh(spec['nr'],spec['nz'],manifest['outer_radius_m'],manifest['gap_m'])
        sim=Avalanche(m,table,spec['Eapp_V_m'],cfl=spec['cfl'],advection='muscl')
        y=neutral_seed(m,manifest['seed_N'],manifest['seed_z_m'],manifest['seed_sigma_r_m'],manifest['seed_sigma_z_m'])
        times=[0.]; states=[y.copy()]; losses=[np.zeros(3)]; signals=[0.]; side=[0.]
        steps=0; status='completed'; start=time.perf_counter()
        for target in np.linspace(spec['save_ns'],spec['duration_ns'],round(spec['duration_ns']/spec['save_ns']))*1e-9:
            if steps>=manifest['max_steps']:
                status='stopped: case step budget'; break
            result=sim.advance(y,float(target-times[-1]),max_steps=manifest['max_steps']-steps,track_charge=True)
            status=result['status']; steps+=result['steps']; y=result['state']
            if result['time_s']>0:
                times.append(times[-1]+result['time_s']); states.append(y.copy())
                losses.append(losses[-1]+result['losses_e']); signals.append(signals[-1]+result['electron_signal_e'])
                side.append(side[-1]+result['radial_weighted_loss_e'])
            if status!='completed': break
        runtime=time.perf_counter()-start
        file=spec['name']+'.npz'
        np.savez_compressed(out/file,r_m=m.r,z_m=m.z,times_s=times,densities=states,losses_e=losses,
                            electron_signal_e=signals,radial_weighted_loss_e=side)
        case=dict(**spec,file=file,sha256=digest(out/file),status=status,steps=steps,
                  integration_s=runtime,actual_s=times[-1])
        manifest['cases'].append(case); save(); print(json.dumps(case,allow_nan=False),flush=True)
    return int(any(c['status']!='completed' for c in manifest['cases']))

if __name__=='__main__':
    raise SystemExit(main())
