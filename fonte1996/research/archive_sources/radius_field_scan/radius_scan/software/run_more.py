import json
from concurrent.futures import ProcessPoolExecutor,as_completed
from run import ROOT,sha,run
if __name__=='__main__':
 pts=[]
 specs=[(800000,25,6,300),(850000,100,6,300),(850000,50,6,150),(850000,50,6,300),(800000,25,2.4,150),(800000,25,2.6,150),(800000,50,2.5,150),(800000,100,2.6,150),(850000,100,2.2,150),(850000,100,2.4,150),(850000,100,2.6,150),(900000,100,1.8,150),(900000,100,2.1,150)]
 for E,R,d,m in specs:
  pts.append(dict(id=f'E{E}_R{R}_d{d:g}_m{m}',simulation=dict(gap_m=d/1000,radius_m=R*1e-6,E_V_m=E,n=round(m*d),duration_ns=120.,seed_N=100,seed_center_m=.0004,seed_sigma_m=.00007,space=True,cfl=.4,save_ns=.25,advection='muscl',virtual_stop_m=.00405 if d==6 else None)))
 manifest=dict(proposal='radius_and_field_followup',points=pts,executions=[],input_sha256={k:sha(ROOT/k) for k in ('transport.csv','transport.json','software/charge_sim.py','software/modern_transport.py','software/run.py','software/run_more.py')});(ROOT/'additional_manifest.json').write_text(json.dumps(manifest,indent=2))
 with ProcessPoolExecutor(max_workers=6) as pool:
  for f in as_completed([pool.submit(run,p) for p in pts]):
   r=f.result();manifest['executions'].append(r);(ROOT/'additional_manifest.json').write_text(json.dumps(manifest,indent=2));print(r['id'],r['status'],r['last_ns'],r['peak_N'],flush=True)
