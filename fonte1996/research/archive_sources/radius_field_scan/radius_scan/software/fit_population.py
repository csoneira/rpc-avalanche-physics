"""Direct N(z) fit of M3; training on first threshold crossing or full free trajectory."""
from pathlib import Path
import pandas as pd,numpy as np
from scipy.special import wrightomega
from scipy.optimize import least_squares
from scipy.integrate import trapezoid
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]; out=root/'analysis'; s=pd.read_csv(out/'summary.csv'); rows=[]
for _,r in s[(s.gap_mm==6)&(s.mesh_per_mm==150)].iterrows():
 q=pd.read_csv(out/(r.id+'.csv'));q=q[q.eligible];z=q.z_mm.to_numpy()/1000;N=q.N.to_numpy();a0=(np.log(4e6)/.004)*(1.25*np.exp(4*(1-7.5/r.E_kV_cm))-.25);N0=N[0]
 def predict(p):
  lnns,b=p; lnu0=b*(np.log(N0)-lnns); u=wrightomega(lnu0+np.exp(lnu0)+b*a0*(z-z[0]));return np.exp(lnns+np.log(u)/b)
 for cut in (.95,.8,.5,0):
  bad=np.flatnonzero(q.F_growth.to_numpy()<cut);end=bad[0] if len(bad) else len(N)
  if end<5:continue
  sol=least_squares(lambda p:(np.log(predict(p))-np.log(N))[:end],[np.log(1e7),1],bounds=([0,.05],[40,5]),xtol=1e-13,ftol=1e-13,gtol=1e-13);n=predict(sol.x);J=trapezoid(n,z);Jtrue=trapezoid(N,z);rows.append(dict(id=r.id,cut=cut,Ns=np.exp(sol.x[0]),B=sol.x[1],train_points=end,train_max_N=N[end-1],train_rmse_logN=np.sqrt(np.mean(sol.fun**2)),end_N_error_pct=100*(n[-1]/N[-1]-1),J_error_pct=100*(J/Jtrue-1)))
  if r.id=='E850000_R100_d6_m150':
   if cut==.95:fig,ax=plt.subplots(figsize=(8,5),layout='constrained');ax.semilogy(z*1000,N,label='Hydrodynamic data',lw=2)
   ax.semilogy(z*1000,n,'--',label=f'Fit through F≥{cut:g}' if cut else 'Full trajectory fit');ax.axvline(z[end-1]*1000,ls=':',alpha=.3)
   if cut==0:ax.set(xlabel='Electron centroid (mm)',ylabel='Electron population N',title='Direct population fitting: 8.5 kV/cm, R = 100 µm');ax.legend();fig.savefig(out/'direct_population_fit.png',dpi=180);fig.savefig(out/'direct_population_fit.svg');plt.close(fig)
pd.DataFrame(rows).to_csv(out/'direct_population_fits.csv',index=False); print(pd.DataFrame(rows).query("id=='E850000_R100_d6_m150'").to_string(index=False))
