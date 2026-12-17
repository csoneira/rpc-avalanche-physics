"""Independent M3 and reduced-variable analysis of persisted modern HV results."""
import argparse,json,hashlib
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.special import expit
from scipy.optimize import least_squares
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from modern_transport import TransportTable

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def slope(tab,E):
    v,_,i,a=tab.interpolator(E);dv,_,di,da=tab.interpolator.derivative()(E)
    return (di-da)/(i-a)-dv/v

def diagnostics(path,pt):
    m=json.loads((path/'run_manifest.json').read_text())
    for k,h in (m['input_sha256']|{'result.npz':m['result_sha256']}).items():
        if sha(path/k)!=h:raise ValueError('checksum mismatch '+k)
    tab=TransportTable(np.loadtxt(path/'transport.csv',delimiter=',',skiprows=1),json.loads((path/'transport.json').read_text()))
    with np.load(path/'result.npz',allow_pickle=False) as r:
        x=r['x'];dx=float(r['dx_m']);E=r['E'];ne=r['ne'];v,D,i,a=tab.evaluate(E);E0=float(r['Eapp']);a0=float(tab.net_per_drift_length(E0));t=r['t_ns'];N=ne.sum(axis=1)*dx;w=ne*abs(v);path_rate=w.sum(axis=1)*dx;net=((i-a)*ne).sum(axis=1)*dx
        F=net/path_rate/a0;cent=(ne@x)*dx/N; head=x[np.argmax(np.cumsum(ne,axis=1)*dx>=.99*N[:,None],axis=1)]
        flux=(np.maximum(-v[:,0],0)+2*D[:,0]/dx)*ne[:,0]+(np.maximum(v[:,-1],0)+2*D[:,-1]/dx)*ne[:,-1]
        loss=flux/np.maximum((i*ne).sum(axis=1)*dx,1e-100)
        avgE=(w*E).sum(axis=1)*dx/path_rate
        # First-order geometry diagnostic from actual field, not a population fit.
        k=(E0-avgE)/N
        return pd.DataFrame(dict(n=pt['n'],E_V_m=E0,t_ns=t,N=N,F=F,alpha0_m_inv=a0,S_m_V=slope(tab,E0),S_ratio=slope(tab,E0)/slope(tab,750000.),centroid_mm=cent*1e3,head99_mm=head*1e3,loss_over_ionization=loss,field_min=E.min(axis=1),mean_field=avgE,k_field_V_m_per_e=k,negative_ions=r['nneg'].sum(axis=1)*dx,escaped=r['escaped'],charge_balance=r['charge_balance_e']))

def select(d,cut):
    q=d[(d.N>=1e4)&(d.centroid_mm>=1)&(d.centroid_mm<=cut)&(d.head99_mm<=3.4)&(d.loss_over_ionization<.01)&(d.field_min>0)&(d.F>0)].copy()
    return q.sort_values('N')

