"""Visualize extended Fonte reconstruction through 247 ns, before numerical runaway."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont
out=Path(__file__).resolve().parent
r=np.load(out/'reference_1200_400ns.npz')
keep=r['t']<=247.00001
x=r['x']*1e3;t=r['t'][keep]; E=r['E'][keep]/1e5;h=r['history'][keep]
ne=r['ne'][keep]/(1e6*np.pi*(300e-6)**2);ni=r['ni'][keep]/(1e6*np.pi*(300e-6)**2)
rate=np.exp(np.clip(3e6*(1/7.5e5-1/np.maximum(abs(E)*1e5,1)),-745,30))*(-np.expm1(-abs(E)*1e5/3e4))
front=x[np.argmax(rate*ne,axis=1)]
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,axs=plt.subplots(2,2,figsize=(10.5,6.8),dpi=90); fig.subplots_adjust(left=.085,right=.97,bottom=.09,top=.88,wspace=.31,hspace=.38)
a,b,c,d=axs.flat
colors=[(31,119,180),(255,127,14),(44,160,44),(148,103,189)]
for ax in [a,b]:
 ax.plot([],[],label='Electrons');ax.plot([],[],label='Positive ions',ls='--');ax.legend(frameon=False,loc='upper left',fontsize=9)
 ax.set(xlim=(0,4),xlabel='Position x (mm)');ax.grid(alpha=.15)
a.set(yscale='log',ylim=(1e2,10**np.ceil(np.log10(max(ne.max(),ni.max())))),ylabel=r'Density (cm$^{-3}$)',title='Density (absolute, log scale)')
b.set(ylim=(0,1.08),ylabel='Density / instantaneous peak',title='Density profiles (normalized per frame)')
c.axhline(float(r['Eapp'])/1e5,ls='--',color='.45',lw=1,label='Applied field');c.plot([],[],color='C2',label='Total driving field');c.plot([],[],marker='o',ls='',color='C3',label='Peak impact ionization');c.legend(frameon=False,fontsize=8,loc='upper left');c.set(xlim=(0,4),ylim=(-1.5,110),yscale='symlog',xlabel='Position x (mm)',ylabel='Driving field (kV/cm)',title='Self-consistent axial field');c.set_yscale('symlog',linthresh=10);c.set_yticks([0,5,10,20,50,100],labels=['0','5','10','20','50','100']);c.grid(alpha=.15)
d.plot(t,h[:,2],alpha=.23,color='C4');d.set(xlim=(0,t[-1]),ylim=(0,3e4),xlabel='Time (ns)',ylabel='Electron-induced current (µA)',title='Current evolution');d.set_yscale('symlog',linthresh=10);d.set_yticks([0,10,100,1000,10000],labels=['0','10','100','1000','10000']);d.grid(alpha=.15)
fig.text(.5,.015,'Fixed-radius fluid model; late propagation is mesh-sensitive and not quantitatively validated.',ha='center',fontsize=9)
fig.canvas.draw();base=Image.fromarray(np.asarray(fig.canvas.buffer_rgba()).copy()).convert('RGB'); H=base.height
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
def points(ax,x,y):
 p=ax.transData.transform(np.c_[x,y]);p[:,1]=H-p[:,1];return p
def draw_curve(im,ax,x,y,col,dashed=False):
 mask=np.isfinite(y); box=ax.bbox; left,top,right,bottom=map(int,[box.x0,H-box.y1,box.x1,H-box.y0]); layer=Image.new('RGBA',(right-left+1,bottom-top+1));dr=ImageDraw.Draw(layer)
 # Preserve gaps in the logarithmic profiles.
 for ids in np.split(np.flatnonzero(mask),np.where(np.diff(np.flatnonzero(mask))!=1)[0]+1):
  if len(ids)<2:continue
  p=points(ax,x[ids],y[ids])-[left,top];coords=[tuple(q) for q in p]
  if dashed:
   ds=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
   for i in range(len(p)-1):
    if int(ds[i]/6)%2==0:dr.line([coords[i],coords[i+1]],fill=col+(255,),width=2)
  else:dr.line(coords,fill=col+(255,),width=2)
 im.paste(layer,(left,top),layer)
frames=[];late=[];dur=[]
for k in range(len(t)):
 if k<180 and k%2:continue
 im=base.copy();peak=max(ne[k].max(),ni[k].max(),1.)
 for arr,col,dash in [(ne[k],colors[0],False),(ni[k],colors[1],True)]:
  draw_curve(im,a,x,np.where(arr>=100,arr,np.nan),col,dash);draw_curve(im,b,x,arr/peak,col,dash)
 draw_curve(im,c,x,E[k],colors[2]);draw_curve(im,d,t[:k+1],h[:k+1,2],colors[3]);dr=ImageDraw.Draw(im)
 q=points(d,[t[k]],[h[k,2]])[0];dr.ellipse((q[0]-3,q[1]-3,q[0]+3,q[1]+3),fill=colors[3])
 if k>=180:
  q=points(c,[front[k]],[E[k,np.argmax(rate[k]*ne[k])]])[0];dr.ellipse((q[0]-3,q[1]-3,q[0]+3,q[1]+3),fill=(214,39,40))
 dr.text((im.width/2,20),f'Fonte (1996) reconstruction  |  t = {t[k]:.0f} ns  |  N = {h[k,0]:.3g}',font=font,fill='black',anchor='mm')
 dr.text((im.width/2,40),f'Peak density: {peak:.2e} cm⁻³' +(f'   |   Ionization peak: x = {front[k]:.2f} mm' if k>=180 else ''),font=small,fill='black',anchor='mm')
 if k in [85,220,240,247]:im.save(out/f'preview_{k:03d}.png')
 f=im.quantize(colors=128,method=Image.Quantize.MEDIANCUT);frames.append(f);dur.append(85 if k<180 else 130)
 if k>=180:late.append(f)
frames[0].save(out/'full_evolution_247ns.gif',save_all=True,append_images=frames[1:],duration=dur,loop=0,optimize=False,disposal=2)
late[0].save(out/'streamer_propagation.gif',save_all=True,append_images=late[1:],duration=145,loop=0,optimize=False,disposal=2)
print('saved',len(frames),len(late))
