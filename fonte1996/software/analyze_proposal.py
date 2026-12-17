"""Post-process persisted results only. No transport solver import."""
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


def diagnostics(r, record, tol=.01):
    g, p = record['gas'], record['physical']
    x,t,ne,ni,E,h = (r[k] for k in ('x','t','ne','ni','E','history'))
    dx=x[1]-x[0]; N=ne.sum(axis=1)*dx; Eapp=float(r['Eapp']); a0=np.log(float(r['gain']))/g['gap_m']
    v=np.sign(E)*g['vmax_m_s']*(-np.expm1(-abs(E)/g['ev_V_m']))
    alpha=a0*np.exp(np.clip(g['townsend_C_V_m']*(1/Eapp-1/np.maximum(abs(E),1.)),-745,30))
    impact=alpha*abs(v)*ne
    rr=x[:,None]-x[None,:]; rr2=abs(rr) if p['photo']=='symmetric' else rr
    omega=.5*(1-rr2/np.hypot(rr2,g['radius_m']))
    P=p['M']*dx/(2*g['photon_lambda_m'])*omega*np.exp(-abs(rr)/g['photon_lambda_m'])
    Ri=impact.sum(axis=1)*dx; Rp=(impact@P.sum(axis=0))*dx; path=(ne*abs(v)).sum(axis=1)*dx
    vin=g['vmax_m_s']*(-np.expm1(-abs(Eapp)/g['ev_V_m']))
    s=(-vin*t*1e-9-g['x0_m'])/g['sigma_m']
    inflow=g['ne0']/(g['sigma_m']*np.sqrt(2*np.pi))*np.where(abs(s)<3,np.maximum(0,np.exp(-.5*s*s)-np.exp(-4.5)),0)
    Fin=v[:,0]*np.where(v[:,0]>=0,inflow,ne[:,0]); Fout=np.maximum(v[:,-1],0)*ne[:,-1]
    def divide(a,b): return np.divide(a,b,out=np.full_like(N,np.nan),where=b>0)
    collect=divide(Fout+np.maximum(-Fin,0),Ri+Rp); feed=divide(np.maximum(Fin,0),Ri+Rp)
    end_feed=max(0.,(-g['x0_m']+3*g['sigma_m'])/vin)*1e9
    valid=(N>0)&(t>=end_feed-1e-8)&(collect<tol)&(feed<tol)&(E.min(axis=1)>0)
    bad=np.flatnonzero((t>=end_feed-1e-8)&~valid)
    if len(bad): valid[bad[0]:]=False
    centroid=divide(ne@x*dx,N); vc=np.gradient(centroid,t*1e-9) if len(t)>1 else np.full_like(N,np.nan)
    ac=np.gradient(np.log(np.where(N>0,N,np.nan)),t*1e-9)/vc/a0 if len(t)>1 else vc
    front=np.where(Ri>0,x[impact.argmax(axis=1)]*1e3,np.nan)
    return pd.DataFrame(dict(t_ns=t,N=N,centroid_mm=centroid*1e3,alpha_impact_over_alpha0=divide(Ri,a0*path),
        alpha_production_over_alpha0=divide(Ri+Rp,a0*path),alpha_net_over_alpha0=divide(Ri+Rp+Fin-Fout,a0*path),
        alpha_centroid_over_alpha0=ac,collection_over_production=collect,inflow_over_production=feed,
        precollection_valid=valid,alpha0_per_mm=a0/1000,front_mm=front,current_uA=h[:,2]))


def fit_m3(data):
    q=data[data.precollection_valid & (data.N>0)].dropna(subset=['alpha_impact_over_alpha0'])
    N=q.N.to_numpy(); y=q.alpha_impact_over_alpha0.to_numpy()
    if len(q)<5 or np.ptp(N)<=0: return {'status':'insufficient_data'}
    def model(p): return expit(-p[1]*(np.log(N)-p[0]))
    fit=least_squares(lambda p:model(p)-y,[np.log(1e8),1.],bounds=([0,.01],[40,10]),ftol=1e-13,xtol=1e-13,gtol=1e-13)
    ns,b=float(np.exp(fit.x[0])),float(fit.x[1]); rmse=float(np.sqrt(np.mean(fit.fun**2)))
    return dict(status='fit' if fit.success else 'optimizer_failed', Ns=ns,B=b,rmse=rmse,points=len(q),
                max_N=float(N.max()),min_F=float(y.min()),max_N_over_Ns=float(N.max()/ns),
                last_time_ns=float(q.t_ns.max()),weak_suppression_only=bool(y.min()>.5),
                at_parameter_bound=bool(np.any(fit.active_mask)))


def plots(data, fit, out):
    q=data[data.precollection_valid]; fig,ax=plt.subplots(layout='constrained')
    ax.semilogx(q.N,q.alpha_impact_over_alpha0,'o',ms=3,label='Hydrodynamic data')
    if fit['status']=='fit':
        n=np.geomspace(q.N.min(),q.N.max(),300)
        ax.plot(n,expit(-fit['B']*np.log(n/fit['Ns'])),label=f"M3: B={fit['B']:.3f}")
    ax.set(xlabel='Electron population N',ylabel=r'$\alpha_{eff}/\alpha_0$');ax.legend();fig.savefig(out/'alpha_vs_N.png',dpi=200);plt.close(fig)
    fig,ax=plt.subplots(layout='constrained')
    for key in ('alpha_impact_over_alpha0','alpha_production_over_alpha0','alpha_net_over_alpha0'):
        ax.plot(data.t_ns,data[key],label=key.replace('_over_alpha0',''))
    ax.set(xlabel='Time (ns)',ylabel=r'$\alpha/\alpha_0$');ax.legend();fig.savefig(out/'alpha_vs_time.png',dpi=200);plt.close(fig)


