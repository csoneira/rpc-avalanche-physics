"""Post-process archived Fonte-derived finite-volume histories, never advance physics."""
import argparse
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.constants import e
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

K = e * 1e12  # pC per electron charge


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def records(root):
    paths = [root / 'manifest.json', root / 'additional_manifest.json']
    return {p['id']: p for path in paths if path.exists()
            for p in json.loads(path.read_text())['executions']}


def load(root, key):
    rec = records(root)[key]
    path = root / rec['raw']
    if digest(path) != rec['sha256']:
        raise ValueError(f'Raw checksum mismatch: {path}')
    s = rec['simulation']
    with np.load(path, allow_pickle=False) as r:
        t, x, dx = r['t_ns'], r['x'], float(r['dx_m'])
        ne, np_, nm = r['ne'], r['npos'], r['nneg']
        n, p, a = (v.sum(1)*dx for v in (ne, np_, nm))
        ca, cc, qe = r['charge_history'].T
        z = np.divide(ne @ x * dx, n, out=np.full_like(n, np.nan), where=n > 0)
        qtot = (p-cc)*K
        tbl = pd.DataFrame(dict(t_ns=t, z_mm=z*1000, N=n, Npos=p, Nneg=a,
                                collected_anode=ca, collected_cathode=cc, Qe_pC=qe*K,
                                Qtot_eventual_pC=qtot, ratio=qe*K/qtot,
                                Emin_V_m=r['E'].min(axis=1),
                                head_mm=x[np.minimum((np.cumsum(ne,axis=1)<.99*ne.sum(1)[:,None]).sum(1),len(x)-1)]*1000))
    # Gas table contains exactly the nominal E in these archived cases.
    inputs=json.loads((root/'manifest.json').read_text())['input_sha256']
    for name in ('transport.csv','transport.json'):
        if digest(root/name)!=inputs[name]: raise ValueError(f'Input checksum mismatch: {name}')
    gas = np.loadtxt(root/'transport.csv', delimiter=',', skiprows=1)
    row = gas[np.isclose(gas[:,0], s['E_V_m'], rtol=0, atol=1e-8)]
    if len(row) != 1:
        raise ValueError('Nominal field missing from table')
    _, v, _, ion, att = row[0]
    alpha, eta = (ion-att)/v, att/v
    vel = np.gradient(z, t*1e-9)
    growth = np.gradient(np.log(n), t*1e-9)/np.where(vel>0,vel,np.nan)/alpha
    tbl['F_growth'] = growth
    tbl['collection_fraction'] = (ca+cc)/np.maximum(p,1)
    tbl['balance_relative'] = (p-n-a-ca-cc)/np.maximum(p,1)
    # Independent first-moment check of integrated electron flux.
    moment = ((ne-np_+nm) @ x)*dx/s['gap_m']+ca
    err = np.max(abs(moment-qe))/max(1,np.max(abs(qe)))
    info = dict(id=key, source_archive=root.name, raw_sha256=rec['sha256'],
                simulation=s, status=rec['status'], alpha0_per_m=alpha, eta_per_m=eta,
                transport_sha256=inputs['transport.csv'],
                moment_relative_error=float(err), balance_max=float(abs(tbl.balance_relative).max()))
    return tbl, info


def first_crossing(data, target):
    """Interpolate adjacent stored times at the first upward centroid crossing."""
    z = data.z_mm.to_numpy()
    if z[0] > target:
        return None
    if z[0] == target:
        return data.iloc[0].to_dict()
    hit = np.flatnonzero((z[:-1]<target)&(z[1:]>=target))
    if not len(hit):
        return None
    i = hit[0]
    w = (target-z[i])/(z[i+1]-z[i])
    a,b = data.iloc[i],data.iloc[i+1]
    val = (a+w*(b-a)).to_dict()
    val['z_mm'] = target
    val['ratio'] = val['Qe_pC']/val['Qtot_eventual_pC']
    return val


