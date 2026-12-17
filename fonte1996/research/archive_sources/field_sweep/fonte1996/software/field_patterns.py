"""Analyze persisted field sweep. No transport execution; explicitly allow only valid pre-collection samples from stopped runs."""
from pathlib import Path
import argparse,json,hashlib
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from scipy.special import expit
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from workflow import sha256,read_json,write_json
from analyze_proposal import fit_m3

def load(run):
    m=read_json(run/'run_manifest.json'); ad=run/'analysis/alpha_fit'; am=read_json(ad/'analysis_manifest.json')
    if am['input_manifest_sha256']!=sha256(run/'run_manifest.json'): raise ValueError('Manifest mismatch')
    result=[]
    for r in m['executions']:
        raw=run/r['raw']; assert sha256(raw)==r['sha256']
        d=pd.read_csv(ad/r['point_id']/'effective_alpha.csv'); q=d[d.precollection_valid].copy()
        with np.load(raw,allow_pickle=False) as a:
            E=a['E']; ne=a['ne']; Ea=float(a['Eapp']); g=r['gas']; C=g['townsend_C_V_m']
            w=ne*(-np.expm1(-abs(E)/g['ev_V_m'])); w=w/np.maximum(w.sum(axis=1,keepdims=True),1e-300)
            mu=(w*E).sum(axis=1); sig=np.sqrt((w*(E-mu[:,None])**2).sum(axis=1)); fm=np.exp(np.clip(C*(1/Ea-1/np.maximum(abs(mu),1.)),-745,30))
            q['mean_E_over_E0']=mu[q.index]/Ea; q['std_E_over_E0']=sig[q.index]/Ea; q['F_mean_field']=fm[q.index]
            q['E_V_m']=Ea; q['mesh']=r['computational']['n']; q['simulation_status']=r['status']
        if len(q)<5 or np.any(np.diff(q.N)<=0): raise ValueError('Insufficient monotone population samples')
        result.append((r['physical']['E_V_m']/1e5,q))
    return result

