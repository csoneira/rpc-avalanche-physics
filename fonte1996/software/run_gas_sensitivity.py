"""Resolve matched nominal-gain experiments, advance physics, persist primitive results."""
import argparse
import platform
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import scipy
import fonte_sim_fft as solver
import gas_law
from workflow import ROOT,plan,sha256,write_json
from run_proposal_fft import GAS


def execute(point, folder):
    p,c=point['physical'],point['computational']
    nominal=gas_law.log_ratio(p['matched_reference_field_V_m'],solver.E0,4,-1)
    a0=np.log(solver.G0)/solver.D*np.exp(nominal)
    gain=float(np.exp(a0*solver.D))
    law={k:p[k] for k in ('q','r')}
    result=solver.simulate(n=c['n'],duration=c['duration_ns'],photo=p['photo'],space=p['space'],gain=gain,cfl=c['cfl'],Mval=p['M'],law=law)
    E=float(result['Eapp']); raw=Path('raw')/point['point_id']/'result.npz'
    (folder/raw).parent.mkdir(parents=True,exist_ok=False)
    solver.save(result,folder/raw)
    return point | {'gas':GAS,'law':law,'E_V_m':E,'alpha0_per_m':float(a0),'gain':gain,'slope_m_V':float(gas_law.slope(E,solver.E0,**law)), 'status':result['status'],'last_ns':float(result['t'][-1]),'steps':int(result['steps']),'raw':str(raw),'sha256':sha256(folder/raw)}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('proposal',type=Path);p.add_argument('--run-id',required=True);p.add_argument('--workers',type=int,default=1);p.add_argument('--plan',action='store_true');a=p.parse_args()
    m=plan(a.proposal)
    if a.plan:
        import json
        print(json.dumps(m,indent=2));return
    if Path(a.run_id).name!=a.run_id or a.run_id in ('.','..'):p.error('Invalid run ID')
    folder=ROOT/'results'/m['proposal_id']/a.run_id;folder.mkdir(parents=True,exist_ok=False)
    m |= {'run_id':a.run_id,'state':'running','executions':[],'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'source_sha256':{Path(x).name:sha256(x) for x in [__file__,solver.__file__,gas_law.__file__]}}
    write_json(folder/'run_manifest.json',m)
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        futures=[pool.submit(execute,pt,folder) for pt in m['points']]
        for pt,f in zip(m['points'],futures):
            try:r=f.result()
            except Exception as exc:r=pt|{'status':'failed','error':repr(exc)}
            m['executions'].append(r);write_json(folder/'run_manifest.json',m);print(pt['point_id'],r['status'],flush=True)
    m['state']='completed' if all(r['status']=='completed' for r in m['executions']) else 'incomplete';write_json(folder/'run_manifest.json',m)
    if m['state']!='completed':raise SystemExit(2)

if __name__=='__main__':main()
