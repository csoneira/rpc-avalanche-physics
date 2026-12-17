"""Read stored FV histories only; compare population-growth ODEs and charge outputs."""
from pathlib import Path
import sys,json,hashlib
import numpy as np,pandas as pd
from scipy.constants import e
from scipy.integrate import solve_ivp,cumulative_trapezoid
from scipy.optimize import least_squares
from scipy.interpolate import PchipInterpolator
from scipy.special import expit
from modern_transport import TransportTable
ROOT=Path(__file__).resolve().parents[1]; out=ROOT/'analysis';out.mkdir(exist_ok=True)
K=e*1e12
T=TransportTable(np.loadtxt(ROOT/'transport.csv',skiprows=1,delimiter=','),json.loads((ROOT/'transport.json').read_text()))
def load(p):
 r=np.load(ROOT/p['raw']);x=r['x'];dx=float(r['dx_m']);d=dx*len(x);t=r['t_ns']*1e-9;ne=r['ne'];N=ne.sum(1)*dx;P=r['npos'].sum(1)*dx;A=r['nneg'].sum(1)*dx;ca,cc,qe=r['charge_history'].T;z=ne@x*dx/N;E=r['E'];v,D,ion,att=T.evaluate(E);vbar=(ne*v).sum(1)*dx/N;rate=((ion-att)*ne).sum(1)*dx/N;vabs=(ne*abs(v)).sum(1)*dx/N;alpha0=float(T.net_per_drift_length(float(r['Eapp'])));eta=float(T.evaluate(float(r['Eapp']))[3]/abs(T.evaluate(float(r['Eapp']))[0]));zd=z[0]+cumulative_trapezoid(vbar,t,initial=0);der=np.gradient(np.log(N),t,edge_order=2);zcvel=np.gradient(z,t,edge_order=2);ac=der/np.where(abs(zcvel)>1e-8,zcvel,np.nan)/alpha0;adr=der/vbar/alpha0;aph=rate/vabs/alpha0
 moment=(ne-r['npos']+r['nneg'])@x*dx/d+ca;err=np.max(abs(moment-qe))/max(1,np.max(abs(qe)))
 return pd.DataFrame(dict(t_ns=t*1e9,z_mm=z*1000,z_drift_mm=zd*1000,N=N,Npos=P,Nneg=A,anode=ca,cathode=cc,Qe_pC=qe*K,Qtot_eventual_pC=(P-cc)*K,F_centroid=ac,F_drift=adr,F_micro=aph,E_min=E.min(1),collection_fraction=(ca+cc)/np.maximum(P,1),v_centroid=zcvel,v_drift=vbar)),alpha0,eta,d,err,float(N[-1]/r['peak_N'])

def fit(N,F):
 def res(q): return expit(-q[1]*(np.log(N)-q[0]))-F
 s=least_squares(res,[np.log(2e7),1],bounds=([0,.05],[40,5]),xtol=1e-13,ftol=1e-13,gtol=1e-13);return float(np.exp(s.x[0])),float(s.x[1]),float(np.sqrt(np.mean(s.fun*s.fun)))

