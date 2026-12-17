"""Read matched-gain runs; test gas-sensitivity scaling without executing physics."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from scipy.special import expit
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from workflow import read_json,write_json,sha256
from gas_law import coefficient


def load(run):
    m=read_json(run/'run_manifest.json'); rows=[]
    for rec in m['executions']:
        raw=run/rec['raw']; assert sha256(raw)==rec['sha256']
        g,p=rec['gas'],rec['physical']; law=rec['law']; E0=rec['E_V_m']; a0=rec['alpha0_per_m']; S=rec['slope_m_V']
        with np.load(raw,allow_pickle=False) as r:
            x,t,ne,E=(r[k] for k in ('x','t','ne','E'));dx=x[1]-x[0]
            N=ne.sum(axis=1)*dx; v=np.sign(E)*g['vmax_m_s']*(-np.expm1(-abs(E)/g['ev_V_m']))
            alpha=coefficient(E,g['reference_E_V_m'],np.log(g['reference_gain'])/g['gap_m'],**law)
            w=ne*abs(v); den=w.sum(axis=1); safe=np.where(den>0,den,np.nan)
            F=(alpha*w).sum(axis=1)/safe/a0; mu=(w*E).sum(axis=1)/safe
            std=np.sqrt((w*(E-mu[:,None])**2).sum(axis=1)/safe)
            centroid=(ne@x)*dx/np.where(N>0,N,np.nan)
            vin=g['vmax_m_s']*(-np.expm1(-E0/g['ev_V_m']));end_feed=(-g['x0_m']+3*g['sigma_m'])/vin*1e9
            # Boundaries: post-injection, outgoing collection relative to impact production (conservative: omits positive photo source).
            impact=(alpha*w).sum(axis=1)*dx; outgoing=np.maximum(v[:,-1],0)*ne[:,-1]+np.maximum(-v[:,0],0)*ne[:,0]
            frac=outgoing/np.where(impact>0,impact,np.nan)
            valid=(t>=end_feed-1e-8)&(N>0)&(E.min(axis=1)>0)&(frac<.01)&np.isfinite(F)
            bad=np.flatnonzero((t>=end_feed-1e-8)&~valid)
            if len(bad): valid[bad[0]:]=False
            d=pd.DataFrame(dict(point=rec['point_id'],mesh=rec['computational']['n'],law_id=p['law_id'],matched_field=p['matched_reference_field_V_m']/1e5,E_kV_cm=E0/1e5,S_m_V=S,t_ns=t,N=N,F=F,centroid_mm=centroid*1e3,collection_fraction=frac,eligible=valid,mean_field=mu,std_field=std,K_geometry=(E0-mu)/np.where(N>0,N,np.nan),K_inferred=(1-F)/np.where(N>0,N*S,np.nan),simulation_status=rec['status']))
            rows.append(d)
    return pd.concat(rows,ignore_index=True)


def groups(data,zmax=2.8):
    out=[]
    for _,d in data.groupby('point'):
        q=d[d.eligible & (d.centroid_mm<=zmax)].copy()
        if len(q)<5 or np.any(np.diff(q.N)<=0):raise ValueError('Insufficient monotone samples: '+str(d.point.iloc[0]))
        out.append(q)
    return out


def compare(qs):
    lo=max(q.N.min() for q in qs);hi=min(q.N.max() for q in qs)
    if lo>=hi:raise ValueError('No common support')
    N=np.geomspace(lo,hi,80);F=np.stack([np.interp(np.log(N),np.log(q.N),q.F) for q in qs]);S=np.array([q.S_m_V.iloc[0] for q in qs]);E=np.array([q.E_kV_cm.iloc[0] for q in qs]);laws=np.array([q.law_id.iloc[0] for q in qs]);Sref=4/750000.;x=np.log(N)[None,:];results=[]
    for name,lscale in [('population',np.zeros_like(E)),('E^-2',-2*np.log(E/7.5)),('gas_slope',np.log(S/Sref))]:
        def residual(p,ids):return (expit(-p[1]*(x-p[0]+lscale[ids,None]))-F[ids]).ravel()
        ids=np.arange(len(qs));fit=least_squares(residual,[np.log(8e7),1.],args=(ids,),bounds=([0,.01],[40,10]),gtol=1e-15,ftol=1e-13,xtol=1e-13);cv=[]
        for law in np.unique(laws):
            a=ids[laws!=law];b=ids[laws==law];f=least_squares(residual,fit.x,args=(a,),bounds=([0,.01],[40,10]),gtol=1e-15,ftol=1e-13,xtol=1e-13);cv.extend(residual(f.x,b))
        results.append(dict(model=name,N_min=lo,N_max=hi,min_F=float(F.min()),Ns_ref=float(np.exp(fit.x[0])),B=float(fit.x[1]),rmse=float(np.sqrt(np.mean(fit.fun**2))),heldout_law_rmse=float(np.sqrt(np.mean(np.array(cv)**2)))))
    return results


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('run',type=Path);p.add_argument('--refined',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();out=a.output;out.mkdir(parents=True,exist_ok=False)
    coarse=load(a.run);fine=load(a.refined);coarse.to_csv(out/'diagnostics_1200.csv',index=False);fine.to_csv(out/'diagnostics_2400.csv',index=False)
    qs=groups(coarse);qf=groups(fine);common={q.point.iloc[0] for q in qf};qc=[q for q in qs if q.point.iloc[0] in common];res=[]
    for name,gg in [('1200_all',qs),('1200_matched_subset',qc),('2400_matched_subset',qf)]:
        for row in compare(gg):res.append(dict(sample=name,**row))
    fits=pd.DataFrame(res);fits.to_csv(out/'collapse_fits.csv',index=False)
    best=fits[(fits['sample']=='1200_all')&(fits.model=='gas_slope')].iloc[0];ns=best.Ns_ref;B=best.B;Sref=4/750000.;details=[]
    for q in qs:
        X=q.N/ns*q.S_m_V/Sref;pred=1/(1+X**B);j=q.F.idxmin();at=q.loc[j];mask=(q.N>=best.N_min)&(q.N<=best.N_max)
        details.append(dict(point=q.point.iloc[0],law_id=q.law_id.iloc[0],matched_field=q.matched_field.iloc[0],E_kV_cm=q.E_kV_cm.iloc[0],S_m_V=q.S_m_V.iloc[0],N_min=q.N.min(),N_max=q.N.max(),min_F=q.F.min(),F_at_pred_min=float(pred.loc[j]),rmse_full=float(np.sqrt(np.mean((pred-q.F)**2))),median_K_weak=float(q.loc[mask,'K_geometry'].median()) if mask.any() else np.nan,eligible_samples=len(q)))
    pd.DataFrame(details).to_csv(out/'experiment_summary.csv',index=False)
    plt.rcParams.update({'font.family':'STIXGeneral','mathtext.fontset':'stix','font.size':11})
    colors=dict(zip(sorted(coarse.law_id.unique()),plt.rcParams['axes.prop_cycle'].by_key()['color']));styles={7.0:':',7.75:'--',8.5:'-'};fig,ax=plt.subplots(1,3,figsize=(13,4.2),layout='constrained',sharey=True)
    for q in qs:
        d=q[(q.F<1)&(q.F>0)];c=colors[q.law_id.iloc[0]];ls=styles[q.matched_field.iloc[0]]
        for j,xx in enumerate([d.N/ns,d.N/ns*(d.E_kV_cm/7.5)**-2,d.N/ns*d.S_m_V/Sref]):ax[j].loglog(xx,1-d.F,ls=ls,color=c,lw=1.5)
    for j,title in enumerate(['Population only','Inverse-square field','Logarithmic gas sensitivity']):ax[j].set_title(title);ax[j].grid(alpha=.15,which='both');ax[j].set_xlabel([r'$N/N_{s,ref}$',r'$(N/N_{s,ref})(E/E_{ref})^{-2}$',r'$(N/N_{s,ref})(S/S_{ref})$'][j])
    ax[0].set_ylabel(r'Suppression $1-F$');xx=np.geomspace(1e-5,2,300);ax[2].loglog(xx,xx**B/(1+xx**B),'k-.',lw=1,label='M3 weak-range fit');from matplotlib.lines import Line2D
    handles=[Line2D([0],[0],color=c,label=k) for k,c in colors.items()]+[Line2D([0],[0],color='k',ls=ls,label=f'matched {e:g} kV/cm') for e,ls in styles.items()];fig.legend(handles=handles,loc='outside lower center',ncol=4,frameon=False,fontsize=9)
    for ext in ('png','svg'):fig.savefig(out/f'gas_sensitivity_collapse.{ext}',dpi=220);plt.close(fig)
    fig,ax=plt.subplots(figsize=(7,4.6),layout='constrained');seen=set()
    for q in qs:
        d=q[(q.F<1)&(q.F>0)];law=d.law_id.iloc[0];c=colors[law];ls=styles[d.matched_field.iloc[0]];ax.semilogx(d.N,d.K_inferred*1e3,color=c,ls=ls,label=law if law not in seen else None);seen.add(law)
    ax.set(xlabel='Electron population N',ylabel=r'$10^3(1-F)/(NS)$',ylim=(0,5));ax.grid(alpha=.2);ax.legend(frameon=False);fig.savefig(out/'inferred_geometry.png',dpi=220);plt.close(fig)
    write_json(out/'analysis_manifest.json',{'inputs':{str(r):sha256(r/'run_manifest.json') for r in (a.run,a.refined)},'analysis_sha256':sha256(__file__),'cutoff_mm':2.8,'boundary_collection_fraction_max':.01,'training':'common log-N support; leave one complete law out','notes':'Controlled positive analytic laws only; incomplete runs use eligible contiguous interval.'})
    print(fits.to_string(index=False));print(pd.DataFrame(details).to_string(index=False))
if __name__=='__main__':main()
