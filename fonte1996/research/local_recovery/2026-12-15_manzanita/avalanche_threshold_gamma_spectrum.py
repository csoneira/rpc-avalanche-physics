import numpy as np
import matplotlib.pyplot as plt
from scipy.special import wrightomega
from matplotlib.patches import ConnectionPatch
from pathlib import Path

# Schematic stochastic histories, exact deterministic model, illustrative input PDF.
rng = np.random.default_rng(42)
out = Path(__file__).resolve().parent
B, Ns, Ndet = 1.2, 1e6, 300
z0, g = 0.0, 2.8
n_events, p_ext = 25000, 0.15
n_ext = round(n_events*p_ext)
# Effective initial population obtained by extrapolating to z0.
# It is a continuous parameter, not a literal electron count at z0.
# Prescribe a right-skewed illustrative final spectrum, then invert the
# deterministic law to obtain a consistent effective N0 distribution.
# This is a schematic choice, not a prediction of the stochastic dynamics.
pool = 3.2e6 + rng.gamma(shape=2.0, scale=0.65e6, size=50000)
final_sample = pool[pool < 7.5e6][:n_events-n_ext]
assert len(final_sample) == n_events-n_ext
# Keep the median effective N0 close to one electron, as in the earlier plot.
ym, yf = (1.0/Ns)**B, (np.median(final_sample)/Ns)**B
alpha = (np.log(yf/ym)+yf-ym)/(B*g)
y = (final_sample/Ns)**B
n0 = Ns*wrightomega(np.log(y)+y-B*alpha*g)**(1/B)
seeds = np.quantile(n0, [.08, .50, .92])
assert np.all(n0 < Ndet)

def N(z, n):
    y = (np.asarray(n)/Ns)**B
    return Ns*wrightomega(np.log(y)+y+B*alpha*(z-z0))**(1/B)

def transition(n):
    y, yt = (np.asarray(n)/Ns)**B, (Ndet/Ns)**B
    return z0+(np.log(yt/y)+yt-y)/(B*alpha)

zg = N(g, n0)
assert np.allclose(zg, final_sample)
zg_seeds = N(g, seeds)
zt = transition(seeds)
assert np.allclose(N(zt,seeds), Ndet)
assert np.all(zt<g)
# All sampled surviving events reach the threshold before g for this schematic.
assert np.all(transition(n0)<g)
lo, hi = zg.min(), zg.max()
pad = .055*(hi-lo)
lo, hi = lo-pad, hi+pad

fig = plt.figure(figsize=(14.5,6.6))
left, middle, end, right, rightw = .055,.245,.725,.80,.175
bottom, height = .24,.63
hist = fig.add_axes([left,bottom,middle-left,height])
ax = fig.add_axes([middle,bottom,end-middle,height],sharey=hist)
rh = fig.add_axes([right,bottom,rightw,height])
hz = fig.add_axes([left,.145,middle-left,.055],sharex=hist)
az = fig.add_axes([middle,.145,end-middle,.055],sharex=ax)

ax.set_yscale("log")
ax.set_ylim(.012,1.4e7)
ax.set_xlim(-.23,g+.025)
bins=np.geomspace(min(n0.min(),.012),max(n0.max(),10),42)
counts,edges=np.histogram(n0,bins)
assert counts.sum()==len(n0)
bars=hist.barh(edges[:-1],counts,height=np.diff(edges),align="edge",
               alpha=.45,linewidth=0)
hist.set_xlim(max(n_ext,counts.max())*1.1,0)
hz.barh(0,n_ext,height=.62,alpha=.45,linewidth=0)
hz.set_ylim(-.6,.6)
hz.set_yticks([])
hz.text(n_ext*.52,0,f"{100*p_ext:.0f}%",ha="center",va="center",fontsize=10)
hz.set_xlabel("Events / log bin",fontsize=11)
hist.set_title(r"Effective initial population $P(N_0)$"+"\nBack-propagated distribution",fontsize=11,pad=12)
# Independent linear axis for the zoomed final distribution.
rbins=np.linspace(zg.min()/1e6,zg.max()/1e6,38)
rc,re=np.histogram(zg/1e6,rbins)
assert rc.sum()==len(zg)
rh.barh(re[:-1],rc,height=np.diff(re),align="edge",alpha=.45,linewidth=0)
rh.set_ylim(lo/1e6,hi/1e6)
rh.set_xlim(0,rc.max()*1.14)
rh.set_title(r"Final population $P(N(g))$"+"\nSurviving avalanches only",fontsize=11,pad=12)
rh.set_xlabel("Events / bin",fontsize=11)
rh.set_ylabel(r"$N(g)$  ($10^6$ electrons)",fontsize=11)
rh.yaxis.set_label_position("right")
rh.yaxis.tick_right()
rh.grid(axis="y",alpha=.18)
rh.set_axisbelow(True)