def animate(r, data, record, out, stop=None):
    from matplotlib.animation import FuncAnimation, PillowWriter
    x=r['x']*1e3; t=r['t']; g=record['gas']; keep=np.flatnonzero(t<=stop+1e-8) if stop is not None else np.arange(len(t))
    if len(keep)<2: raise ValueError('Animation requires two saved frames')
    ne=r['ne'][keep]/(1e6*np.pi*g['radius_m']**2); ni=r['ni'][keep]/(1e6*np.pi*g['radius_m']**2); E=r['E'][keep]/1e5; t=t[keep]; current=data.current_uA.to_numpy()[keep]; front=data.front_mm.to_numpy()[keep]
    fig,axs=plt.subplots(2,2,figsize=(10,6.6),layout='constrained'); a,b,c,d=axs.flat
    peak=max(1.,ne.max(),ni.max()); lines=[]
    for ax in (a,b):
        lines.append((ax.plot([],[],label='Electrons')[0],ax.plot([],[],'--',label='Ions')[0]));ax.legend();ax.set(xlim=(0,g['gap_m']*1e3),xlabel='Position (mm)')
    a.set(yscale='log',ylim=(max(1e-3,peak*1e-12),peak*1.1),ylabel=r'Density (cm$^{-3}$)');b.set(ylim=(0,1.05),ylabel='Density / instantaneous peak')
    c.axhline(float(r['Eapp'])/1e5,ls='--',label='Applied field'); ef=c.plot([],[],label='Driving field')[0]; dot=c.plot([],[],'o',label='Peak impact')[0]; c.legend();c.set(xlim=(0,g['gap_m']*1e3),ylim=(min(0,E.min())-1,max(1,E.max())+1),xlabel='Position (mm)',ylabel='Field (kV/cm)',yscale='symlog')
    cur=d.plot([],[])[0];d.set(xlim=(t[0],t[-1]),ylim=(min(0,current.min())-1,max(1,current.max())*1.1),yscale='symlog',xlabel='Time (ns)',ylabel='Current (µA)')
    title=fig.suptitle('')
    def update(k):
        peak_k=max(1.,ne[k].max(),ni[k].max());lines[0][0].set_data(x,np.where(ne[k]>0,ne[k],np.nan));lines[0][1].set_data(x,np.where(ni[k]>0,ni[k],np.nan));lines[1][0].set_data(x,ne[k]/peak_k);lines[1][1].set_data(x,ni[k]/peak_k);ef.set_data(x,E[k]);cur.set_data(t[:k+1],current[:k+1]);dot.set_data([front[k]],[np.interp(front[k],x,E[k])]);title.set_text(f't = {t[k]:.1f} ns | prototype; late evolution unvalidated')
    FuncAnimation(fig,update,frames=len(t),interval=100).save(out/'evolution.gif',writer=PillowWriter(fps=10),dpi=85);plt.close(fig)


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('run',type=Path);ap.add_argument('--analysis-id',required=True);ap.add_argument('--allow-partial',action='store_true');ap.add_argument('--gif',action='store_true');ap.add_argument('--gif-stop-ns',type=float);ap.add_argument('--boundary-tol',type=float,default=.01);ap.add_argument('--point',action='append');ap.add_argument('--fit-max-ns',type=float);args=ap.parse_args()
    if not 0<args.boundary_tol<1 or Path(args.analysis_id).name!=args.analysis_id or args.analysis_id in ('.','..'):ap.error('Invalid analysis options')
    m=read_json(args.run/'run_manifest.json')
    if m['state']!='completed' and not args.allow_partial:ap.error('Run incomplete; use --allow-partial deliberately')
    records=[r for r in m['executions'] if 'raw' in r]
    if args.point:
        if not set(args.point)<={r['point_id'] for r in records}:ap.error('Unknown or unavailable point')
        records=[r for r in records if r['point_id'] in args.point]
    # Preflight all requested raw inputs before creating any derived outputs.
    for record in records:
        raw=args.run/record['raw']
        if not raw.is_file() or sha256(raw)!=record['sha256']:raise ValueError(f'Missing or changed raw data: {raw}')
    out=args.run/'analysis'/args.analysis_id;out.mkdir(parents=True,exist_ok=False); summaries=[]
    for record in records:
        raw=args.run/record['raw']
        if sha256(raw)!=record['sha256']:raise ValueError(f'Raw data checksum mismatch: {raw}')
        point=out/record['point_id'];point.mkdir()
        with np.load(raw,allow_pickle=False) as r:
            data=diagnostics(r,record,args.boundary_tol)
            data.to_csv(point/'effective_alpha.csv',index=False)
            fitting=data if args.fit_max_ns is None else data[data.t_ns<=args.fit_max_ns+1e-8]
            fit=fit_m3(fitting);write_json(point/'fit.json',fit);plots(fitting,fit,point)
            if args.gif:animate(r,data,record,point,args.gif_stop_ns)
        summaries.append({'point_id':record['point_id'],'E_V_m':record['physical']['E_V_m'],'simulation_status':record['status']}|fit)
    pd.DataFrame(summaries).to_csv(out/'fit_summary.csv',index=False)
    write_json(out/'analysis_manifest.json',{'input_manifest_sha256':sha256(args.run/'run_manifest.json'),'analysis_sha256':sha256(__file__),'boundary_tolerance':args.boundary_tol,'gif':args.gif,'gif_stop_ns':args.gif_stop_ns,'fit_max_ns':args.fit_max_ns,'points':summaries})

if __name__=='__main__':main()
