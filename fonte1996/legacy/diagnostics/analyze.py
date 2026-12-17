"""Post-process archived Fonte reconstruction. No new transport solve."""
from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
import csv
out=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else out.parent/'fonte1996_sim'/'reference_1200.npz'
sys.path.insert(0,str(src.parent))
import fonte_sim as model
r=np.load(src); x,t,ne,ni,E,h=[r[k] for k in ('x','t','ne','ni','E','history')]; dx=x[1]-x[0]; N=h[:,0]; Eapp=float(r['Eapp']); a0=np.log(float(r['gain']))/model.D
v=np.sign(E)*model.VMAX*(-np.expm1(-abs(E)/model.EV))
a=a0*np.exp(np.clip(model.C*(1/Eapp-1/np.maximum(abs(E),1.)),-745,30))
impact=a*abs(v)*ne
rr=x[:,None]-x[None,:]; rr2=abs(rr) if str(r['photo'])=='symmetric' else rr
omega=.5*(1-rr2/np.hypot(rr2,model.R))
P=model.M*dx/(2*model.LAMBDA)*omega*np.exp(-abs(rr)/model.LAMBDA)
Ri=impact.sum(axis=1)*dx; Rp=(impact@P.sum(axis=0))*dx
path=(ne*abs(v)).sum(axis=1)*dx
cent=np.divide(ne@x*dx,N,out=np.full_like(N,np.nan),where=N>0)
s=(-model.VMAX*(-np.expm1(-abs(Eapp)/model.EV))*t*1e-9-model.X0)/model.SIGMA
inflow=model.NE0/(model.SIGMA*np.sqrt(2*np.pi))*np.where(abs(s)<3,np.maximum(0,np.exp(-.5*s*s)-np.exp(-4.5)),0)
Fin=v[:,0]*np.where(v[:,0]>=0,inflow,ne[:,0]); Fout=np.maximum(v[:,-1],0)*ne[:,-1]
def norm(q): return np.divide(q,a0*path,out=np.full_like(N,np.nan),where=path>0)
ai=norm(Ri); ap=norm(Ri+Rp); net=norm(Ri+Rp+Fin-Fout)
collect=np.divide(Fout,Ri+Rp,out=np.zeros_like(N),where=Ri+Rp>0)
feed=np.divide(abs(Fin),Ri+Rp,out=np.zeros_like(N),where=Ri+Rp>0)
valid=(N>0)&(t>=36)&(collect<.01)&(feed<.01)&(E.min(axis=1)>0)
bad=np.where((t>=36)&~valid)[0]; end=bad[0] if len(bad) else len(t); valid &= np.arange(len(t))<end
ln=np.log(np.where(N>0,N,np.nan)); vc=np.gradient(cent,t*1e-9); ac=np.gradient(ln,t*1e-9)/vc/a0
vcent=valid & np.roll(valid,1)&np.roll(valid,-1)&(vc>0)
with (out/'effective_alpha.csv').open('w') as f:
 w=csv.writer(f); w.writerow(['t_ns','N','centroid_mm','alpha_impact_over_alpha0','alpha_production_over_alpha0','alpha_net_over_alpha0','alpha_centroid_over_alpha0','collection_over_production','inflow_abs_over_production','precollection_valid','centroid_valid','alpha0_per_mm']); w.writerows(zip(t,N,cent*1e3,ai,ap,net,ac,collect,feed,valid,vcent,np.full_like(t,a0/1000)))
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':130})
fig,ax=plt.subplots(figsize=(7.8,4.7),layout='constrained')
ax.semilogx(N[valid],ai[valid],lw=2,label='Impact ionization / electron path length')
ax.semilogx(N[valid],ap[valid],'--',lw=1.6,label='Including photoionization')
ax.semilogx(N[vcent],ac[vcent],':',lw=1.8,label='Centroid-based estimate')
ax.axhline(1,color='.5',lw=.8,ls='--'); ax.set(xlabel='Electron population $N$',ylabel=r'$\alpha_{\mathrm{eff}}/\alpha_0$',title='Effective multiplication before significant electron collection'); ax.legend(frameon=False,fontsize=9);ax.grid(alpha=.2)
fig.savefig(out/'alpha_vs_N.png',dpi=220);fig.savefig(out/'alpha_vs_N.svg');plt.close(fig)
fig,ax=plt.subplots(figsize=(8,4.6),layout='constrained'); mask=t>=5
ax.plot(t[mask],ai[mask],label='Impact ionization',lw=2);ax.plot(t[mask],ap[mask],'--',label='Total pair production',lw=1.5);ax.plot(t[mask],net[mask],label='Net population change (including boundaries)',lw=1.5)
ax.axhline(0,color='.5',lw=.8);ax.axhline(1,color='.5',lw=.8,ls=':');ax.axvspan(t[valid][0],t[valid][-1],alpha=.10,label='Pre-collection analysis interval');ax.set(xlabel='Time (ns; simulation origin)',ylabel=r'$\alpha/\alpha_0$',title='Multiplication and net population change');ax.legend(frameon=False,fontsize=9);ax.grid(alpha=.2);fig.savefig(out/'alpha_vs_time.png',dpi=220);plt.close(fig)
print('alpha0 /mm',a0/1000,'valid interval',t[valid][[0,-1]],flush=True)
for j in [40,60,70,75,78,79,80,85,90,100,110,120,140]:
 print(t[j],N[j],ai[j],ap[j],net[j],ac[j],collect[j],valid[j],flush=True)
