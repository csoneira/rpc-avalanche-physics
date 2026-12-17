from pathlib import Path
import sys
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.special import expit
out=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else out.parent/'fonte1996_diagnostics'/'effective_alpha.csv'
d=pd.read_csv(src); valid=d.precollection_valid.astype(bool)
def F(n,ns,b): return expit(-b*(np.log(n)-np.log(ns)))
rows=[]
for stop in [65,70,75,78,79]:
 q=d[valid & (d.t_ns<=stop)]; n=q.N.to_numpy(); y=q.alpha_impact_over_alpha0.to_numpy()
 r=least_squares(lambda p:F(n,np.exp(p[0]),p[1])-y,[np.log(1e8),1],bounds=([0,.01],[40,10]),ftol=1e-14,xtol=1e-14,gtol=1e-14)
 ns,b=np.exp(r.x[0]),r.x[1]
 rows.append(dict(last_time_ns=stop,points=len(q),max_N=n.max(),min_F=y.min(),Ns=ns,B=b,rmse=np.sqrt(np.mean(r.fun**2)),max_abs_residual=np.max(np.abs(r.fun))))
a=pd.DataFrame(rows); a.to_csv(out/'fit_results.csv',index=False)
q=d[valid]; n=q.N.to_numpy(); y=q.alpha_impact_over_alpha0.to_numpy(); r=least_squares(lambda p:F(n,np.exp(p[0]),1)-y,[np.log(1e8)],ftol=1e-14,xtol=1e-14,gtol=1e-14); ns1=np.exp(r.x[0]); print(a.to_string(index=False)); print('fixed B=1',ns1,np.sqrt(np.mean(r.fun**2))); print('max N/ Ns',n.max()/a.Ns.iloc[-1]);
plt.rcParams.update({'font.family':'STIXGeneral','mathtext.fontset':'stix','font.size':11,'axes.linewidth':.8,'pdf.fonttype':42,'svg.fonttype':'none'})
fig,ax=plt.subplots(figsize=(7.1,4.35),layout='constrained')
x=np.geomspace(n.min(),3e7,500)
for stop,ls in [(75,'--'),(79,'-')]:
 f=a[a.last_time_ns==stop].iloc[0]; ax.plot(x[x<=f.max_N],F(x[x<=f.max_N],f.Ns,f.B),ls=ls,lw=1.8,label=rf'M3 fit through {stop} ns: $B={f.B:.3f}$')
 # dotted extrapolation outside each fitting range
 line=ax.lines[-1]; ax.plot(x[x>=f.max_N],F(x[x>=f.max_N],f.Ns,f.B),ls=':',lw=1.2,color=line.get_color(),alpha=.85)
ax.scatter(n,y,s=17,facecolor='white',edgecolor='black',linewidth=.75,label='Hydrodynamic data (fit interval)',zorder=4)
post=d[d.t_ns.between(80,83)]; ax.plot(post.N,post.alpha_impact_over_alpha0,'x-',lw=1,ms=5,label='Onset of collection (excluded)')
ax.set(xscale='log',xlabel='Electron population, $N$',ylabel=r'$\alpha_{\mathrm{eff}}/\alpha_0$',ylim=(.79,1.012),xlim=(4e3,3.3e7)); ax.tick_params(which='both',direction='in',top=True,right=True); ax.legend(frameon=False,loc='lower left',fontsize=9); ax.grid(alpha=.12); fig.savefig(out/'m3_fit.png',dpi=350); fig.savefig(out/'m3_fit.svg');
