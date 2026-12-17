"""Held-out field diagnostics from previously stored runs, no solver imports."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from field_patterns import load
from workflow import sha256,write_json

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('training',type=Path);p.add_argument('holdout',type=Path);p.add_argument('refined',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=False)
    models=pd.read_csv(a.training/'analysis/patterns/collapse_window_sensitivity.csv').query('mesh==1200 and centroid_max_mm==2.8');best=models[models.model=='free_p'].iloc[0];rows=[];mesh=[];train=load(a.training);holdout=load(a.holdout);fine=load(a.refined)
    for e,q in train+holdout:
        core=q[q.centroid_mm<=2.8];
        for _,m in models.iterrows():
            for name,d in [('central_all',core),('training_population_support',core[(core.N>=m.N_min)&(core.N<=m.N_max)])]:
                x=d.N/m.Ns_ref*(e/7.5)**m.p;f=1/(1+x**m.B);err=f-d.alpha_impact_over_alpha0
                rows.append(dict(field_kV_cm=e,role='training_field' if e<=8 else 'held_out_field',model=m.model,window=name,points=len(d),Nmax=d.N.max(),min_F=d.alpha_impact_over_alpha0.min(),rmse=np.sqrt(np.mean(err**2)),max_abs_error=max(abs(err)) if len(d) else np.nan))
    for (e,q),(_,r) in zip(holdout,fine):
        m=q.merge(r,on='t_ns',suffixes=('_coarse','_fine'));core=m[(m.centroid_mm_coarse<=2.8)&(m.centroid_mm_fine<=2.8)]
        mesh.append(dict(field_kV_cm=e,core_max_abs_delta_F=abs(core.alpha_impact_over_alpha0_coarse-core.alpha_impact_over_alpha0_fine).max(),coarse_min_F=q.alpha_impact_over_alpha0.min(),fine_min_F=r.alpha_impact_over_alpha0.min()))
    pd.DataFrame(rows).to_csv(a.output/'heldout_predictions.csv',index=False);pd.DataFrame(mesh).to_csv(a.output/'mesh_comparison.csv',index=False)
    plt.rcParams.update({'font.family':'STIXGeneral','mathtext.fontset':'stix','font.size':11,'axes.labelsize':12,'legend.fontsize':10})
    fig,ax=plt.subplots(figsize=(7,4.6),layout='constrained')
    for e,q in train+holdout:
        d=q[q.centroid_mm<=2.8];X=d.N/best.Ns_ref*(e/7.5)**best.p
        ax.semilogx(X,d.alpha_impact_over_alpha0,'o' if e>8 else '-',ms=3,lw=1.6,label=f'{e:g} kV/cm'+(' (held out)' if e>8 else ''))
    xx=np.geomspace(1e-5,1.3,300);ax.semilogx(xx,1/(1+xx**best.B),'--',lw=1.5,label='M3 fitted to weak suppression')
    ax.set(xlabel=r'$X=(N/N_{s,\mathrm{ref}})(E/E_{\mathrm{ref}})^p$',ylabel=r'$\alpha_{\mathrm{eff}}/\alpha_0$',ylim=(.48,1.015));ax.legend(loc='lower left',ncol=2);ax.grid(alpha=.15);ax.text(.98,.95,r'$x_e\leq 2.8\ \mathrm{mm}$',transform=ax.transAxes,ha='right',va='top')
    for ext in ['png','svg']:fig.savefig(a.output/f'heldout_collapse.{ext}',dpi=250,bbox_inches='tight')
    plt.close(fig)
    write_json(a.output/'analysis_manifest.json',dict(inputs={str(r):sha256(r/'run_manifest.json') for r in [a.training,a.holdout,a.refined]},training_fit_sha256=sha256(a.training/'analysis/patterns/collapse_window_sensitivity.csv'),source_sha256=sha256(__file__)))
if __name__=='__main__':main()