fig,axs=plt.subplots(2,2,figsize=(10,6.6),layout='constrained'); ax1,ax2,ax3,ax4=axs.ravel(); xx=x*1e3
volscale=1e6*np.pi*model.R**2
nep=ne/volscale; nip=ni/volscale
lines=[]
for ax,log in [(ax1,True),(ax2,False)]:
 l1,=ax.plot([],[],label='Electrons',lw=1.7);l2,=ax.plot([],[],ls='--',label='Positive ions',lw=1.7);lines.append((l1,l2));ax.set(xlim=(0,model.D*1e3),xlabel='Position $x$ (mm)',ylabel=r'Density (cm$^{-3}$)');ax.legend(frameon=False,loc='upper left',fontsize=9);ax.grid(alpha=.15)
 if log: ax.set_yscale('log');ax.set_ylim(1e2,10**np.ceil(np.log10(max(nep.max(),nip.max()))));ax.set_title('Density (log scale)')
 else: ax.set_ylim(0,1.08*max(nep.max(),nip.max()));ax.set_title('Density (linear scale)')
ax3.axhline(Eapp/1e5,ls='--',lw=1,label='Applied field');ef,=ax3.plot([],[],lw=1.8,label='Total driving field');ax3.set(xlim=(0,4),ylim=(min(-.3,E.min()/1e5-.2),max(11,E.max()/1e5+.2)),xlabel='Position $x$ (mm)',ylabel='Driving field (kV/cm)',title='Self-consistent axial field');ax3.legend(frameon=False,fontsize=9);ax3.grid(alpha=.15)
ax4.plot(t,h[:,2],alpha=.3,lw=1.2);cur,=ax4.plot([],[],lw=2);dot,=ax4.plot([],[],'o',ms=4);ax4.set(xlim=(0,t[-1]),ylim=(0,1.12*max(h[:,2])),xlabel='Time (ns)',ylabel='Electron-induced current (µA)',title='Current evolution');ax4.grid(alpha=.15)
title=fig.suptitle('',fontsize=12)
def update(k):
 for (l1,l2),log in zip(lines,[True,False]):
  l1.set_data(xx,np.where(nep[k]>0,nep[k],np.nan) if log else nep[k]);l2.set_data(xx,np.where(nip[k]>0,nip[k],np.nan) if log else nip[k])
 ef.set_data(xx,E[k]/1e5);cur.set_data(t[:k+1],h[:k+1,2]);dot.set_data([t[k]],[h[k,2]]);title.set_text(f'Fonte (1996) reconstruction  |  t = {t[k]:.0f} ns  |  N = {N[k]:.3g}');return []
update(85);fig.savefig(out/'evolution_preview.png',dpi=140)
ani=FuncAnimation(fig,update,frames=len(t),interval=100,blit=False);ani.save(out/'avalanche_evolution.gif',writer=PillowWriter(fps=10),dpi=90);plt.close(fig)
