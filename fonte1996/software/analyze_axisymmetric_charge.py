"""Read and validate stored 2D charge trajectories; never run transport."""
import argparse
import json
from pathlib import Path
import numpy as np
from axisymmetric import Mesh
from axisymmetric_charge import planar_charge
from run_axisymmetric_smoke import digest


def analyze(root,output):
    root=Path(root).resolve(); output=Path(output).resolve()
    manifest_path=root/'manifest.json'
    manifest=json.loads(manifest_path.read_text())
    if manifest['schema_version']!=1 or manifest['weighting']!='ideal planar z/g':
        raise ValueError('Unsupported history format or weighting')
    planned=manifest['planned_cases']
    if len(manifest['cases'])>len(planned) or len({c['name'] for c in planned})!=len(planned):
        raise ValueError('Invalid case inventory')
    cases=[]
    for c,spec in zip(manifest['cases'],planned):
        if any(c.get(k)!=v for k,v in spec.items()):
            raise ValueError('Case differs from resolved plan')
        if c['status']=='completed' and not np.isclose(c['actual_s'],c['duration_ns']*1e-9,rtol=1e-12,atol=0.):
            raise ValueError('Completed case did not reach requested time')
        path=(root/c['file']).resolve()
        if not path.is_relative_to(root) or digest(path)!=c['sha256']:
            raise ValueError('Payload checksum/path mismatch')
        mesh=Mesh(c['nr'],c['nz'],manifest['outer_radius_m'],manifest['gap_m'])
        with np.load(path,allow_pickle=False) as d:
            np.testing.assert_array_equal(d['r_m'],mesh.r)
            np.testing.assert_array_equal(d['z_m'],mesh.z)
            times=d['times_s']; states=d['densities']; losses=d['losses_e']; signal=d['electron_signal_e']; side=d['radial_weighted_loss_e']
        n=len(times)
        if (n<1 or times[0]!=0 or not np.isfinite(times).all() or np.any(np.diff(times)<=0)
                or states.shape!=(n,3,mesh.nr,mesh.nz) or losses.shape!=(n,3) or signal.shape!=(n,) or side.shape!=(n,)
                or not np.isclose(times[-1],c['actual_s'],rtol=1e-12,atol=0.) or np.any(losses[0]!=0) or signal[0]!=0 or side[0]!=0
                or np.any(np.diff(losses,axis=0)<0) or np.any(np.diff(side)<0)):
            raise ValueError('Invalid persisted trajectory')
        rows=[]; initial=states[0]; initial_net=mesh.integral(initial[1]-initial[2]-initial[0])
        for t,y,loss,q,wside in zip(times,states,losses,signal,side):
            diag=planar_charge(mesh,initial,y,loss,q,wside)
            N=mesh.integral(y[0]); total=mesh.integral(y[1]); scale=max(total,1.)
            rows.append(dict(t_ns=float(t*1e9),N=N,Npositive=total,Nnegative=mesh.integral(y[2]),
                             R_rms_m=float(np.sqrt(mesh.integral(y[0]*mesh.r[:,None]**2)/N)) if N>0 else None,
                             z_centroid_m=mesh.integral(y[0]*mesh.z[None,:])/N if N>0 else None,
                             losses_e=loss.tolist(),radial_weighted_loss_e=float(wside),
                             relative_charge_residual=abs(mesh.integral(y[1]-y[2]-y[0])-initial_net-loss.sum())/scale,
                             relative_moment_residual=abs(diag['moment_residual_e'])/scale,
                             relative_eventual_residual=abs(diag['eventual_residual_e'])/scale,**diag))
        peak=max(r['N'] for r in rows)
        cases.append(dict(name=c['name'],status=c['status'],steps=c['steps'],integration_s=c['integration_s'],
                          sampled_peak_N=peak,final_to_sampled_peak=rows[-1]['N']/peak if peak>0 else None,
                          max_relative_charge_residual=max(r['relative_charge_residual'] for r in rows),
                          max_relative_moment_residual=max(r['relative_moment_residual'] for r in rows),
                          max_relative_eventual_residual=max(r['relative_eventual_residual'] for r in rows),
                          history=rows))
    complete=(len(cases)==len(manifest['planned_cases']) and all(c['status']=='completed' for c in cases))
    report=dict(schema_version=1,manifest_sha256=digest(manifest_path),analysis_source_sha256={name:digest(Path(__file__).with_name(name)) for name in ('analyze_axisymmetric_charge.py','axisymmetric_charge.py','axisymmetric.py','run_axisymmetric_smoke.py')},complete=complete,cases=cases)
    with output.open('x') as stream:
        json.dump(report,stream,indent=2,allow_nan=False); stream.write('\n')
    for c in cases:
        print(json.dumps({k:v for k,v in c.items() if k!='history'}|{'final':c['history'][-1]},allow_nan=False))
    return int(not complete)


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--input',required=True,type=Path); p.add_argument('--output',required=True,type=Path)
    a=p.parse_args(); return analyze(a.input,a.output)

if __name__=='__main__':
    raise SystemExit(main())
