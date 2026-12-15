"""Synchronized-time confined/remote electrode comparison; no transport solve.
Scientific foundation: Paulo Fonte (1996), DOI 10.1109/23.502307.
"""
import argparse, hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.constants import e, epsilon_0
from scipy.fft import rfft, irfft, next_fast_len
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
K=e*1e12; G=2.5e-3

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def toeplitz(c,r):
 n=len(c);m=next_fast_len(2*n-1);a=np.zeros(m);a[:n]=c;a[m-n+1:]=r[1:][::-1];A=rfft(a)
 return lambda v:irfft(A*rfft(v,n=m),n=m)[:n]
def load(root,rec):
 raw=root/rec['raw'];s=rec['simulation'];g=s['gap_m'];pad=rec['padding_mm']/1000
 if sha(raw)!=rec['sha256']:raise ValueError('raw checksum mismatch')
 with np.load(raw,allow_pickle=False) as r:
  x,t,dx=r['x'],r['t_ns'],float(r['dx_m']);ne,pos,neg,E=(r[k] for k in ('ne','npos','nneg','E'));N,P,A=(a.sum(1)*dx for a in (ne,pos,neg));ca,cc,qe=r['charge_history'].T
  z=np.divide(ne@x*dx,N,out=np.full_like(N,np.nan),where=N>0)-pad
  # Reweight the accumulated electron path to the SAME virtual detector g.
  Qe=qe*K*g/G;Qt=(P-cc)*K
  # Electrode contribution in the historical nearest-image approximation.
  R=s['radius_m'];prim=lambda y:abs(y)-np.hypot(y,R)
  kern=lambda y:-(prim(y+dx/2)-prim(y-dx/2))/(2*np.pi*epsilon_0*R**2)
  L=toeplitz(kern(x+x[-1]),kern(x[0]+x[::-1]));U=toeplitz(kern(x+x[-1]-2*g),kern(x[0]+x[::-1]-2*g))
  img=np.array([-L(q[::-1])-U(q[::-1]) for q in e*(pos-ne-neg)])
  weighted_img=np.divide((ne*abs(img)).sum(1)*dx,N,out=np.full_like(N,np.nan),where=N>0)/s['E_V_m']
  balance=np.max(abs(P-N-A-ca-cc)/np.maximum(P,1));moment=np.max(abs(((ne-pos+neg)@x)*dx/g+ca-qe))/max(1,np.max(abs(qe)))
  head=x[np.minimum((np.cumsum(ne,axis=1)<.99*ne.sum(1)[:,None]).sum(1),len(x)-1)]-pad
  F=E.min(1);vcent=np.gradient(z,t*1e-9);growth=np.gradient(np.log(np.maximum(N,1e-300)),t*1e-9)/np.where(vcent>0,vcent,np.nan)
  df=pd.DataFrame(dict(t_ns=t,z_mm=z*1000,N=N,Npos=P,Nneg=A,anode_e=ca,cathode_e=cc,Qe_pC=Qe,Qtot_pC=Qt,ratio=Qe/Qt,image_rel=weighted_img,Emin=F,head_mm=head*1000,growth_per_mm=growth/1000,boundary_fraction=(ca+cc)/np.maximum(P,1)))
  # Only valid before collection and field reversal; growth derivative also recorded unmasked.
  df['growth_free_per_mm']=df.growth_per_mm.where((df.boundary_fraction<1e-6)&(df.Emin>0)&(N>0))
 return df,dict(balance_relative=float(balance),moment_relative=float(moment),max_image_rel=float(np.nanmax(weighted_img)))
def interpolate(d,t):
 if t<d.t_ns.iloc[0]-1e-9 or t>d.t_ns.iloc[-1]+1e-9:return None
 a={k:float(np.interp(t,d.t_ns,d[k])) for k in d.columns};a['t_ns']=float(t);a['ratio']=a['Qe_pC']/a['Qtot_pC'];return a
def crossing(d,z):
 a=d.z_mm.to_numpy();hits=np.flatnonzero((a[:-1]<z)&(a[1:]>=z))
 if not len(hits):return None
 j=hits[0];return float(d.t_ns.iloc[j]+(z-a[j])/(a[j+1]-a[j])*(d.t_ns.iloc[j+1]-d.t_ns.iloc[j]))
