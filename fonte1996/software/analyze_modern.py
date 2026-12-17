"""Analyze modern results without importing the transport solver."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from modern_transport import TransportTable


def digest(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('run',type=Path); p.add_argument('--output',type=Path,required=True)
    p.add_argument('--allow-partial',action='store_true'); a=p.parse_args()
    m=json.loads((a.run/'run_manifest.json').read_text())
    if m['state']!='completed' and not a.allow_partial: p.error('Incomplete run')
    for name,h in (m['input_sha256']|{'result.npz':m['result_sha256']}).items():
        if digest(a.run/name)!=h: raise ValueError('Changed input '+name)
    tab=TransportTable(np.loadtxt(a.run/'transport.csv',delimiter=',',skiprows=1),json.loads((a.run/'transport.json').read_text()))
    with np.load(a.run/'result.npz',allow_pickle=False) as r:
        ne=r['ne']; dx=float(r['dx_m']); v,_,ion,att=tab.evaluate(r['E']); nominal=tab.net_per_drift_length(float(r['Eapp']))
        N=ne.sum(axis=1)*dx; path=(abs(v)*ne).sum(axis=1)*dx; net=((ion-att)*ne).sum(axis=1)*dx
        alpha=np.divide(net,path,out=np.full_like(N,np.nan),where=path>0)
        F=alpha/nominal if nominal>0 else np.full_like(N,np.nan)
        data=np.column_stack((r['t_ns'],N,alpha,F,r['charge_balance_e'],r['escaped']))
    a.output.mkdir(parents=True,exist_ok=False)
    np.savetxt(a.output/'effective_alpha.csv',data,delimiter=',',comments='',header='t_ns,N,net_per_drift_m_inv,F,charge_balance_e,escaped_e')
    (a.output/'analysis_manifest.json').write_text(json.dumps(dict(input_manifest_sha256=digest(a.run/'run_manifest.json'),analysis_sha256=digest(__file__),nominal_net_per_drift_m_inv=float(nominal),data_kind=tab.metadata['data_kind'],simulation_state=m['state']),indent=2)+'\n')


if __name__=='__main__': main()
