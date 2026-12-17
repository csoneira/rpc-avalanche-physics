"""Drift-diffusion-reaction extension of Paulo Fonte's 1996 cylinder model.
Separate from the preserved historical solver. Stationary ions, no photons.
"""
import numpy as np
from scipy.constants import e, epsilon_0
from scipy.fft import rfft, irfft, next_fast_len

def toeplitz(c,r):
    n=len(c); m=next_fast_len(2*n-1); a=np.zeros(m); a[:n]=c; a[m-n+1:]=r[1:][::-1]; A=rfft(a)
    return lambda v:irfft(A*rfft(v,n=m),n=m)[:n]


def simulate(table, *, gap_m, radius_m, E_V_m, n, duration_ns,
             seed_N, seed_center_m, seed_sigma_m, space=True, cfl=0.4, save_ns=0.1,
             advection="muscl", virtual_stop_m=None, collect_stop_fraction=1e-6):
    if not (type(n) is int and n >= 3 and 0 < cfl <= .5 and
            gap_m > 0 and radius_m > 0 and E_V_m > 0 and duration_ns > 0 and
            seed_N > 0 and 0 < seed_center_m < gap_m and seed_sigma_m > 0 and save_ns > 0):
        raise ValueError('Invalid experiment')
    if advection not in ('upwind', 'muscl'): raise ValueError('Unknown advection scheme')
    table.evaluate(E_V_m)
    dx = gap_m/n
    x = (np.arange(n)+.5)*dx
    # Same finite-radius, nearest-image kernel as the historical reconstruction.
    def kernel(r):
        def primitive(y): return abs(y)-np.hypot(y, radius_m)
        return -(primitive(r+dx/2)-primitive(r-dx/2))/(2*np.pi*epsilon_0*radius_m**2)
    if space:
        direct=toeplitz(kernel(x-x[0]),kernel(x[0]-x))
        left=toeplitz(kernel(x+x[-1]),kernel(x[0]+x[::-1]))
        right=toeplitz(kernel(x+x[-1]-2*gap_m),kernel(x[0]+x[::-1]-2*gap_m))
        mat=lambda v:direct(v)-left(v[::-1])-right(v[::-1])
    else: mat=None
    # Finite, neutral primary packet inside the gas; no persistent cathode feed.
    u = (x-seed_center_m)/seed_sigma_m
    seed = np.exp(-.5*u*u)*(abs(u)<=3)
    if seed.sum() == 0: raise ValueError('Seed packet not resolved on mesh')
    seed *= seed_N/(seed.sum()*dx)
    y = np.array([seed, seed, np.zeros(n)])  # electrons, positive, negative ions

    def field(y):
        return np.full(n, E_V_m) if mat is None else E_V_m+mat(e*(y[1]-y[0]-y[2]))

    def rhs(y):
        E = field(y); v, D, ion, attach = table.evaluate(E)
        ne = y[0]
        vf = np.r_[v[0], (v[:-1]+v[1:])/2, v[-1]]
        df = np.r_[D[0], (D[:-1]+D[1:])/2, D[-1]]
        left = np.r_[0., ne]; right = np.r_[ne, 0.]
        dist = np.full(n+1, dx); dist[[0, -1]] = dx/2
        # Limited MUSCL or first-order control; central diffusion.
        slope = np.zeros(n)
        if advection == "muscl":
            a, b = np.diff(ne)[:-1], np.diff(ne)[1:]
            slope[1:-1] = np.where(a*b>0, np.sign(a)*np.minimum(abs(a),abs(b)),0.)
        F = (np.maximum(vf, 0)*np.r_[0.,ne+.5*slope] +
             np.minimum(vf, 0)*np.r_[ne-.5*slope,0.] - df*(right-left)/dist)
        Ri, Ra = ion*ne, attach*ne
        k = np.array([-np.diff(F)/dx+Ri-Ra, Ri, Ra])
        factor = 1.5 if advection == "muscl" else 1.
        out = factor*(np.maximum(vf[1:], 0)+np.maximum(-vf[:-1], 0))/dx + (df[1:]/dist[1:]+df[:-1]/dist[:-1])/dx
        limit = min(cfl/max(np.max(out+attach), 1.), .1/max(np.max(ion), 1.))
        return k, F, limit

    t = 0.; escaped = 0.; steps = 0; status = 'completed'
    times=[]; states=[]; fields=[]; losses=[]; charges=[]; ca=cc=qe=0.; peak=seed_N
    def record():
        times.append(t*1e9); states.append(y.copy()); fields.append(field(y)); losses.append(escaped); charges.append([ca,cc,qe])
    record(); end=duration_ns*1e-9; next_save=save_ns*1e-9
    while t < end-1e-18:
        try: k,F,limit = rhs(y)
        except ValueError as exc:
            status='stopped: '+str(exc); break
        dt=min(limit, end-t, next_save-t)
        # SSP RK2; retry on a stage-dependent stability or table-range failure.
        accepted=False
        for _ in range(24):
            if dt < 1e-18: break
            stage=y+dt*k
            if np.isfinite(stage).all() and np.min(stage)>=0:
                try: k2,F2,limit2=rhs(stage)
                except ValueError: pass
                else:
                    trial=.5*(y+stage+dt*k2)
                    if dt<=limit2 and np.isfinite(trial).all() and np.min(trial)>=0:
                        try: table.evaluate(field(trial))
                        except ValueError: pass
                        else: accepted=True; break
            dt*=.5
        if not accepted:
            status='stopped: stage stability or field support'; break
        y=trial; escaped+=.5*dt*(F[-1]-F[0]+F2[-1]-F2[0]); t+=dt; steps+=1
        fav=.5*(F+F2); ca+=dt*fav[-1]; cc-=dt*fav[0]
        qe+=dt*dx*(fav[1:-1].sum()+.5*(fav[0]+fav[-1]))/gap_m
        N=y[0].sum()*dx; peak=max(peak,N)
        if virtual_stop_m is not None and N>0 and (y[0]@x)*dx/N>=virtual_stop_m:
            status='completed: virtual stop'; break
        if virtual_stop_m is None and N<collect_stop_fraction*peak and ca>0:
            status='completed: collection'; break
        if t>=next_save-1e-18:
            record(); next_save+=save_ns*1e-9
    if times[-1]<t*1e9-1e-9: record()
    states=np.array(states); E=np.array(fields); lost=np.array(losses)
    return dict(x=x,t_ns=np.array(times),ne=states[:,0],npos=states[:,1],nneg=states[:,2],E=E,
                escaped=lost,charge_balance_e=(states[:,1]-states[:,0]-states[:,2]).sum(axis=1)*dx-lost,
                status=status,steps=steps,Eapp=E_V_m,dx_m=dx,charge_history=np.array(charges),peak_N=peak)
