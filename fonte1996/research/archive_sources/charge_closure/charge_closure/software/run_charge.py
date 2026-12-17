"""Run fixed experiments only, with original modern synthetic transport table."""
import numpy as np, json, hashlib, sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from modern_transport import TransportTable
from charge_sim import simulate
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def run(p):
    table=TransportTable(np.loadtxt(ROOT/'transport.csv',skiprows=1,delimiter=','),json.loads((ROOT/'transport.json').read_text()))
    kw=p['simulation']; r=simulate(table,**kw); raw=ROOT/'raw'/f"{p['id']}.npz"; np.savez_compressed(raw,**r)
    print(p['id'],str(r['status']),r['t_ns'][-1],r['peak_N'],flush=True)
    return p|{'raw':str(raw.relative_to(ROOT)),'sha256':sha(raw),'status':str(r['status']),'last_ns':float(r['t_ns'][-1]),'steps':int(r['steps'])}
if __name__=='__main__':
    points=[]
    for mesh in (150,300):
        for E in (750000,800000,850000):
            for d in (2.,2.5,3.,3.5,4.,6.):
                if mesh==300 and (E!=800000 or d not in (2.5,4.,6.)):continue
                kw=dict(gap_m=d/1000,radius_m=.0003,E_V_m=E,n=int(mesh*d),duration_ns=120.,seed_N=100,seed_center_m=.0004,seed_sigma_m=.00007,space=True,cfl=.4,save_ns=.25,advection='muscl',virtual_stop_m=.00405 if d==6 else None)
                points.append({'id':f'E{E}_d{d:g}_m{mesh}','simulation':kw})
    m={'proposal':'free_vs_anode_charge','data_kind':'synthetic_test','points':points,'executions':[],'input_sha256':{k:sha(ROOT/k) for k in ('transport.csv','transport.json','software/charge_sim.py','software/modern_transport.py','software/run_charge.py')}}
    with ProcessPoolExecutor(max_workers=4) as ex:
        for r in ex.map(run,points):
            m['executions'].append(r); (ROOT/'manifest.json').write_text(json.dumps(m,indent=2))
