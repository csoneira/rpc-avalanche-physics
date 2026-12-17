"""Synthetic HV proposal using the modern transport backend of the Fonte 1996 model."""
import argparse, json, hashlib, subprocess, sys, os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('proposal',type=Path);p.add_argument('--run-id',required=True);p.add_argument('--workers',type=int,default=3);p.add_argument('--plan',action='store_true');a=p.parse_args()
    spec=json.loads(a.proposal.read_text()); points=[dict(spec['fixed'],E_V_m=E,n=n) for n in spec['axes']['n'] for E in spec['axes']['E_V_m']]
    if a.plan: print(json.dumps(points,indent=2));return
    if Path(a.run_id).name!=a.run_id or a.run_id in ('.','..'):p.error('Invalid run ID')
    out=ROOT/'results'/spec['proposal_id']/a.run_id;out.mkdir(parents=True,exist_ok=False)
    E=np.linspace(0,4e6,4001); u=E/750000.; ar=np.log(4e6)/.004
    old=ar*np.exp(np.clip(4*(1-1/np.maximum(u,1e-12)),-745,30))
    v=5e4*u**.6;D=.05*(.7+.3*u);ion=v*1.25*old;att=v*.25*ar
    np.savetxt(out/'transport.csv',np.c_[E,v,D,ion,att],delimiter=',',header='E_V_m,flux_speed_m_s,D_L_m2_s,ionization_s_inv,attachment_s_inv',comments='')
    meta={'source':'Synthetic controlled law anchored to reconstructed Fonte reference; not measured or Magboltz RPC data','mixture':'synthetic','pressure_Pa':101325,'temperature_K':293.15,'data_kind':'synthetic_test','convention':'flux_temporal','B_T':0,'law':{'Eref_V_m':750000,'alpha_ref_m_inv':ar,'v':'50000*u**0.6','D_L':'0.05*(0.7+0.3*u)','nu_i':'v*1.25*alpha_ref*exp(4*(1-1/u))','nu_a':'v*0.25*alpha_ref'}}
    (out/'transport.json').write_text(json.dumps(meta,indent=2)+'\n');(out/'proposal.json').write_text(json.dumps(spec,indent=2)+'\n')
    manifest={'state':'running','proposal_id':spec['proposal_id'],'run_id':a.run_id,'points':points,'executions':[],'input_sha256':{k:sha(out/k) for k in ('transport.csv','transport.json','proposal.json')},'source_sha256':{k:sha(ROOT/'software'/k) for k in ('run_modern_hv.py','run_modern.py','modern_sim.py','modern_transport.py')}}
    def save(): (out/'campaign_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    save()
    def execute(pt):
        name=f"n{pt['n']}_E{pt['E_V_m']}"; cfg=out/(name+'.json'); cfg.write_text(json.dumps({'transport_csv':'transport.csv','transport_metadata':'transport.json','simulation':pt},indent=2)+'\n')
        dest=out/'raw'/name;dest.parent.mkdir(exist_ok=True)
        with (out/(name+'.log')).open('w') as f:
            rc=subprocess.run([sys.executable,str(ROOT/'software/run_modern.py'),str(cfg),'--output',str(dest),'--allow-synthetic'],stdout=f,stderr=subprocess.STDOUT,env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')).returncode
        record=json.loads((dest/'run_manifest.json').read_text()) if (dest/'run_manifest.json').exists() else {'state':'failed'}
        print(name,record.get('state'),record.get('last_ns'),flush=True)
        return {'point_id':name,'simulation':pt,'returncode':rc,'raw':str(dest.relative_to(out)),**record}
    with ThreadPoolExecutor(max_workers=a.workers) as pool:
        for rec in pool.map(execute,points):manifest['executions'].append(rec);save()
    manifest['state']='completed' if all(r['state']=='completed' for r in manifest['executions']) else 'incomplete';save()
    if manifest['state']!='completed':raise SystemExit(2)
if __name__=='__main__':main()