def compare(groups,zmax):
    qs=[(e,d[d.centroid_mm<=zmax]) for e,d in groups]; lo=max(d.N.min() for e,d in qs);hi=min(d.N.max() for e,d in qs)
    if not lo<hi: raise ValueError('No common support')
    N=np.geomspace(lo,hi,80); E=np.array([e for e,d in qs]); F=np.stack([np.interp(np.log(N),np.log(d.N),d.alpha_impact_over_alpha0) for e,d in qs]); x=np.log(N)[None,:]; lE=np.log(E/7.5)[:,None]
    models=[]
    for fixed_p in [0.,-2.,None]:
        def residual(q,ids):
            l,b=q[:2];p=q[2] if fixed_p is None else fixed_p
            return (expit(-b*(x-l+p*lE[ids]))-F[ids]).ravel()
        init=[np.log(8e7),1.] + ([-2.] if fixed_p is None else []); bounds=([0,.01]+([-20] if fixed_p is None else []),[40,10]+([20] if fixed_p is None else []));ids=np.arange(len(E))
        fit=least_squares(residual,init,args=(ids,),bounds=bounds,gtol=1e-15,ftol=1e-13,xtol=1e-13);cv=[]
        for k in ids:
            f=least_squares(residual,fit.x,args=(ids[ids!=k],),bounds=bounds,gtol=1e-15,ftol=1e-13,xtol=1e-13)
            cv.extend(residual(f.x,[k]))
        models.append(dict(centroid_max_mm=zmax,N_min=lo,N_max=hi,min_F=F.min(),model='free_p' if fixed_p is None else f'p={fixed_p:g}',Ns_ref=np.exp(fit.x[0]),B=fit.x[1],p=fit.x[2] if fixed_p is None else fixed_p,rmse=np.sqrt(np.mean(fit.fun**2)),held_out_rmse=np.sqrt(np.mean(np.array(cv)**2))))
    return models

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('run',type=Path);p.add_argument('--refined',type=Path,nargs='+',required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();out=a.output;out.mkdir(parents=True,exist_ok=False)
    groups=sorted(load(a.run));fine=sorted([g for r in a.refined for g in load(r)])
    assert [e for e,d in groups]==[e for e,d in fine]
    rows=[]; conv=[]; fitrows=[]
    for mesh,gg in [(1200,groups),(2400,fine)]:
        for e,q in gg:
            imin=q.alpha_impact_over_alpha0.idxmin();qmin=q.loc[:imin]
            for label,d in [('all_precollection',q),('through_minimum',qmin),('centroid_le_2.8mm',q[q.centroid_mm<=2.8])]:
                fitrows.append(dict(mesh=mesh,field_kV_cm=e,window=label,**fit_m3(d)))
            rows.append(q)
        for z in [2.4,2.6,2.8,3.,3.2,4.]:
            for row in compare(gg,z): row['mesh']=mesh;conv.append(row)
    pd.concat(rows).to_csv(out/'field_diagnostics.csv',index=False);pd.DataFrame(fitrows).to_csv(out/'window_fits.csv',index=False);pd.DataFrame(conv).to_csv(out/'collapse_window_sensitivity.csv',index=False)
    result=[]
    for (e,q),(_,r) in zip(groups,fine):
        common=q.merge(r,on='t_ns',suffixes=('_coarse','_fine')); delta=abs(common.alpha_impact_over_alpha0_coarse-common.alpha_impact_over_alpha0_fine)
        core=common[(common.centroid_mm_coarse<=2.8)&(common.centroid_mm_fine<=2.8)]
        result.append(dict(field_kV_cm=e,common_snapshots=len(common),max_abs_delta_F=float(delta.max()),core_max_abs_delta_F=float(abs(core.alpha_impact_over_alpha0_coarse-core.alpha_impact_over_alpha0_fine).max()),coarse_min_F=q.alpha_impact_over_alpha0.min(),fine_min_F=r.alpha_impact_over_alpha0.min()))
    pd.DataFrame(result).to_csv(out/'mesh_comparison.csv',index=False)
    plt.rcParams.update({'font.family':'STIXGeneral','mathtext.fontset':'stix','font.size':11,'axes.labelsize':12,'legend.fontsize':10,'pdf.fonttype':42})
    def save(fig,name):
        for ext in ['png','svg']: fig.savefig(out/f'{name}.{ext}',dpi=250,bbox_inches='tight')
        plt.close(fig)
    fig,ax=plt.subplots(figsize=(7,4.6),layout='constrained')
    for e,q in groups:
        i=q.alpha_impact_over_alpha0.idxmin();line,=ax.semilogx(q.loc[:i,'N'],q.loc[:i,'alpha_impact_over_alpha0'],label=f'{e:g} kV/cm',lw=1.8);ax.semilogx(q.loc[i:,'N'],q.loc[i:,'alpha_impact_over_alpha0'],'--',lw=1.6,color=line.get_color())
    ax.axhline(1,ls=':',lw=.8);ax.set(xlabel=r'Electron population $N$',ylabel=r'$F=\alpha_{\mathrm{eff}}/\alpha_0$',ylim=(.6,1.65));ax.legend(loc='upper left',title='Applied field');ax.grid(alpha=.15);save(fig,'alpha_field_sweep')
    best=[r for r in conv if r['mesh']==1200 and r['centroid_max_mm']==2.8 and r['model']=='free_p'][0]
    fig,ax=plt.subplots(figsize=(7,4.6),layout='constrained')
    for e,q in groups:
        q=q[(q.centroid_mm<=2.8)&(q.alpha_impact_over_alpha0<1)];X=q.N/best['Ns_ref']*(e/7.5)**best['p'];ax.loglog(X,1-q.alpha_impact_over_alpha0,'o-',ms=2.7,lw=1.2,label=f'{e:g} kV/cm')
    xx=np.geomspace(1e-5,1,300);ax.loglog(xx,xx**best['B']/(1+xx**best['B']),'k--',lw=1.2,label='Shared M3 (weak-field fit)');ax.set(xlabel=rf"$X=(N/{best['Ns_ref']:.3g})(E/E_{{\rm ref}})^{{{best['p']:.2f}}}$",ylabel=r'Suppression $1-F$');ax.grid(alpha=.15,which='both');ax.legend();save(fig,'reduced_variable_collapse')
    fig,ax=plt.subplots(figsize=(7,4.6),layout='constrained')
    for e,q in groups:
        k=(1-q.alpha_impact_over_alpha0)/q.N*1e8*(e/7.5)**2;ax.plot(q.centroid_mm,k,label=f'{e:g} kV/cm',lw=1.5)
    ax.axhline(0,ls=':',lw=.8);ax.axvline(2.8,ls=':',lw=.8);ax.set(xlabel='Electron centroid (mm)',ylabel=r'$10^8(1-F)(E/E_{\rm ref})^2/N$');ax.legend();ax.grid(alpha=.15);save(fig,'scaled_suppression_vs_position')
    q=groups[-1][1];fig,ax=plt.subplots(figsize=(7,4.6),layout='constrained');ax.semilogx(q.N,q.alpha_impact_over_alpha0,label=r'$\langle\alpha(E)\rangle/\alpha_0$',lw=2);ax.semilogx(q.N,q.F_mean_field,'--',label=r'$\alpha(\langle E\rangle)/\alpha_0$',lw=2);ax.axhline(1,ls=':',lw=.8);ax.set(xlabel='Electron population N',ylabel='Normalized multiplication coefficient',title='8.0 kV/cm: field heterogeneity');ax.legend();ax.grid(alpha=.15);save(fig,'high_field_heterogeneity')
    write_json(out/'analysis_manifest.json',dict(inputs={str(r):sha256(r/'run_manifest.json') for r in [a.run,*a.refined]},source_sha256=sha256(__file__),common_region_centroid_max_mm=2.8,notes='Stopped run restricted to valid pre-collection snapshots; shared support in log N; no new transport executed.'))
    print(pd.DataFrame(conv).query('centroid_max_mm==2.8').to_string(index=False));print(pd.DataFrame(result).to_string(index=False))
if __name__=='__main__': main()
