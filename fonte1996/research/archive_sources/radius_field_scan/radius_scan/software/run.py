import json, hashlib, numpy as np
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor,as_completed
from charge_sim import simulate
from modern_transport import TransportTable
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(p):
 t=TransportTable(np.loadtxt(ROOT/'transport.csv',skiprows=1,delimiter=','),json.loads((ROOT/'transport.json').read_text()));r=simulate(t,**p['simulation']);raw=ROOT/'raw'/f"{p['id']}.npz";np.savez_compressed(raw,**r);return p|dict(raw=str(raw.relative_to(ROOT)),sha256=sha(raw),status=str(r['status']),last_ns=float(r['t_ns'][-1]),peak_N=float(r['peak_N']))
if __name__=='__main__':
 pts=[]
 for E,R,d,m in [(800000,R,6,150) for R in (300,150,100,50,25)]+[(E,100,6,150) for E in (850000,900000,950000)]+[(800000,R,6,300) for R in (50,100)]+[(900000,100,6,300)]+[(E,R,d,150) for E,R in ((800000,100),(800000,50),(900000,100)) for d in (2,3,4)]:
  pts.append(dict(id=f'E{E}_R{R}_d{d}_m{m}',simulation=dict(gap_m=d/1000,radius_m=R*1e-6,E_V_m=E,n=m*d,duration_ns=120.,seed_N=100,seed_center_m=.0004,seed_sigma_m=.00007,space=True,cfl=.4,save_ns=.25,advection='muscl',virtual_stop_m=.00405 if d==6 else None)))
 manifest=dict(proposal='radius_and_field',points=pts,executions=[],input_sha256={k:sha(ROOT/k) for k in ('transport.csv','transport.json','software/charge_sim.py','software/modern_transport.py','software/run.py')});(ROOT/'manifest.json').write_text(json.dumps(manifest,indent=2))
 with ProcessPoolExecutor(max_workers=6) as pool:
  for f in as_completed([pool.submit(run,p) for p in pts]):
   r=f.result();manifest['executions'].append(r);(ROOT/'manifest.json').write_text(json.dumps(manifest,indent=2));print(r['id'],r['status'],r['last_ns'],r['peak_N'],flush=True)
