import json, hashlib, numpy as np,pandas as pd
from pathlib import Path
from modern_transport import TransportTable
from scipy.optimize import least_squares
from scipy.special import expit
from scipy.constants import e
from scipy.integrate import solve_ivp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]; out=ROOT/'analysis'; m=json.loads((ROOT/'manifest.json').read_text()); more=ROOT/'additional_manifest.json'; m['executions']+=json.loads(more.read_text())['executions'] if more.exists() else []; T=TransportTable(np.loadtxt(ROOT/'transport.csv',skiprows=1,delimiter=','),json.loads((ROOT/'transport.json').read_text())); rows=[];fits=[];curves={};pred=[]
for p in m['executions']:
 raw=ROOT/p['raw'];assert hashlib.sha256(raw.read_bytes()).hexdigest()==p['sha256'];r=np.load(raw);s=p['simulation'];dx=float(r['dx_m']);x=r['x'];t=r['t_ns']*1e-9;ne=r['ne'];N=ne.sum(1)*dx;P=r['npos'].sum(1)*dx;A=r['nneg'].sum(1)*dx;ca,cc,qe=r['charge_history'].T;z=ne@x*dx/N;E=r['E'];a0=float(T.net_per_drift_length(s['E_V_m']));v,D,ion,att=T.evaluate(E);vel=np.gradient(z,t);F=np.gradient(np.log(N),t)/np.where(vel>0,vel,np.nan)/a0;fm=((ion-att)*ne).sum(1)/(abs(v)*ne).sum(1)/a0;head=x[np.minimum((np.cumsum(ne,axis=1)<.99*ne.sum(1)[:,None]).sum(1),len(x)-1)];d=s['gap_m'];R=s['radius_m']*1e6;ev=s['E_V_m'];mesh=round(s['n']/d/1000);cf=(ca+cc)/np.maximum(P,1);valid=(z>=.0009)&(N>=1000)&(E.min(1)>0)&(vel>0)&(F>0)&(cf<1e-6)&(head<d-.0003);start=np.flatnonzero(valid);q=np.array([],int)
 if len(start):
  st=start[0];bad=np.flatnonzero((np.arange(len(t))>=st)&~valid);end=bad[0] if len(bad) else len(t)-1;q=np.arange(st,end)
 data=pd.DataFrame(dict(t_ns=t*1e9,z_mm=z*1e3,N=N,F_growth=F,F_micro=fm,Emin=E.min(1),collection_fraction=cf,head_mm=head*1e3,Qe_pC=qe*e*1e12,Qtot_pC=(P-cc)*e*1e12,eligible=np.isin(np.arange(len(t)),q)));data.to_csv(out/(p['id']+'.csv'),index=False);curves[p['id']]=(data,p,a0)
 rows.append(dict(id=p['id'],E_kV_cm=ev/1e5,R_um=R,gap_mm=d*1e3,mesh_per_mm=mesh,status=p['status'],last_ns=p['last_ns'],peak_N=p['peak_N'],min_F=float(F[q].min()) if len(q) else np.nan,N_at_min=float(N[q[np.argmin(F[q])]]) if len(q) else np.nan,z_at_min_mm=float(z[q[np.argmin(F[q])]]*1e3) if len(q) else np.nan,max_valid_N=float(N[q].max()) if len(q) else np.nan,remaining_over_peak=float(N[-1]/p['peak_N']),Qe_pC=qe[-1]*e*1e12,Qtot_pC=(P[-1]-cc[-1])*e*1e12,ratio=qe[-1]/(P[-1]-cc[-1]),balance_rel=np.max(abs(P-N-A-ca-cc)/np.maximum(P,1))))
 if d>.005 and len(q)>5:
  for cut in (.95,.8,.5,.2,0):
   bad=np.flatnonzero(F[q]<cut);idx=q[:bad[0]] if len(bad) else q
   if len(idx)<5:continue
   for fixed in (True,False):
    fit=least_squares(lambda w:expit(-(np.log(N[idx])-w[0])*(1 if fixed else w[1]))-F[idx],[np.log(1e6)] if fixed else [np.log(1e6),1],bounds=([0],[40]) if fixed else ([0,.05],[40,5]));fits.append(dict(id=p['id'],E_kV_cm=ev/1e5,R_um=R,mesh_per_mm=mesh,cut=cut,Ns=np.exp(fit.x[0]),B=1 if fixed else fit.x[1],fixed_B=fixed,rmse=np.sqrt(np.mean(fit.fun**2)),Nmax=N[idx].max(),min_F=F[idx].min(),points=len(idx)))
S=pd.DataFrame(rows);H=pd.DataFrame(fits);S.to_csv(out/'summary.csv',index=False);H.to_csv(out/'fits.csv',index=False)
for i,r in S.iterrows():
 if r.gap_mm>=5 or r.status!='completed: collection':continue
 key=f'E{round(r.E_kV_cm*1e5)}_R{round(r.R_um)}_d6_m150';
 if key not in curves:continue
 a,p,a0=curves[key]; idx=np.flatnonzero(a.eligible);start=idx[0];z0=a.z_mm.iloc[start]/1000;N0=a.N.iloc[start];J0=a.Qe_pC.iloc[start]/(e*1e12)*.006;P0=a.Qtot_pC.iloc[start]/(e*1e12);ev=p['simulation']['E_V_m'];eta=float(T.evaluate(ev)[3]/abs(T.evaluate(ev)[0]));
 for _,f in H[(H.id==key)&(H.cut.isin([.95,0]))].iterrows():
  def fun(z,y): n=y[0];rate=a0*n/(1+(n/f.Ns)**f.B);return [rate,n,rate+eta*n]
  y=solve_ivp(fun,(z0,r.gap_mm/1000),[N0,J0,P0],rtol=1e-9,atol=1e-8).y[:,-1];Qe=y[1]/(r.gap_mm/1000)*e*1e12;Qt=y[2]*e*1e12;pred.append(dict(id=r.id,cut=f.cut,fixed_B=f.fixed_B,Qe_pred=Qe,Qtot_pred=Qt,ratio_pred=Qe/Qt,Qe_err_pct=100*(Qe/r.Qe_pC-1),Qtot_err_pct=100*(Qt/r.Qtot_pC-1),ratio_err_pct=100*(Qe/Qt/r.ratio-1)))
pd.DataFrame(pred).to_csv(out/'charge_predictions.csv',index=False)
for kind in ('radius','field'):
 fig,ax=plt.subplots(figsize=(8,5),layout='constrained')
 for key,(a,p,a0) in sorted(curves.items(),key=lambda kv:(kv[1][1]['simulation']['radius_m'],kv[1][1]['simulation']['E_V_m'])):
  s=p['simulation'];R=s['radius_m']*1e6;ev=s['E_V_m'];
  if s['gap_m']<.005 or s['n']!=900 or (kind=='radius' and ev!=800000) or (kind=='field' and abs(R-100)>1e-6):continue
  q=a[a.eligible];ax.semilogx(q.N,q.F_growth,label=f'{R:g} µm' if kind=='radius' else f'{ev/1e5:g} kV/cm')
 ax.axhline(.5,ls='--',color='gray');ax.set(xlabel='Electron population N',ylabel='Growth coefficient / nominal coefficient',title='Pre-collection growth: '+kind+' scan',ylim=(0,1.1));ax.legend();fig.savefig(out/(kind+'.png'),dpi=180);plt.close(fig)
print(S.to_string(index=False));print(H[(H.cut==.95)&(~H.fixed_B)].to_string(index=False));print(pd.DataFrame(pred).to_string(index=False))
