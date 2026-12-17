"""Fit only the pre-collection weak-growth trajectories and compare strong-growth extrapolation."""
from pathlib import Path
import pandas as pd,numpy as np,json
from scipy.special import expit
from scipy.optimize import least_squares
from scipy.integrate import solve_ivp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]; out=root/'analysis'; s=pd.read_csv(out/'summary.csv'); h=pd.read_csv(out/'fits.csv'); ds={}; ref=100.
for _,r in s[(s.gap_mm==6)&(s.E_kV_cm==8)&(s.mesh_per_mm==150)].iterrows():
 a=pd.read_csv(out/(r.id+'.csv'));a=a[a.eligible];bad=np.flatnonzero(a.F_growth.to_numpy()<.95);q=a.iloc[:bad[0]] if len(bad) else a;ds[round(r.R_um)]=(a,q)
lo=max(q.N.min() for a,q in ds.values());hi=min(q.N.max() for a,q in ds.values());N=np.geomspace(lo,hi,100)
Y={R:np.interp(np.log(N),np.log(q.N),q.F_growth) for R,(a,q) in ds.items()}
def resid(params,Y,pR=None):
 lnns=params[0]; p=params[1] if pR is None else pR
 return np.concatenate([expit(-(np.log(N)-lnns-p*np.log(R/ref)))-y for R,y in Y.items()])
res=[]
for p in (0.,1.,2.,None):
 fit=least_squares(resid,[np.log(5e6),.75] if p is None else [np.log(5e6)],args=(Y,p),xtol=1e-13,gtol=1e-13,ftol=1e-13);ns=float(np.exp(fit.x[0]));pr=float(fit.x[1]) if p is None else p;cv=[]
 for R in Y:
  cvfit=least_squares(resid,fit.x,args=({r:y for r,y in Y.items() if r!=R},p),xtol=1e-13,gtol=1e-13,ftol=1e-13);cv.extend(resid(cvfit.x,{R:Y[R]},p))
 res.append(dict(model='free_power' if p is None else f'fixed_{p:g}',Ns_ref=ns,Rref_um=ref,p_R=pr,B=1,rmse=float(np.sqrt(np.mean(fit.fun**2))),held_out_radius_rmse=float(np.sqrt(np.mean(np.array(cv)**2))),Nmin=float(lo),Nmax=float(hi)))
pd.DataFrame(res).to_csv(out/'radius_collapse_fits.csv',index=False);fit=res[-1];ns=fit['Ns_ref'];pr=fit['p_R'];fig,ax=plt.subplots(figsize=(8,5),layout='constrained')
for R,(a,q) in sorted(ds.items()):
 scale=ns*(R/ref)**pr;ax.semilogx(a.N/scale,a.F_growth,label=f'{R:g} µm');ax.scatter(q.N.iloc[-1]/scale,q.F_growth.iloc[-1],s=20)
xx=np.geomspace(1e-4,100,300);ax.semilogx(xx,1/(1+xx),'k--',label='Weak shared M3, B=1');ax.set(xlabel=r'$X=N/[N_{s,ref}(R/R_{ref})^p]$',ylabel=r'$\alpha_{growth}^*/\alpha_0^*$',ylim=(0,1.05),title='Radius scaling: weak fit and strong-growth extrapolation');ax.legend();fig.savefig(out/'radius_collapse.png',dpi=180);fig.savefig(out/'radius_collapse.svg');plt.close(fig)
# Case with completed coarse free propagation and substantial suppression.
key='E850000_R100_d6_m150';a=pd.read_csv(out/(key+'.csv'));q=a[a.eligible];start=q.iloc[0];z=q.z_mm.to_numpy()/1000;N0=start.N;a0=(np.log(4e6)/.004)*(1.25*np.exp(4*(1-750000/850000))-.25)
fig,ax=plt.subplots(figsize=(8,5),layout='constrained');ax.semilogy(q.z_mm,q.N,label='Free hydrodynamic growth');errors=[]
for cut,fixed,label in ((.95,True,'Weak M3, B=1'),(.95,False,'Weak M3, fitted B'),(0,False,'Full-window M3')):
 f=h[(h.id==key)&(h.cut==cut)&(h.fixed_B==fixed)].iloc[0];ns=float(f.Ns);b=float(f.B);y=solve_ivp(lambda z,y:[a0*y[0]/(1+(y[0]/ns)**b)],(z[0],z[-1]),[N0],t_eval=z,rtol=1e-10,atol=1e-8).y[0];ax.semilogy(z*1000,y,'--',label=label);errors.append(dict(model=label,Ns=ns,B=b,N_at_end=y[-1],N_reference=q.N.iloc[-1],relative_error_pct=100*(y[-1]/q.N.iloc[-1]-1)))
ax.set(xlabel='Electron centroid (mm)',ylabel='Electron population N',title='8.5 kV/cm, R = 100 µm: growth prediction');ax.legend();fig.savefig(out/'strong_growth_prediction.png',dpi=180);fig.savefig(out/'strong_growth_prediction.svg');plt.close(fig);pd.DataFrame(errors).to_csv(out/'strong_growth_prediction.csv',index=False)
print(pd.DataFrame(res).to_string(index=False));print(pd.DataFrame(errors).to_string(index=False))
