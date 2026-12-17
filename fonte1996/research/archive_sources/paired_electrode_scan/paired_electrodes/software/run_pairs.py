"""Paired electrode-distance experiment, based on Paulo Fonte (1996).
Simulation only; keep every run outcome. No transport extrapolation.
"""
import argparse, hashlib, json, os
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor,as_completed
import numpy as np
from charge_sim import simulate
from modern_transport import TransportTable
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save_json(p,v):
 tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(v,indent=2,allow_nan=False)+'\n');tmp.replace(p)
def run(p):
 table=TransportTable(np.loadtxt(ROOT/'transport.csv',skiprows=1,delimiter=','),json.loads((ROOT/'transport.json').read_text()))
 r=simulate(table,**p['simulation']);raw=ROOT/'raw'/f"{p['id']}.npz";np.savez_compressed(raw,**r)
 return p|dict(raw=str(raw.relative_to(ROOT)),sha256=sha(raw),status=str(r['status']),last_ns=float(r['t_ns'][-1]),peak_N=float(r['peak_N']),remaining_fraction=float(r['ne'][-1].sum()*r['dx_m']/r['peak_N']))
def points():
 pts=[]
 for E in range(550000,950001,25000):
  for pad in (0,5):
   pts.append(point(E,pad,150))
 for E in (700000,800000,850000,900000):
  pts.append(point(E,10,150))
 for E in (750000,850000):
  for pad in (0,5):pts.append(point(E,pad,300))
 return pts
def point(E,pad,m):
 g=2.5+2*pad
 return dict(id=f'E{E}_pad{pad}_m{m}',padding_mm=pad,mesh_per_mm=m,simulation=dict(gap_m=g/1000,radius_m=100e-6,E_V_m=E,n=round(m*g),duration_ns=85.,seed_N=100.,seed_center_m=(pad+.2)/1000,seed_sigma_m=.00005,space=True,cfl=.4,save_ns=.5,advection='muscl',virtual_stop_m=None))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--workers',type=int,default=4);p.add_argument('--subset',choices=['main','checks','all'],default='all');a=p.parse_args()
 pts=points();pts=pts[:34] if a.subset=='main' else pts[34:] if a.subset=='checks' else pts
 path=ROOT/f'manifest_{a.subset}.json';m=dict(proposal='paired_electrodes',state='running',points=pts,executions=[],input_sha256={k:sha(ROOT/k) for k in ('transport.csv','transport.json','software/charge_sim.py','software/modern_transport.py','software/run_pairs.py')});save_json(path,m)
 # Low and high fields interleaved by pair; no output overwritten.
 with ProcessPoolExecutor(max_workers=a.workers) as pool:
  for f in as_completed([pool.submit(run,p) for p in pts]):
   r=f.result();m['executions'].append(r);save_json(path,m);print(r['id'],r['status'],r['last_ns'],r['peak_N'],flush=True)
 m['state']='recorded';save_json(path,m)