# Threshold criterion, not a fixed longitudinal plane.
ax.axhline(Ndet,ls="--",lw=1,alpha=.55)
ax.text(g-.06,Ndet*1.16,r"$N_{\rm det}=300$",ha="right",va="bottom",fontsize=11)
ax.axhline(Ns,ls=":",lw=1.2,alpha=.7)
ax.text(g-.06,Ns*1.12,r"$N_s$",ha="right",va="bottom",fontsize=11)
ax.axvline(z0,ls=":",lw=.8,alpha=.5)
ax.axvline(g,ls="--",lw=1,alpha=.6)
for n,t,ng in zip(seeds,zt,zg_seeds):
    ze=np.linspace(z0,t,118)
    u=ze/t
    walk=np.r_[0,np.cumsum(rng.normal(0,.19,len(u)-1))]
    bridge=walk-u*walk[-1]
    jag=(1-u)**.75*(.65*bridge+rng.normal(0,.22,len(u)))
    early=np.maximum(1,np.rint(np.exp(np.log(Ndet)*u+jag-jag[0]*(1-u))))
    early=np.minimum(early,Ndet-1)
    early[0],early[-1]=1,Ndet
    line,=ax.plot(ze,early,drawstyle="steps-post",lw=1.5,alpha=.9)
    c=line.get_color()
    ax.plot(np.linspace(t,g,400),N(np.linspace(t,g,400),n),lw=2.3,color=c)
    ax.plot(ze,N(ze,n),ls=":",lw=1.35,color=c,alpha=.8)
    ax.plot(t,Ndet,"o",ms=5,color=c,zorder=6)
    ax.plot(z0,n,"o",ms=5,mfc="white",mec=c,zorder=7)
    ax.plot(g,ng,"o",ms=5,color=c,zorder=6)
    hist.axhline(n,ls="--",lw=1,color=c,alpha=.8)
    ax.plot([-.23,z0],[n,n],ls="--",lw=.8,color=c,alpha=.65,zorder=1)
    rh.axhline(ng/1e6,ls="--",lw=1.25,color=c,alpha=.9)

# Extinction histories, positive integer counts followed by an absorbing zero.
dead=[
([0,.045,.10,.15,.20,.25,.29,.34],[1,2,3,2,4,2,1,0]),
([0,.05,.1,.15,.2,.26,.32,.38,.43,.48,.54],[1,2,4,7,5,12,8,4,2,1,0]),
([0,.06,.12,.19,.25,.32,.39,.45,.51,.57,.63,.69],[1,3,5,8,17,26,15,9,5,2,1,0])]
dc=None
for zz,nn in dead:
    zz,nn=np.array(zz),np.array(nn)
    line,=ax.plot(zz,np.r_[nn[:-1],1],drawstyle="steps-post",ls="--",
                  lw=1.2,alpha=.62,color=dc)
    dc=line.get_color()
    az.plot(zz[-1],0,"x",color=dc,ms=6)
    fig.add_artist(ConnectionPatch((zz[-1],1),(zz[-1],0),
        coordsA=ax.transData,coordsB=az.transData,ls="--",lw=.85,
        color=dc,alpha=.65))
az.plot([min(d[0][-1] for d in dead),g],[0,0],ls="--",color=dc,lw=.9,alpha=.35)
az.text(1.0,.22,"Extinction",fontsize=10,va="center")
# Magnification guide: a bracket at g and two straight connector lines.
ax.plot([g,g],[lo,hi],lw=3,alpha=.55,solid_capstyle="butt")
for val in (lo,hi):
    fig.add_artist(ConnectionPatch((g,val),(0,val/1e6),
        coordsA=ax.transData,coordsB=rh.transData,ls="--",lw=.95,
        color="0.45",alpha=.85,clip_on=False))
fig.text((end+right)/2,.91,"Zoom at $z=g$",ha="center",fontsize=10)

# Central shared vertical N axis.
for a in [ax,hist,hz,az,rh]:
    a.spines["top"].set_visible(False)
    a.spines["right"].set_visible(False)
    a.tick_params(labelsize=10)
for a in [hist,ax]:
    a.grid(axis="y",which="major",alpha=.16)
    a.set_axisbelow(True)
    a.tick_params(axis="x",bottom=False,labelbottom=False)
hist.spines["left"].set_visible(False)
hist.tick_params(axis="y",which="both",left=False,labelleft=False)
ax.tick_params(axis="y",which="both",left=True,labelleft=True,direction="in",pad=5)
for tick in ax.yaxis.get_major_ticks():
    tick.set_pad(-7)
    tick.label1.set_horizontalalignment("left")
    tick.label1.set_bbox(dict(facecolor="white",edgecolor="none",pad=.7,alpha=.93))
fig.text(middle,.91,r"$N$",ha="center",fontsize=13)
rh.spines["right"].set_visible(True)
hz.spines["left"].set_visible(False)
az.set_yticks([])
az.set_ylim(-.6,.6)
az.text(.013,.5,"0",transform=az.transAxes,ha="left",va="center",fontsize=10)
az.set_xticks([0,.75,1.5,2.25,g],[r"$z_0$","0.75","1.5","2.25",r"$g$"])
az.set_xlabel(r"Longitudinal position, $z$ (arbitrary units)",fontsize=12)
ax.set_title("Stochastic and deterministic avalanche evolution",fontsize=12,pad=13)
ax.text(.96,.39,r"$\alpha_{\mathrm{eff}}(N)=\alpha^*/[1+(N/N_s)^B]$" + "\n" + rf"$B={B:g}$",
        transform=ax.transAxes,ha="right",va="top",fontsize=11,linespacing=1.5)
ax.annotate("First ionization",xy=(0,1),xytext=(.15,.085),
            arrowprops=dict(arrowstyle="->",lw=.8),fontsize=9)
ax.annotate("Backward extrapolation",xy=(.26,N(.26,seeds[0])),
            xytext=(.78,1.35),arrowprops=dict(arrowstyle="->",lw=.8),fontsize=9)
ax.text(1.13,Ndet*1.35,"Transition at fixed $N$",fontsize=9)
fig.text(.53,.035,"Schematic histories; gamma-shaped final spectrum with consistent back-propagated initial conditions. "
         "Extinction: 15% at N = 0, outside the final zoom.",ha="center",fontsize=10)
for ext in ("png","svg"):
    fig.savefig(out/f"avalanche_threshold_gamma_spectrum.{ext}",dpi=300,bbox_inches="tight")
print(f"alpha*={alpha:.4f}; N0={seeds}; transition z={zt}; final N={zg_seeds}")
plt.show()
