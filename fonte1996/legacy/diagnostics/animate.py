"""Fast, fixed-scale GIF of the archived 1 ns snapshots using Pillow overlays."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont
out=Path(__file__).resolve().parent
r=np.load(out.parent/'fonte1996_sim'/'reference_1200.npz')
x,t,ne,ni,E,h=[r[k] for k in ('x','t','ne','ni','E','history')]
x=x*1e3; E=E/1e5; ne=ne/(1e6*np.pi*(300e-6)**2); ni=ni/(1e6*np.pi*(300e-6)**2)
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,axs=plt.subplots(2,2,figsize=(10,6.6),dpi=90); fig.subplots_adjust(left=.085,right=.97,bottom=.09,top=.88,wspace=.31,hspace=.36)
a,b,c,d=axs.flat
colors=[(31,119,180),(255,127,14),(44,160,44),(148,103,189)]
for ax,log in [(a,True),(b,False)]:
 ax.plot([],[],label='Electrons');ax.plot([],[],label='Positive ions',ls='--');ax.legend(frameon=False,loc='upper left',fontsize=9)
 ax.set(xlim=(0,4),xlabel='Position x (mm)',ylabel=r'Density (cm$^{-3}$)',title='Density (log scale)' if log else 'Density (linear scale)')
 if log: ax.set_yscale('log');ax.set_ylim(1e2,10**np.ceil(np.log10(max(ne.max(),ni.max()))))
 else: ax.set_ylim(0,1.08*max(ne.max(),ni.max()))
 ax.grid(alpha=.15)
c.axhline(float(r['Eapp'])/1e5,ls='--',color='.45',lw=1,label='Applied field');c.plot([],[],color='C2',label='Total driving field');c.legend(frameon=False,fontsize=9);c.set(xlim=(0,4),ylim=(min(-.3,E.min()-.2),max(11,E.max()+.2)),xlabel='Position x (mm)',ylabel='Driving field (kV/cm)',title='Self-consistent axial field');c.grid(alpha=.15)
d.plot(t,h[:,2],alpha=.23,color='C4');d.set(xlim=(0,t[-1]),ylim=(0,1.12*max(h[:,2])),xlabel='Time (ns)',ylabel='Electron-induced current (µA)',title='Current evolution');d.grid(alpha=.15)
fig.canvas.draw(); base=Image.fromarray(np.asarray(fig.canvas.buffer_rgba()).copy()).convert('RGB'); H=base.height
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
# Draw data in display coordinates, clipping each overlay to its axes rectangle.
def points(ax,x,y):
 p=ax.transData.transform(np.c_[x,y]);p[:,1]=H-p[:,1];return p

def draw_curve(im,ax,x,y,col,dashed=False):
 mask=np.isfinite(y); p=points(ax,x[mask],y[mask]);
 if len(p)<2:return
 box=ax.bbox; left,top,right,bottom=map(int,[box.x0,H-box.y1,box.x1,H-box.y0]); layer=Image.new('RGBA',(right-left+1,bottom-top+1)); dr=ImageDraw.Draw(layer);p=p-[left,top]; coords=[tuple(q) for q in p]
 if dashed:
  # dash in display coordinates, using an accumulated arc-length phase
  ds=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];
  for i in range(len(p)-1):
   if int(ds[i]/6)%2==0:dr.line([coords[i],coords[i+1]],fill=col+(255,),width=2)
 else:dr.line(coords,fill=col+(255,),width=2)
 im.paste(layer,(left,top),layer)
frames=[]
for k in range(len(t)):
 im=base.copy()
 for ax,log in [(a,True),(b,False)]:
  draw_curve(im,ax,x,np.where(ne[k]>=100,ne[k],np.nan) if log else ne[k],colors[0]);draw_curve(im,ax,x,np.where(ni[k]>=100,ni[k],np.nan) if log else ni[k],colors[1],True)
 draw_curve(im,c,x,E[k],colors[2]);draw_curve(im,d,t[:k+1],h[:k+1,2],colors[3]);q=points(d,[t[k]],[h[k,2]])[0];dr=ImageDraw.Draw(im);dr.ellipse((q[0]-3,q[1]-3,q[0]+3,q[1]+3),fill=colors[3]);dr.text((im.width/2,23),f'Fonte (1996) reconstruction  |  t = {t[k]:.0f} ns  |  N = {h[k,0]:.3g}',font=font,fill='black',anchor='mm')
 if k==85:im.save(out/'evolution_preview.png')
 frames.append(im.quantize(colors=128,method=Image.Quantize.MEDIANCUT))
frames[0].save(out/'avalanche_evolution.gif',save_all=True,append_images=frames[1:],duration=100,loop=0,optimize=False,disposal=2)
print('saved',len(frames),'frames')