def models(data, info):
    alpha, eta = info['alpha0_per_m'],info['eta_per_m']
    gap=info['simulation']['gap_m']
    ok=(data.z_mm>=.9)&(data.N>=1000)&(data.Emin_V_m>0)&(data.F_growth>0)&(data.collection_fraction<1e-6)&(data.head_mm<gap*1000-.3)
    start=np.flatnonzero(ok)[0]
    fail=np.flatnonzero((np.arange(len(data))>=start)&~ok)
    stop=fail[0] if len(fail) else len(data)-1
    full=data.iloc[start:stop]
    hit=np.flatnonzero(full.F_growth.to_numpy()<.95)
    weak=full.iloc[:hit[0]] if len(hit) else full
    if len(weak)<5: raise ValueError('Insufficient fitting interval')
    fit=least_squares(lambda p: 1/(1+weak.N.to_numpy()/np.exp(p[0]))-weak.F_growth.to_numpy(),[np.log(1e6)])
    Ns=float(np.exp(fit.x[0]));anchor=full.iloc[0];z=full.z_mm.to_numpy()/1000
    y0=[np.log(anchor.N),anchor.Qe_pC/K*gap,anchor.Qtot_eventual_pC/K]
    results=[]
    for name in ('M0','M3 weak B=1'):
        def rhs(_,y):
            N=np.exp(y[0]);f=1 if name=='M0' else 1/(1+N/Ns)
            return [alpha*f,N,(alpha*f+eta)*N]
        sol=solve_ivp(rhs,(z[0],z[-1]),y0,t_eval=z,rtol=1e-10,atol=1e-9)
        if not sol.success: raise RuntimeError(sol.message)
        N,J,P= np.exp(sol.y[0]),sol.y[1],sol.y[2]
        results.append(pd.DataFrame(dict(model=name,z_mm=z*1000,t_ns=full.t_ns.to_numpy(),N=N,Qe_pC=K*J/gap,Qtot_eventual_pC=K*P,ratio=J/(gap*P))))
    return pd.concat(results,ignore_index=True),dict(Ns=Ns,B=1,training_samples=len(weak),training_N_max=float(weak.N.max()),training_z_max_mm=float(weak.z_mm.max()),anchor_z_mm=float(anchor.z_mm),last_model_z_mm=float(full.z_mm.iloc[-1]),last_model_t_ns=float(full.t_ns.iloc[-1]))