def graph(out,name,xlabel,ylabel,curves,log=False,title=''):
 fig,ax=plt.subplots(figsize=(8,4.7),layout='constrained')
 for x,y,label,style in curves:
  y=np.asarray(y,dtype=float);y=np.where(y>0,y,np.nan) if log else y
  ax.plot(x,y,style,label=label)
 if log:ax.set_yscale('log')
 ax.set(xlabel=xlabel,ylabel=ylabel,title=title);ax.grid(alpha=.22);ax.legend(fontsize=9);fig.savefig(out/(name+'.png'),dpi=175);fig.savefig(out/(name+'.svg'));plt.close(fig)
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();root=a.root;out=a.output;out.mkdir(parents=True,exist_ok=False)
 m=json.loads((root/'manifest_all.json').read_text());
 for name,h in m['input_sha256'].items():
  if sha(root/name)!=h:raise ValueError('input changed: '+name)
 gas=np.loadtxt(root/'transport.csv',skiprows=1,delimiter=',');recs={(r['simulation']['E_V_m'],r['padding_mm'],r['mesh_per_mm']):r for r in m['executions']};data={};summ=[]
 for key,r in recs.items():
  d,checks=load(root,r);data[key]=d;d.to_csv(out/(r['id']+'.csv'),index=False);summ.append(dict(id=r['id'],E_kV_cm=key[0]/1e5,pad_mm=key[1],mesh_per_mm=key[2],status=r['status'],last_ns=r['last_ns'],remaining_fraction=r['remaining_fraction'],**checks))
 pd.DataFrame(summ).to_csv(out/'outcomes.csv',index=False)
 rows=[];pairs=[];remote_checks=[];refine=[]
 fields=sorted({E for E,pad,mesh in data if pad==0 and mesh==150})
 quantities=[('N','Electron population',True),('Qe_pC','Electronic charge (pC)',True),('Qtot_pC','Eventual total charge (pC)',True),('ratio','Charge ratio (%)',False)]
 for E in fields:
  if (E,5,150) not in data:continue
  c,f=data[E,0,150],data[E,5,150];alpha_row=gas[gas[:,0]==E][0];alpha=(alpha_row[3]-alpha_row[4])/alpha_row[1]/1000
  if not np.allclose([c.N.iloc[0],c.z_mm.iloc[0]],[f.N.iloc[0],f.z_mm.iloc[0]],rtol=1e-10,atol=1e-12):raise ValueError('seed mismatch')
  times=c.t_ns[c.t_ns<=f.t_ns.iloc[-1]+1e-9].to_numpy();cf=pd.DataFrame([interpolate(c,t) for t in times]);ff=pd.DataFrame([interpolate(f,t) for t in times]);sync=pd.concat([cf.add_prefix('conf_'),ff.add_prefix('free_')],axis=1);sync.to_csv(out/f'paired_E{E}.csv',index=False)
  for stage,target in [(f'{j/10:.1f}g',j/10*G*1000) for j in range(1,11)]+[('final collection',None)]:
   t=(float(c.t_ns.iloc[-1]) if recs[E,0,150]['status']=='completed: collection' else None) if target is None else crossing(c,target)
   ca=interpolate(c,t) if t is not None else None;fa=interpolate(f,t) if t is not None else None
   row=dict(E_kV_cm=E/1e5,voltage_kV=E*G/1000,alpha0_per_mm=alpha,stage=stage,t_ns=t,conf_status='reached' if ca else 'not reached or incomplete',free_status='matched' if fa else 'unavailable')
   for name,v in [('conf',ca),('free',fa)]:
    if v:row.update({name+'_'+k:v[k] for k in ('N','anode_e','z_mm','Qe_pC','Qtot_pC','ratio','image_rel','boundary_fraction')})
   rows.append(row)
  # Checkpoint curves are indexed by confined position, not independently by free position.
  if E in (700000,750000,800000,850000,900000,950000):
   for col,ylab,log in quantities+[('growth_free_per_mm','Growth coefficient (1/mm)',False),('z_mm','Centroid position (mm)',False)]:
    mult=100 if col=='ratio' else 1
    graph(out,f'E{E}_{col}_z','Confined centroid z (mm)',ylab,[(cf.z_mm,cf[col]*mult,'Confined, paired times','-'),(cf.z_mm,ff[col]*mult,'Remote, same times','--')],log,f'{E/1e5:g} kV/cm | g=2.5 mm, R=100 µm')
    if col in ('N','ratio'):graph(out,f'E{E}_{col}_t','Time (ns)',ylab,[(c.t_ns,c[col]*mult,'Confined','-'),(f.t_ns,f[col]*mult,'Remote','--')],log,f'{E/1e5:g} kV/cm | full stored histories')
  # Compare remote boundary distance and mesh at exact confined decile times.
  for k,other,base,rowsout in [('distance',(E,10,150),(E,5,150),remote_checks),('conf_mesh',(E,0,300),(E,0,150),refine),('free_mesh',(E,5,300),(E,5,150),refine)]:
   if other not in data:continue
   for j in range(1,10):
    t=crossing(c,j/10*G*1000)
    if t is None:continue
    b,v=interpolate(data[base],t),interpolate(data[other],t)
    if not b or not v:continue
    rowsout.append(dict(E_kV_cm=E/1e5,stage=j/10,check=k,t_ns=t,**{col+'_relative_change':(v[col]-b[col])/b[col] if b[col]!=0 else np.nan for col,_,_ in quantities},image_base=b['image_rel'],image_other=v['image_rel']))
 hv=pd.DataFrame(rows);hv.to_csv(out/'hv_synchronized_deciles.csv',index=False);pd.DataFrame(remote_checks).to_csv(out/'remote_distance_checks.csv',index=False);pd.DataFrame(refine).to_csv(out/'mesh_checks.csv',index=False)
 for col,ylab,log in quantities:
  fig,ax=plt.subplots(figsize=(9,5.5),layout='constrained')
  for stage,q in hv.groupby('stage',sort=False):
   if stage in ('1.0g','final collection'):continue
   mult=100 if col=='ratio' else 1
   y=q['conf_'+col]*mult;z=q['free_'+col]*mult
   if log:y=y.where(y>0);z=z.where(z>0)
   if not np.isfinite(y).any():continue
   line=ax.plot(q.voltage_kV,y,'o-',label=stage,ms=3,lw=1.3)[0];ax.plot(q.voltage_kV,z,'--',color=line.get_color(),lw=1.2)
  if log:ax.set_yscale('log')
  ax.set(xlabel='Confined gas-gap voltage (kV)',ylabel=ylab,title='Solid: confined; dashed: remote at the same time');ax.grid(alpha=.22);ax.legend(loc='center left',bbox_to_anchor=(1,.5),fontsize=8,title='Confined position');fig.savefig(out/f'hv_{col}.png',dpi=180);fig.savefig(out/f'hv_{col}.svg');plt.close(fig)
  q=hv[hv.stage=='final collection'];
  if col=='N':graph(out,'hv_final_N','Confined gas-gap voltage (kV)','Electron count',[(q.voltage_kV,q.conf_anode_e,'Confined cumulative collected electrons','o-'),(q.voltage_kV,q.free_N,'Remote population at same time','s--')],True,'Only completed confined cases; remote must remain available')
  else:graph(out,'hv_final_'+col,'Confined gas-gap voltage (kV)',ylab,[(q.voltage_kV,q['conf_'+col]*(100 if col=='ratio' else 1),'Confined final charge','o-'),(q.voltage_kV,q['free_'+col]*(100 if col=='ratio' else 1),'Remote charge-equivalent at same time','s--')],log,'Only completed confined cases; remote must remain available')
 print(hv[hv.stage.isin(['0.5g','0.9g','final collection'])][['E_kV_cm','stage','conf_status','free_status','t_ns','conf_N','free_N','conf_ratio','free_ratio']].to_string(index=False))
 print(pd.DataFrame(summ).groupby(['pad_mm','status']).size());print('distance checks',pd.DataFrame(remote_checks).select_dtypes(include="number").abs().max().to_dict() if remote_checks else {})
 (out/'analysis_manifest.json').write_text(json.dumps(dict(input_manifest_sha256=sha(root/'manifest_all.json'),analysis_sha256=sha(Path(__file__)),paired_position='confined_centroid_at_identical_time',weighting_gap_m=G,source_data_kind='synthetic_test',fractions=[j/10 for j in range(1,11)]),indent=2)+'\n')
if __name__=='__main__':main()
