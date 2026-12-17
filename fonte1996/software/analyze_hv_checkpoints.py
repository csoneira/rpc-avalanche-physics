"""Decile-resolved HV scan from saved Fonte-derived trajectories, without transport solves."""
import argparse
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from analyze_trajectories import load, first_crossing, digest


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--charge-root', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--case', action='append', required=True)
    a = p.parse_args()
    cases = sorted([load(a.charge_root, k) for k in a.case], key=lambda x: x[1]['simulation']['E_V_m'])
    def fixed(info):
        return {k:v for k,v in info['simulation'].items() if k != 'E_V_m'}, info['transport_sha256']
    if any(fixed(i) != fixed(cases[0][1]) for _,i in cases):
        raise ValueError('HV scan must vary only E_V_m')
    if len({i['simulation']['E_V_m'] for _,i in cases}) != len(cases):
        raise ValueError('Duplicate field')
    g = cases[0][1]['simulation']['gap_m']
    R = cases[0][1]['simulation']['radius_m']
    rows = []
    for d, info in cases:
        E = info['simulation']['E_V_m']
        common = dict(case_id=info['id'], E_kV_cm=E/1e5, voltage_kV=E*g/1000)
        for j in range(1,11):
            frac = j/10
            target = frac*g*1000
            val = first_crossing(d,target)
            status = 'reached' if val is not None else ('starts beyond checkpoint' if d.z_mm.iloc[0]>target else 'not reached')
            rows.append(dict(common,stage=f'{frac:.1f}g',fraction=frac,target_z_mm=target,status=status,**(val or {})))
        final = info['status']=='completed: collection'
        rows.append(dict(common,stage='collection complete',fraction=np.nan,target_z_mm=np.nan,status='reached' if final else 'incomplete',**(d.iloc[-1].to_dict() if final else {})))
    a.output.mkdir(parents=True,exist_ok=False)
    hv = pd.DataFrame(rows)
    hv.to_csv(a.output/'hv_checkpoints.csv',index=False)
    for col,name,ylab,log in [('N','N','Electron population',True),('Qe_pC','Qe','Electronic charge (pC)',True),('Qtot_eventual_pC','Qtot','Eventual total charge (pC)',True),('ratio','ratio',r'$Q_e/Q_{tot}^{eventual}$ (%)',False)]:
        fig, ax = plt.subplots(figsize=(8,4.9),layout='constrained')
        for stage,q in hv.groupby('stage',sort=False):
            final = stage=='collection complete'
            values = q.collected_anode if final and col=='N' else q[col]
            if col=='ratio': values=100*values
            if log: values=values.where(values>0)
            if not np.isfinite(values).any(): continue
            label = 'Collected electrons (final)' if final and col=='N' else ('Final collection' if final else stage)
            ax.plot(q.voltage_kV,values,'s--' if final else 'o-',label=label,linewidth=2 if final else 1.4,markersize=4)
        if log: ax.set_yscale('log')
        ax.set(title=f'Fixed gap {g*1000:g} mm, radius {R*1e6:g} µm',xlabel='Gas-gap voltage (kV)',ylabel=ylab)
        ax.set_xticks(sorted(hv.voltage_kV.unique()));ax.grid(alpha=.22);ax.legend(loc='center left',bbox_to_anchor=(1.01,.5),fontsize=9)
        fig.savefig(a.output/f'hv_{name}.png',dpi=180);fig.savefig(a.output/f'hv_{name}.svg');plt.close(fig)
    (a.output/'analysis_manifest.json').write_text(json.dumps(dict(analysis_sha256=digest(Path(__file__)), helper_sha256=digest(Path(__file__).with_name('analyze_trajectories.py')), fractions=[j/10 for j in range(1,11)],cases=[i for _,i in cases]),indent=2,allow_nan=False)+'\n')
    print(hv.pivot(index='stage',columns='E_kV_cm',values='ratio')*100)
    print(hv.groupby(['stage','status']).size().to_string())


if __name__=='__main__': main()
