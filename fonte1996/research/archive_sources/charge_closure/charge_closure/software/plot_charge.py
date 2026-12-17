"""Plot persisted analysis tables; never execute transport."""
from pathlib import Path
import numpy as np,pandas as pd,matplotlib.pyplot as plt
from scipy.special import expit
ROOT=Path(__file__).resolve().parents[1]; A=ROOT/'analysis';P=A/'figures';P.mkdir(exist_ok=True)
def save(fig,name):
 for ext in ['png','svg']:fig.savefig(P/f'{name}.{ext}',dpi=180,bbox_inches='tight')
 plt.close(fig)
fits=pd.read_csv(A/'fit_summary.csv'); cmp=pd.read_csv(A/'charge_comparison.csv')
for E in [750000,800000,850000]:
 data=pd.read_csv(A/f'E{E}_d6_m150.csv');f=fits[(fits.E_V_m==E)&(fits.cells_per_mm==150)];train=f[f.definition=='F_centroid'].iloc[0];full=f[f.definition=='F_centroid_full'].iloc[0];micro=f[f.definition=='F_micro'].iloc[0]
 fig,ax=plt.subplots(figsize=(7.1,4.6),layout='constrained');sel=(data.z_mm>=.9)&(data.z_mm<=4)&(data.E_min>0);q=data[sel]; ax.semilogx(q.N,q.F_centroid,label=r'Free $d\ln N/dz_e$',lw=2);ax.semilogx(q.N,q.F_micro,label='Microscopic drift-weighted',ls='--');n=np.geomspace(q.N.min(),q.N.max(),300);ax.plot(n,expit(-train.B*np.log(n/train.Ns)),label='M3: weak-growth fit',ls='-.');ax.plot(n,expit(-full.B*np.log(n/full.Ns)),label='M3: full-growth fit',ls=':');ax.axvline(train.train_N_max,ls='--',label='Weak training limit');ax.set(xlabel='Electron population N',ylabel=r'$\alpha^*/\alpha_0^*$',title=f'{E/1e5:g} kV/cm | free reference, 6 mm gap');ax.legend(fontsize=8);ax.grid(alpha=.2);save(fig,f'alpha_{E}')
 fig,ax=plt.subplots(figsize=(7.1,4.6),layout='constrained');ax.semilogy(q.z_mm,q.N,lw=2,label='Free hydrodynamic');
 for k,l in [('M0','M0 Townsend'),('F_centroid','M3 weak growth'),('F_centroid_full','M3 full growth'),('shared_B1','Shared B=1')]:
  z=pd.read_csv(A/f'ode_{E}_150_{k}.csv');ax.semilogy(z.z_mm,z.N,label=l,ls='--' if k=='M0' else '-.')
 # actual collecting-cloud trajectory at representative longest fully collected gap
 r=cmp[(cmp.E_V_m==E)&(cmp.cells_per_mm==150)&cmp.collection_complete];d=r.gap_mm.max();b=pd.read_csv(A/f'E{E}_d{d:g}_m150.csv');mask=(b.z_mm>=.9)&(b.N>1e3);ax.semilogy(b.z_mm[mask],b.N[mask],label=f'Actual collecting gap {d:g} mm',ls=':');ax.axvline(d,ls=':',label='Actual anode');ax.set(xlabel='Electron-cloud centroid (mm)',ylabel='Electrons in gas N',title=f'{E/1e5:g} kV/cm | growth and collection');ax.legend(fontsize=8);ax.grid(alpha=.2);save(fig,f'population_{E}')
 for key,ylab in [('Qe',r'$Q_e$ (pC)'),('Qtot',r'$Q_{tot}$ (pC)'),('ratio',r'$Q_e/Q_{tot}$')]:
  r=cmp[(cmp.E_V_m==E)&(cmp.cells_per_mm==150)].sort_values('gap_mm');yes=r[r.collection_complete];no=r[~r.collection_complete];fig,ax=plt.subplots(figsize=(7.1,4.6),layout='constrained');
  for name,label,ls in [('free','Virtual free cutoff','--'),('F_centroid','M3 weak growth','-'),('F_centroid_full','M3 full growth',':'),('shared_B1_corrected','Shared B=1 + collection factor','-.')]:
   ax.plot(r.gap_mm-.4,r[f'{key}_{name}'],ls=ls,label=label)
  ax.scatter(yes.gap_mm-.4,yes[f'{key}_actual'],marker='o',label='Actual completed collection',zorder=4)
  # Incomplete outputs deliberately excluded, not called final charge.
  if key!='ratio':ax.set_yscale('log')
  ax.set(xlabel='Available drift length (gap − 0.4 mm) [mm]',ylabel=ylab,title=f'{E/1e5:g} kV/cm | charge versus termination length');ax.legend(fontsize=8);ax.grid(alpha=.2);save(fig,f'{key}_{E}')
