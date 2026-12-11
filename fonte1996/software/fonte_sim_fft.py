"""Independent SI finite-volume reconstruction of Fonte (1996), doi:10.1109/23.502307.
Not the original implementation. See README for approximations.
"""
import argparse
from pathlib import Path
import numpy as np
from scipy.constants import e, epsilon_0
from scipy.fft import rfft, irfft, next_fast_len

def toeplitz_operator(A):
    """Apply a Toeplitz matrix using a cached circulant embedding."""
    n = len(A); m = next_fast_len(2*n-1)
    embedding = np.zeros(m); embedding[:n] = A[:,0]; embedding[m-n+1:] = A[0,1:][::-1]
    spectrum = rfft(embedding)
    return lambda v: irfft(spectrum*rfft(v,n=m),n=m)[:n]


D=4e-3; R=300e-6; SIGMA=300e-6; X0=-900e-6; NE0=100.
VMAX=5e4; EV=3e4; E0=7.5e5; G0=4e6; C=3.0e6 # V/m, approximate Figure 1 slope
M=1e-6; LAMBDA=500e-6

def minmod(a,b):
    return np.where(a*b>0,np.sign(a)*np.minimum(abs(a),abs(b)),0.)

def simulate(n=400, duration=140., photo='signed', space=True, gain=G0, cfl=.35, Mval=M, law=None):
    dx=D/n; x=(np.arange(n)+.5)*dx
    # Positive driving field = minus physical E_x. Exact integration over each axial cell
    # with radially uniform volumetric density. Includes nearest opposite-sign images.
    def primitive(r): return abs(r)-np.hypot(r,R)
    def K(s):
        r=x[:,None]-s[None,:]
        return -(primitive(r+dx/2)-primitive(r-dx/2))/(2*np.pi*epsilon_0*R**2)
    direct=toeplitz_operator(K(x))
    left=toeplitz_operator(K(-x)[:,::-1])
    right=toeplitz_operator(K(2*D-x)[:,::-1])
    def mat(v): return direct(v)-left(v[::-1])-right(v[::-1])
    rr=x[:,None]-x[None,:]
    rr2=abs(rr) if photo=='symmetric' else rr
    omega=.5*(1-rr2/np.hypot(rr2,R))
    P=toeplitz_operator(Mval*dx/(2*LAMBDA)*omega*np.exp(-abs(rr)/LAMBDA))
    a0=np.log(gain)/D
    if law is None:
        Eapp=1/(1/E0-np.log(a0/(np.log(G0)/D))/C)
        def alpha(field):
            mag=abs(field)
            return a0*np.exp(np.clip(C*(1/Eapp-1/np.maximum(mag,1.)), -745, 30))
    else:
        from gas_law import coefficient, field_for_log_ratio
        q,r=law['q'],law['r']; a_ref=np.log(G0)/D
        Eapp=field_for_log_ratio(np.log(a0/a_ref),E0,q,r)
        def alpha(field): return coefficient(field,E0,a_ref,q,r)
    def drift(field): return np.sign(field)*VMAX*(-np.expm1(-abs(field)/EV))
    vin=drift(Eapp)
    def inflow(t):
        s=(-vin*t-X0)/SIGMA
        return NE0/(SIGMA*np.sqrt(2*np.pi))*max(0.,np.exp(-.5*s*s)-np.exp(-4.5)) if abs(s)<3 else 0.
    def fields(ne,ni): return Eapp+mat(e*(ni-ne)) if space else np.full(n,Eapp)
    def rhs(ne,ni,t):
        E=fields(ne,ni); v=drift(E); rate=alpha(E)*abs(v)
        impact=rate*ne; src=impact+P(impact)
        # Conservative MUSCL upwind flux, no inward flux at anode.
        sl=np.zeros(n); sl[1:-1]=minmod(ne[1:-1]-ne[:-2],ne[2:]-ne[1:-1])
        vf=.5*(v[:-1]+v[1:]); F=np.empty(n+1)
        F[1:-1]=vf*np.where(vf>=0,ne[:-1]+.5*sl[:-1],ne[1:]-.5*sl[1:])
        F[0]=v[0]*(inflow(t) if v[0]>=0 else ne[0]); F[-1]=v[-1]*(ne[-1] if v[-1]>=0 else 0.)
        return -(F[1:]-F[:-1])/dx+src,src,F,E,v,rate
    ne=np.zeros(n); ni=np.zeros(n); t=0.; steps=0; injected=0.; escaped=0.; peak_balance=0.; status='completed'
    times=[]; histories=[]; ens=[]; ins=[]; es=[]
    def record():
        E=fields(ne,ni); v=drift(E)
        times.append(t*1e9); ens.append(ne.copy()); ins.append(ni.copy()); es.append(E.copy())
        histories.append([ne.sum()*dx,ni.sum()*dx,e/D*np.sum(ne*v)*dx*1e6,E.min()/1e5,E.max()/1e5,(np.sum(E)*dx-Eapp*D),injected,escaped, (ni-ne).sum()*dx+injected-escaped])
    record(); next_save=1e-9
    while t<duration*1e-9-1e-18:
        k,l,F,E,v,rate=rhs(ne,ni,t)
        dt=min(cfl*dx/VMAX,.10/max(rate.max(),1.),duration*1e-9-t,next_save-t)
        if dt<1e-16 or max(ne.max(),ni.max())*dx>1e11:
            status='stopped: extreme density or step size'; break
        n1=ne+dt*k; i1=ni+dt*l
        k1,l1,F1,*_=rhs(n1,i1,t+dt)
        new=.5*(ne+n1+dt*k1); newi=.5*(ni+i1+dt*l1)
        if new.min()<-1e-7*max(1.,new.max()) or n1.min()<-1e-7*max(1.,n1.max()):
            status='stopped: positivity failure'; break
        ne=np.maximum(new,0.); ni=np.maximum(newi,0.)
        injected+=dt*.5*(F[0]+F1[0]); escaped+=dt*.5*(F[-1]+F1[-1]); t+=dt; steps+=1
        if t>=next_save-1e-16:
            record(); next_save+=1e-9
    if times[-1]<t*1e9-1e-6: record()
    return dict(x=x,t=np.array(times),ne=np.array(ens),ni=np.array(ins),E=np.array(es),history=np.array(histories),status=status,steps=steps,Eapp=Eapp,n=n,photo=photo,space=space,gain=gain,cfl=cfl)

def save(res,out):
    np.savez_compressed(out,**res)

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--n',type=int,default=400); p.add_argument('--duration',type=float,default=140); p.add_argument('--photo',choices=['signed','symmetric'],default='signed'); p.add_argument('--no-space',action='store_true'); p.add_argument('--gain',type=float,default=G0); p.add_argument('--cfl',type=float,default=.35); p.add_argument('--no-photo',action='store_true'); p.add_argument('--output',default='run.npz'); a=p.parse_args()
    r=simulate(a.n,a.duration,a.photo,not a.no_space,a.gain,a.cfl,0 if a.no_photo else M); save(r,a.output)
    print(r['status'], 'steps',r['steps'],'last ns',r['t'][-1], 'peak current uA',max(r['history'][:,2]),'field range',r['history'][:,3].min(),r['history'][:,4].max())