def fig(out,name,title,xlabel,ylabel,curves,log=False):
    f,ax=plt.subplots(figsize=(8,4.7),layout='constrained')
    for x,y,label,style in curves:
        y=np.asarray(y,dtype=float)
        # Suppress continuum tails below one electron only in population displays.
        if log:
            floor=1. if ylabel=='Electron population' else np.nextafter(0.,1.)
            y=np.where(y>=floor,y,np.nan)
        if np.isfinite(y).any(): ax.plot(x,y,style,label=label)
    if log: ax.set_yscale('log')
    ax.set(title=title,xlabel=xlabel,ylabel=ylabel+(' (values ≥ 1)' if ylabel=='Electron population' else ''))
    ax.grid(alpha=.22);ax.legend(fontsize=9)
    f.savefig(out/(name+'.png'),dpi=180);f.savefig(out/(name+'.svg'));plt.close(f)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--radius-root',type=Path,required=True);p.add_argument('--charge-root',type=Path,required=True);p.add_argument('--output',type=Path,required=True);args=p.parse_args()
    out=args.output;out.mkdir(parents=True,exist_ok=False)
    cases=[('free_strong',args.radius_root,'E800000_R25_d6_m300'),('collected',args.charge_root,'E850000_d2.5_m150'),('trapped',args.radius_root,'E800000_R100_d3_m150')]
    info_all={};results={}
    for label,root,key in cases:
        data,info=load(root,key);data.to_csv(out/(label+'_trajectory.csv'),index=False);results[label]=data;info_all[label]=info
        s=info['simulation'];title=f"{s['E_V_m']/1e5:g} kV/cm, R={s['radius_m']*1e6:g} µm, g={s['gap_m']*1e3:g} mm"
        status={'free_strong':'Virtual stop, before anode','collected':'Complete electron collection','trapped':'Incomplete collection at 120 ns'}[label]
        title+=' | '+status
        fig(out,label+'_N_t',title,'Time (ns)','Electron population',[(data.t_ns,data.N,'In-gap electrons N','-'),(data.t_ns,data.collected_anode,'Cumulative anode electrons','--')],True)
        fig(out,label+'_charges_t',title,'Time (ns)','Charge (pC)',[(data.t_ns,data.Qe_pC,'Electronic charge','-'),(data.t_ns,data.Qtot_eventual_pC,'Eventual total charge of generated pairs','--')],True)
        fig(out,label+'_ratio_t',title,'Time (ns)',r'$Q_e/Q_{tot}^{eventual}$',[(data.t_ns,data.ratio,'Hydrodynamic trajectory','-')])
    data=results['free_strong'];mods,fit=models(data,info_all['free_strong']);mods.to_csv(out/'free_reduced_models.csv',index=False);info_all['free_strong']['fit']=fit
    for col,name,ylab,log in [('N','N_z','Electron population',True),('Qe_pC','Qe_z','Electronic charge (pC)',True),('Qtot_eventual_pC','Qtot_z','Eventual total charge (pC)',True),('ratio','ratio_z',r'$Q_e/Q_{tot}^{eventual}$',False)]:
        curves=[(data.z_mm,data[col],'Hydrodynamic trajectory','-')]+[(q.z_mm,q[col],str(k),'--') for k,q in mods.groupby('model',sort=False)]
        fig(out,'free_strong_'+name,'Single free trajectory | 8 kV/cm, R=25 µm, g=6 mm','Electron centroid z (mm)',ylab,curves,log)
    rows=[]
    for E in (750000,800000,850000):
        key=f'E{E}_d2.5_m150';d,info=load(args.charge_root,key);info_all[key]=info;d.to_csv(out/(key+'_trajectory.csv'),index=False)
        assert info['status']=='completed: collection'
        g=info['simulation']['gap_m']*1000
        for frac in (.25,.5,.75):
            val=first_crossing(d,frac*g)
            if val is not None: rows.append(dict(E_kV_cm=E/1e5,voltage_kV=E*g/1e6,stage=f'{frac:g}g',**val))
        rows.append(dict(E_kV_cm=E/1e5,voltage_kV=E*g/1e6,stage='collection complete',**d.iloc[-1].to_dict()))
    hv=pd.DataFrame(rows);hv.to_csv(out/'hv_checkpoints.csv',index=False)
    for col,name,ylab,log in [('N','N','Electron population',True),('Qe_pC','Qe','Electronic charge (pC)',True),('Qtot_eventual_pC','Qtot','Eventual total charge (pC)',True),('ratio','ratio',r'$Q_e/Q_{tot}^{eventual}$',False)]:
        curves=[]
        for stage,q in hv.groupby('stage',sort=False):
            final=stage=='collection complete';values=q.collected_anode if final and col=='N' else q[col]
            label='Anode-collected electrons (final)' if final and col=='N' else stage
            curves.append((q.voltage_kV,values,label,'o--' if final else 'o-'))
        fig(out,'hv_'+name,'Fixed g=2.5 mm, R=300 µm | three archived fields','Gas-gap voltage (kV)',ylab,curves,log)
    (out/'analysis_manifest.json').write_text(json.dumps({'analysis_sha256':digest(Path(__file__)), 'cases':info_all},indent=2,allow_nan=False)+'\n')
    print('Free fit:',fit)
    print(hv[['E_kV_cm','stage','t_ns','N','collected_anode','Qe_pC','Qtot_eventual_pC','ratio','collection_fraction']].to_string(index=False))
    for label,data in results.items(): print(label, 'Npeak',data.N.max(),'last',data.iloc[-1][['t_ns','z_mm','N','Qe_pC','Qtot_eventual_pC','ratio']].to_dict(), 'max ratio',data.ratio.max(), 'min ratio after peak early',data[data.t_ns>10].ratio.min())


if __name__=='__main__': main()