def main():
 m=json.loads((ROOT/'manifest.json').read_text());recs=m['executions'];ds={};records=[];fits=[];checks=[];preds=[]
 for p in recs:
  raw=ROOT/p['raw'];assert hashlib.sha256(raw.read_bytes()).hexdigest()==p['sha256'];a,alpha,eta,d,err,left=load(p);a.to_csv(out/(p['id']+'.csv'),index=False);ds[p['id']]=(a,alpha,eta,d,err,left);checks.append(dict(id=p['id'],status=p['status'],remaining_over_peak=left,moment_relative_error=err,charge_relative_error=np.max(abs(a.Npos-a.N-a.Nneg-a.anode-a.cathode)/np.maximum(a.Npos,1))))
 train_sets={};
 for p in recs:
  if not p['simulation']['space'] or p['simulation']['gap_m']<.005:continue
  a,alpha,eta,d,err,left=ds[p['id']];E=p['simulation']['E_V_m'];mesh=round(p['simulation']['n']/(d*1000));start=np.flatnonzero((a.z_mm>=.9)&(a.N>=1000))[0];ok=(a.F_micro>=.95)&(a.F_centroid>=.95)&(a.E_min>0)&(a.collection_fraction<1e-6)&(a.v_centroid>0);fail=np.flatnonzero((np.arange(len(a))>=start)&~ok);stop=fail[0] if len(fail) else len(a)-1;train_sets[(E,mesh)]=a.iloc[start:stop]
 train={E:q for (E,mesh),q in train_sets.items() if mesh==150};lo=max(q.N.min() for q in train.values());hi=min(q.N.max() for q in train.values());ng=np.geomspace(lo,hi,100);Eref=750000.;
 def residual(v,mode='power',sets=train):
  lnNs,powE=v;return np.concatenate([expit(-(np.log(ng)-lnNs+powE*np.log(E/Eref)))-np.interp(np.log(ng),np.log(q.N),q.F_centroid) for E,q in sets.items()])
 sol=least_squares(residual,[np.log(1.6e7),-1.2],ftol=1e-13,gtol=1e-13,xtol=1e-13);global_ns=float(np.exp(sol.x[0]));global_p=float(sol.x[1]);
 (out/'shared_B1.json').write_text(json.dumps(dict(Ns_ref=global_ns,p=global_p,B=1.,Eref_V_m=Eref,rmse=float(np.sqrt(np.mean(sol.fun**2))),common_N=[float(lo),float(hi)]),indent=2));
 for p in recs:
  if not p['simulation']['space']:continue
  a,alpha,eta,d,err,left=ds[p['id']];E=p['simulation']['E_V_m'];mesh=round(p['simulation']['n']/(d*1000))
  if d<.005:continue
  # Fit only the free trajectory; no charge or short-gap fitting data used.
  # weak restriction uses microscopic suppression for selection, not fit target.
  start=np.flatnonzero((a.z_mm>=.9)&(a.N>=1000))[0]
  ok=(a.F_micro>=.95)&(a.F_centroid>=.95)&(a.E_min>0)&(a.collection_fraction<1e-6)&(a.v_centroid>0)
  fail=np.flatnonzero((np.arange(len(a))>=start)&~ok); stop=fail[0] if len(fail) else len(a)-1
  q=a.iloc[start:stop];print(p['id'],'train',len(q),q.N.min(),q.N.max(),q.F_centroid.min(),q.F_centroid.max(),flush=True)
  if len(q)<8:continue
  z=a.z_mm.to_numpy()/1000;good=np.flatnonzero((a.E_min>0)&(a.v_centroid>0)&(a.collection_fraction<1e-5));end=good[-1]+1 if len(good) else 0
  # truncate to first invalid point after initial transient; strictly monotone centroid for interpolation
  bad=np.flatnonzero((np.arange(len(a))>2)&((a.E_min<=0)|(a.v_centroid<=0)|(a.collection_fraction>=1e-5)))
  if len(bad):end=min(end,bad[0])
  free=a.iloc[:end]; zz=free.z_mm.to_numpy()/1000
  if len(zz)<5 or np.any(np.diff(zz)<=0):print('bad free',p['id'],flush=True);continue
  anchor=.0009;N0=float(np.interp(anchor,zz,free.N));J0=float(np.interp(anchor,zz,free.Qe_pC))*d/K;P0=float(np.interp(anchor,zz,free.Npos));
  solns={}
  for name,target,training in [(k,k,q) for k in ['F_centroid','F_drift','F_micro']]+[('F_centroid_full','F_centroid',free[(free.z_mm>=.9)&(free.z_mm<=4.)&(free.N>=1000)&(free.F_centroid>0)])]:
   ns,B,rmse=fit(training.N.to_numpy(),training[target].to_numpy());fits.append(dict(E_V_m=E,cells_per_mm=mesh,definition=name,Ns=ns,B=B,rmse=rmse,train_N_min=training.N.min(),train_N_max=training.N.max(),train_points=len(training),alpha0_per_mm=alpha/1000))
   def rhs(x,y):
    n=np.exp(y[0]);f=expit(-B*np.log(n/ns));return [alpha*f,n,(alpha*f+eta)*n]
   solns[name]=solve_ivp(rhs,[anchor,.004],[np.log(N0),J0,P0],dense_output=True,rtol=1e-9,atol=1e-8,max_step=1e-5)
  ns1=global_ns*(E/Eref)**(-global_p)
  def rhsglobal(x,y):
   n=np.exp(y[0]);f=1/(1+n/ns1);return [alpha*f,n,(alpha*f+eta)*n]
  solns['shared_B1']=solve_ivp(rhsglobal,[anchor,.004],[np.log(N0),J0,P0],dense_output=True,rtol=1e-9,atol=1e-8,max_step=1e-5)
  def rhs0(x,y):return [alpha,np.exp(y[0]),(alpha+eta)*np.exp(y[0])]
  solns['M0']=solve_ivp(rhs0,[anchor,.004],[np.log(N0),J0,P0],dense_output=True,rtol=1e-9,atol=1e-8,max_step=1e-5)
  for s in recs:
   if not s['simulation']['space']:continue
   b,_,_,dg,er,remaining=ds[s['id']];
   if s['simulation']['E_V_m']!=E or round(s['simulation']['n']/(dg*1000))!=mesh or dg>=.005:continue
   measured=b.iloc[-1];done=s['status']=='completed: collection';row=dict(E_V_m=E,cells_per_mm=mesh,gap_mm=dg*1000,collection_complete=done,status=s['status'],remaining_over_peak=remaining,Qe_actual=measured.Qe_pC,Qtot_actual=measured.Qtot_eventual_pC,ratio_actual=measured.Qe_pC/measured.Qtot_eventual_pC,anode_electrons=measured.anode,peak_N=b.N.max())
   if dg<=zz[-1]+1e-12:
    row|=dict(N_free=np.interp(dg,zz,free.N),Qe_free=np.interp(dg,zz,free.Qe_pC)*d/dg,Qtot_free=np.interp(dg,zz,free.Qtot_eventual_pC));row['ratio_free']=row['Qe_free']/row['Qtot_free']
   for name,sol in solns.items():
    l,J,P=sol.sol(dg);row|={f'N_{name}':np.exp(l),f'Qe_{name}':K*J/dg,f'Qtot_{name}':K*P,f'ratio_{name}':J/(dg*P)}
   # Zero-space-charge first-passage correction, applied heuristically to M3 charges.
   # Neglect opposite-boundary escape (observed negligible). No final-charge fit.
   v,D,ion,att=T.evaluate(E);nu=ion-att;lam=2*nu/(v+np.sqrt(v*v-4*D*nu));u=np.linspace(-3.,3.,2001);w=np.exp(-u*u/2);sigma=p['simulation']['seed_sigma_m'];seed=p['simulation']['seed_center_m'];C=np.trapezoid(w*np.exp(-lam*u*sigma),u)/np.trapezoid(w,u)*np.exp((lam-alpha)*(dg-seed));row['C_linear_first_passage']=C
   for name in ['F_centroid','shared_B1']:
    for key in ['Qe','Qtot']:row[f'{key}_{name}_corrected']=row[f'{key}_{name}']*C
    row[f'ratio_{name}_corrected']=row[f'ratio_{name}']
   preds.append(row)
  xx=np.linspace(anchor,min(.004,zz[-1]),400)
  for name,sol in solns.items():
   l,J,P=sol.sol(xx);pd.DataFrame(dict(z_mm=xx*1000,N=np.exp(l),path_e_m=J,P=P)).to_csv(out/f'ode_{E}_{mesh}_{name}.csv',index=False)
 # No-space-charge counterfactual: isolate width/diffusion/collection contribution.
 controls=[]
 ref=ds.get('E800000_d6_m150_noSC')
 if ref is not None:
  a,alpha,eta,d,_,_=ref;zz=a.z_mm.to_numpy()/1000
  for p in recs:
   if p['simulation']['space'] or p['simulation']['gap_m']>=.005:continue
   b,_,_,dg,_,remaining=ds[p['id']];last=b.iloc[-1];Qe=np.interp(dg,zz,a.Qe_pC)*d/dg;Qt=np.interp(dg,zz,a.Qtot_eventual_pC)
   controls.append(dict(gap_mm=dg*1000,Qe_virtual=Qe,Qe_collect=last.Qe_pC,Qtot_virtual=Qt,Qtot_collect=last.Qtot_eventual_pC,ratio_virtual=Qe/Qt,ratio_collect=last.Qe_pC/last.Qtot_eventual_pC,Qe_collect_over_virtual=last.Qe_pC/Qe,Qtot_collect_over_virtual=last.Qtot_eventual_pC/Qt))
 pd.DataFrame(controls).to_csv(out/'no_space_control.csv',index=False)
 pd.DataFrame(fits).to_csv(out/'fit_summary.csv',index=False);pred=pd.DataFrame(preds);pred.to_csv(out/'charge_comparison.csv',index=False);pd.DataFrame(checks).to_csv(out/'verification.csv',index=False)
 scored=pred[pred.collection_complete & (pred.cells_per_mm==150)];errors=[]
 for name in ['M0','free','F_micro','F_drift','F_centroid','F_centroid_full','shared_B1','shared_B1_corrected','F_centroid_corrected']:
  row={'model':name,'points':len(scored)}
  for key in ('Qe','Qtot','ratio'):
   error=abs(scored[f'{key}_{name}']/scored[f'{key}_actual']-1)*100;row[f'{key}_MAPE_pct']=error.mean();row[f'{key}_max_pct']=error.max()
  errors.append(row)
 pd.DataFrame(errors).to_csv(out/'prediction_errors.csv',index=False)
 refine=[]
 for p in recs:
  if 'm300' not in p['id'] or not p['simulation']['space'] or p['simulation']['gap_m']>=.005:continue
  q=p['id'].replace('m300','m150');a=ds[p['id']][0].iloc[-1];b=ds[q][0].iloc[-1];refine.append(dict(E_V_m=p['simulation']['E_V_m'],gap_mm=p['simulation']['gap_m']*1000,status=p['status'],Qe_change_pct=100*(a.Qe_pC/b.Qe_pC-1),Qtot_change_pct=100*(a.Qtot_eventual_pC/b.Qtot_eventual_pC-1),ratio_change_pct=100*((a.Qe_pC/a.Qtot_eventual_pC)/(b.Qe_pC/b.Qtot_eventual_pC)-1)))
 pd.DataFrame(refine).to_csv(out/'refinement.csv',index=False)
if __name__=='__main__':main()
