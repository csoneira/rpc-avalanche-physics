from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':11,'mathtext.fontset':'stix','font.family':'STIXGeneral','axes.spines.top':False,'axes.spines.right':False})
def load(name): return np.load(root/(name+'.npz'))
def save(fig,name):
    fig.tight_layout(); fig.savefig(root/(name+'.png'),dpi=220); plt.close(fig)
r=load('reference_1200'); x=r['x']*1e3; t=r['t']; times=[56,66,76,86,96,106]
fig,ax=plt.subplots(figsize=(7.8,4.7))
for j,k in enumerate(times):
    i=np.argmin(abs(t-k)); l,=ax.plot(x,r['ne'][i]/(np.pi*(300e-6)**2)/1e12,label=f'{k} ns'); ax.plot(x,r['ni'][i]/(np.pi*(300e-6)**2)/1e12,ls='--',color=l.get_color())
ax.set(xlabel='Position x (mm)',ylabel=r'Number density ($10^6$ cm$^{-3}$)',title='Cylindrical model: electron (solid) and ion (dashed) densities'); ax.legend(ncol=2,frameon=False); ax.grid(alpha=.15); save(fig,'density_profiles')
fig,ax=plt.subplots(figsize=(7.8,4.7))
for k in times+[116,126,140]:
    i=np.argmin(abs(t-k)); ax.plot(x,r['E'][i]/1e5,label=f'{k} ns')
ax.axhline(r['Eapp']/1e5,ls=':',label='Applied field'); ax.set(xlabel='Position x (mm)',ylabel=r'Driving field $-E_x$ (kV/cm)',title='Axial field: space-charge distortion and collection'); ax.legend(ncol=2,frameon=False); ax.grid(alpha=.15); save(fig,'field_profiles')
fig,ax=plt.subplots(figsize=(7.8,4.7))
for name,label in [('reference_200','200 cells'),('reference_400','400 cells'),('reference_800','800 cells'),('reference_1200','1200 cells (to 140 ns)')]:
    s=load(name); ax.plot(s['t'],s['history'][:,2],label=label)
ax.set(xlabel='Time (ns)',ylabel=r'Electron-induced current ($\mu$A)',title='Mesh sensitivity of the late discharge',ylim=(-10,400)); ax.legend(frameon=False); ax.grid(alpha=.15); ax.text(.02,.95,'Vertical range restricted to resolve the precursor',transform=ax.transAxes,va='top',fontsize=9); save(fig,'current_convergence')
fig,ax=plt.subplots(figsize=(7.8,4.7))
for name,label in [('reference_400','Printed signed photoionization kernel'),('symmetric_400','Symmetric solid-angle kernel'),('no_photo_400','Photoionization disabled'),('townsend_400','Space charge and photoionization disabled')]:
    s=load(name); ax.plot(s['t'],s['history'][:,2],label=label)
ax.set(xlabel='Time (ns)',ylabel=r'Electron-induced current ($\mu$A)',title='Sensitivity to photoionization and space charge'); ax.legend(frameon=False,fontsize=9); ax.grid(alpha=.15); save(fig,'current_physics')
# Export finest run as a small tabular time series.
np.savetxt(root/'reference_1200_timeseries.csv',np.column_stack([r['t'],r['history']]),delimiter=',',header='time_ns,electrons,ions,current_uA,min_driving_field_kV_cm,max_driving_field_kV_cm,voltage_defect_V,net_cathode_inflow,net_anode_outflow,particle_balance_residual',comments='')
