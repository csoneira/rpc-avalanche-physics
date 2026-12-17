from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
out=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(6.6,3.8),layout='constrained')
for n,name in [(800,'reference_800_280ns'),(1200,'reference_1200_400ns')]:
 r=np.load(out/(name+'.npz'));t=r['t'];x=r['x']*1e3;E=r['E'];h=r['history'];s=r['ne']*np.exp(np.clip(3e6*(1/7.5e5-1/np.maximum(abs(E),1)),-745,30))*(-np.expm1(-abs(E)/3e4));front=x[s.argmax(axis=1)];keep=(t>=180)&(t<=247.00001)
 ax.plot(t[keep],front[keep],label=f'{n:,} cells',lw=1.8)
 np.savetxt(out/f'front_{n}.csv',np.c_[t,front,h[:,0],h[:,2],h[:,3],h[:,4]],delimiter=',',header='t_ns,peak_impact_ionization_x_mm,N_e,current_uA,E_min_kV_cm,E_max_kV_cm',comments='')
ax.set(xlabel='Time (ns)',ylabel='Position of peak impact ionization (mm)',xlim=(180,247),ylim=(0,4));ax.legend(frameon=False);ax.grid(alpha=.2);ax.text(181,.15,'Cathode',fontsize=9);ax.text(181,3.84,'Anode',fontsize=9,va='top');fig.savefig(out/'streamer_front_comparison.png',dpi=200);fig.savefig(out/'streamer_front_comparison.svg')
