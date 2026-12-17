"""Compare a field-only proposal using previously persisted analysis tables."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.special import expit
from scipy.optimize import least_squares
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from workflow import read_json, write_json, sha256


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('analysis',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    run=read_json(a.analysis.parents[1]/'run_manifest.json');m=read_json(a.analysis/'analysis_manifest.json')
    if run['proposal_id']!='field_dependence' or run['state']!='completed':p.error('Requires completed field-only proposal')
    if m['input_manifest_sha256']!=sha256(a.analysis.parents[1]/'run_manifest.json'):p.error('Run manifest changed')
    inputs=run['executions']; baseline=inputs[0]['physical'].copy();baseline.pop('E_V_m')
    if any({k:v for k,v in r['physical'].items() if k!='E_V_m'}!=baseline or r['computational']!=inputs[0]['computational'] for r in inputs):p.error('More than field varied')
    groups=[]
    for r in inputs:
        d=pd.read_csv(a.analysis/r['point_id']/'effective_alpha.csv');d=d[d.precollection_valid & (d.N>0)].dropna(subset=['alpha_impact_over_alpha0'])
        if len(d)<5:p.error('Insufficient valid samples for '+r['point_id'])
        groups.append((r['physical']['E_V_m'],d))
    if len(set(E for E,_ in groups))<3:p.error('At least three fields required')
    lo=max(d.N.min() for _,d in groups);hi=min(d.N.max() for _,d in groups)
    if lo>=hi:p.error('No common population support')
    Eref=750000.; grids=np.geomspace(lo,hi,80)
    # Uniform log-N sampling gives equal weight to each field and population decade.
    data=[]
    for E,d in groups:
        d=d.sort_values('N');f=np.interp(np.log(grids),np.log(d.N),d.alpha_impact_over_alpha0)
        data.append((E,f))
    def residual(q,items,free=True):
        lnNs,B,powE=q if free else (*q,0.)
        return np.concatenate([expit(-B*(np.log(grids)-lnNs+powE*np.log(E/Eref)))-f for E,f in items])
    fit=least_squares(residual,[np.log(1e8),1.,0.],args=(data,),bounds=([0,.01,-20],[40,10,20]))
    null=least_squares(lambda q:residual(q,data,False),[np.log(1e8),1.],bounds=([0,.01],[40,10]))
    ns,b,power=float(np.exp(fit.x[0])),float(fit.x[1]),float(fit.x[2]); a.output.mkdir(parents=True,exist_ok=False)
    cv=[]
    for E,f in data:
        train=[(e,y) for e,y in data if e!=E];q=least_squares(residual,fit.x,args=(train,),bounds=([0,.01,-20],[40,10,20]));q0=least_squares(lambda v:residual(v,train,False),null.x,bounds=([0,.01],[40,10]));cv.append({'held_out_E_V_m':E,'rmse':float(np.sqrt(np.mean(residual(q.x,[(E,f)])**2))),'rmse_p0':float(np.sqrt(np.mean(residual(q0.x,[(E,f)],False)**2)))})
    pd.DataFrame(cv).to_csv(a.output/'held_out_fields.csv',index=False)
    write_json(a.output/'collapse.json',dict(Ns_ref=ns,B=b,p=power,Eref_V_m=Eref,rmse=float(np.sqrt(np.mean(fit.fun**2))),rmse_p0=float(np.sqrt(np.mean(null.fun**2))),N_min=float(lo),N_max=float(hi),min_F=float(min(f.min() for _,f in data)),optimizer_success=bool(fit.success),at_parameter_bound=bool(np.any(fit.active_mask)),analysis_manifest_sha256=sha256(a.analysis/'analysis_manifest.json')))
    fig,ax=plt.subplots(layout='constrained')
    for E,f in data:ax.semilogx(grids/ns*(E/Eref)**power,f,label=f'{E/1e5:g} kV/cm')
    ax.set(xlabel=r'$X=(N/N_{s,ref})(E/E_{ref})^p$',ylabel=r'$\alpha_{eff}/\alpha_0$');ax.legend();fig.savefig(a.output/'collapse.png',dpi=200);plt.close(fig)

if __name__=='__main__':main()