def fit_groups(groups,kind,grid=None):
    def factor(d,p):
        if kind=='N':return 1.
        if kind=='E^-2':return (d.E_V_m.iloc[0]/750000.)**-2
        if kind=='free_p':return (d.E_V_m.iloc[0]/750000.)**p
        return d.S_ratio.iloc[0]
    N=[d.N.to_numpy() if grid is None else grid for d in groups]
    y=np.concatenate([d.F.to_numpy() if grid is None else np.interp(np.log(grid),np.log(d.N),d.F) for d in groups])
    def residual(q):
        p=q[2] if kind=='free_p' else 0.
        nn=np.concatenate([v*factor(d,p) for v,d in zip(N,groups)])
        return expit(-q[1]*(np.log(nn)-q[0]))-y
    init=[np.log(1e8),1];lo=[0,.05];hi=[40,5]
    if kind=='free_p':init.append(-2.);lo.append(-20.);hi.append(20.)
    opt=least_squares(residual,init,bounds=(lo,hi),xtol=1e-13,ftol=1e-13,gtol=1e-13)
    ns,b=np.exp(opt.x[0]),opt.x[1];p=opt.x[2] if kind=='free_p' else (-2. if kind=='E^-2' else (0. if kind=='N' else np.nan))
    return dict(Ns=ns,B=b,p=p,rmse=np.sqrt(np.mean(opt.fun**2)),at_bound=bool(np.any(opt.active_mask)),success=opt.success),lambda n,d:expit(-b*np.log(n*factor(d,p)/ns))

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('run',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args();m=json.loads((a.run/'campaign_manifest.json').read_text());a.output.mkdir(parents=True,exist_ok=False)
    if m['state']=='running':raise ValueError('Campaign is still running')
    for k,h in m['input_sha256'].items():
        if sha(a.run/k)!=h:raise ValueError('Campaign input changed '+k)
    dfs=[diagnostics(a.run/r['raw'],r['simulation']) for r in m['executions'] if r['state'] in ('completed','incomplete') and 'result_sha256' in r];data=pd.concat(dfs,ignore_index=True);data.to_csv(a.output/'diagnostics.csv',index=False)
    rows=[];ind=[];held=[];plotdata=None
    for n,subset in data.groupby('n'):
        for cut in (2.4,2.8,3.0):
            groups=[select(d,cut) for _,d in subset.groupby('E_V_m')];train=[d for d in groups if len(d)>=5 and d.E_V_m.iloc[0]<=800000];test=[d for d in groups if len(d)>=5 and d.E_V_m.iloc[0]>800000]
            if len(train)!=5:continue
            lo=max(d.N.min() for d in train);hi=min(d.N.max() for d in train)
            if lo>=hi:continue
            grid=np.geomspace(lo,hi,100)
            for d in groups:
                if len(d)<5:continue
                f,_=fit_groups([d],'N');ind.append(dict(n=n,cut_mm=cut,E_V_m=d.E_V_m.iloc[0],N_min=d.N.min(),N_max=d.N.max(),F_min=d.F.min(),S_ratio=d.S_ratio.iloc[0],**f))
            for kind in ('N','E^-2','sensitivity','free_p'):
                f,predict=fit_groups(train,kind,grid);cv=[]
                for d in train:
                    _,pred=fit_groups([g for g in train if g is not d],kind,grid);y=np.interp(np.log(grid),np.log(d.N),d.F);cv.extend(pred(grid,d)-y)
                minf=min(np.interp(np.log(grid),np.log(d.N),d.F).min() for d in train)
                rows.append(dict(n=n,cut_mm=cut,model=kind,N_min=lo,N_max=hi,min_training_F=minf,heldout_train_rmse=np.sqrt(np.mean(np.square(cv))),**f))
                for d in test:
                    q=d[(d.N>=lo)&(d.N<=hi)];held.append(dict(n=n,cut_mm=cut,model=kind,E_V_m=d.E_V_m.iloc[0],common_points=len(q),common_rmse=np.sqrt(np.mean((predict(q.N,q)-q.F)**2)) if len(q) else np.nan,full_rmse=np.sqrt(np.mean((predict(d.N,d)-d.F)**2)),min_F=d.F.min()))
                if cut==2.8 and n==data.n.max():
                    if plotdata is None:plotdata=[]
                    plotdata.append((kind,f,groups,grid))
    pd.DataFrame(rows).to_csv(a.output/'collapse_fits.csv',index=False);pd.DataFrame(ind).to_csv(a.output/'independent_fits.csv',index=False);pd.DataFrame(held).to_csv(a.output/'heldout_fields.csv',index=False)
    if plotdata:
        plt.rcParams.update({'font.family':'STIXGeneral','mathtext.fontset':'stix','font.size':10})
        fig,axs=plt.subplots(2,2,figsize=(9,7),sharey=True,layout='constrained');axs=axs.ravel()
        for ax,(kind,f,groups,grid) in zip(axs,plotdata):
            for d in groups:
                if len(d)==0:continue
                e=d.E_V_m.iloc[0];scale=1 if kind=='N' else (e/750000)**-2 if kind=='E^-2' else (e/750000)**f['p'] if kind=='free_p' else d.S_ratio.iloc[0];ax.semilogx(d.N*scale/f['Ns'],d.F,ls='--' if e>800000 else '-',label=f'{e/1e5:g}')
            u=np.geomspace(1e-5,10,500);ax.plot(u,1/(1+u**f['B']),color='k',ls=':',label='M3 fit');ax.set(xlabel={'N':r'$X=N/N_s$','E^-2':r'$X=(N/N_s)(E/E_{ref})^{-2}$','sensitivity':r'$X=(N/N_s)S(E)/S(E_{ref})$','free_p':r'$X=(N/N_s)(E/E_{ref})^p$'}[kind],title=f'{kind}, B={f["B"]:.3f}'+(f', p={f["p"]:.3f}' if kind=='free_p' else ''),ylim=(0,1.04));ax.grid(alpha=.2)
        axs[0].set_ylabel(r'$\alpha^*_{\rm eff}/\alpha^*_0$');axs[-1].legend(title='kV/cm',fontsize=8,ncol=2);fig.suptitle('Synthetic modern transport: central avalanche interval (dashed = held-out fields)');fig.savefig(a.output/'collapse.png',dpi=220);fig.savefig(a.output/'collapse.svg');plt.close(fig)
        fig,ax=plt.subplots(figsize=(7,4.5),layout='constrained');sub=data[data.n==data.n.max()]
        for e,d in sub.groupby('E_V_m'):
            ax.semilogx(d.N,d.F,alpha=.25);q=select(d,2.8);ax.semilogx(q.N,q.F,label=f'{e/1e5:g} kV/cm')
        ax.set(xlabel='Electron population N',ylabel=r'$\alpha^*_{\rm eff}/\alpha^*_0$',title='Synthetic drift–diffusion–attachment sweep',ylim=(-.1,1.6));ax.legend(ncol=2,fontsize=9);ax.grid(alpha=.2);fig.savefig(a.output/'alpha_vs_N.png',dpi=220);fig.savefig(a.output/'alpha_vs_N.svg');plt.close(fig)
    geom=[]
    for (n,E),d in data.groupby(['n','E_V_m']):
        q=select(d,2.8);N=30000.
        if len(q)<2 or not q.N.min()<=N<=q.N.max():continue
        vals={k:float(np.interp(np.log(N),np.log(q.N),q[k])) for k in ('F','k_field_V_m_per_e','centroid_mm','S_m_V','negative_ions')}
        Y=N*vals['k_field_V_m_per_e']*vals['S_m_V'];geom.append(dict(n=n,E_V_m=E,N=N,**vals,Y=Y,first_order_ratio=(1-vals['F'])/Y))
    pd.DataFrame(geom).to_csv(a.output/'geometry_at_30000.csv',index=False)
    if geom:
        fig,axs=plt.subplots(1,2,figsize=(8,3.5),layout='constrained')
        for n,d in pd.DataFrame(geom).groupby('n'):
            axs[0].plot(d.E_V_m/1e5,d.k_field_V_m_per_e,'o-',label=f'{n} cells');axs[1].plot(d.E_V_m/1e5,d.first_order_ratio,'o-',label=f'{n} cells')
        axs[0].set(xlabel='Applied field (kV/cm)',ylabel=r'$k_{field}$ (V/m per electron)');axs[1].set(xlabel='Applied field (kV/cm)',ylabel=r'$(1-F)/(NSk_{field})$');axs[1].axhline(1,ls=':',color='k');axs[0].legend();fig.suptitle(r'Synthetic case: matched population $N=3\times10^4$');fig.savefig(a.output/'geometry.png',dpi=220);fig.savefig(a.output/'geometry.svg');plt.close(fig)
    (a.output/'analysis_manifest.json').write_text(json.dumps({'campaign_manifest_sha256':sha(a.run/'campaign_manifest.json'),'analysis_sha256':sha(__file__),'data_kind':'synthetic_test','train_fields_kV_cm':[7,7.25,7.5,7.75,8],'held_out_fields_kV_cm':[8.25,8.5],'cuts_mm':[2.4,2.8,3.0],'N_min':1e4,'min_centroid_mm':1,'head99_max_mm':3.4,'boundary_loss_limit':.01,'common_log_N_samples':100},indent=2)+'\n')
if __name__=='__main__':main()
