"""Experimental axisymmetric drift–diffusion–Poisson extension of Fonte (1996).
Independent implementation; DOI 10.1109/23.502307. SI units, physical E.
Uniform gas, isotropic synthetic diffusion D_T=D_L, stationary ions.
"""
from dataclasses import dataclass
import numpy as np
from scipy.constants import e, epsilon_0
from scipy.fft import dst, idst


@dataclass(frozen=True)
class Mesh:
    """Uniform cell-centred r,z mesh; axisymmetric annular cell volumes."""
    nr: int
    nz: int
    radius_m: float
    gap_m: float

    def __post_init__(self):
        if (type(self.nr) is not int or type(self.nz) is not int or
                min(self.nr, self.nz) < 3 or not np.isfinite([self.radius_m, self.gap_m]).all()
                or min(self.radius_m, self.gap_m) <= 0):
            raise ValueError('Invalid axisymmetric mesh')

    @property
    def dr(self):
        return self.radius_m / self.nr

    @property
    def dz(self):
        return self.gap_m / self.nz

    @property
    def r_faces(self):
        return np.arange(self.nr + 1) * self.dr

    @property
    def r(self):
        return (np.arange(self.nr) + .5) * self.dr

    @property
    def z(self):
        return (np.arange(self.nz) + .5) * self.dz

    @property
    def area(self):
        return np.pi * np.diff(self.r_faces**2)[:, None]

    @property
    def volume(self):
        return self.area * self.dz

    def integral(self, a):
        return float(np.sum(a * self.volume))

    def divergence(self, fr, fz):
        return (np.diff(fr * self.r_faces[:, None], axis=0) /
                (self.r[:, None] * self.dr) + np.diff(fz, axis=1) / self.dz)


class Poisson:
    """Invert -Laplace using axial DST-II and pre-factored radial tridiagonals.

    Perturbation potential zero on both electrodes and outer radial wall;
    symmetry (zero radial flux) at the axis. Applied potential Eapp*z.
    Exact inversion of the cell-centred finite-volume operator, not of a
    continuum or unbounded radial domain. O(nr*nz) work apart from FFTs.
    """
    def __init__(self, mesh):
        self.mesh = m = mesh
        low = m.r_faces[:-1] / (m.r * m.dr**2)
        high = m.r_faces[1:] / (m.r * m.dr**2)
        # Half-cell Dirichlet face at outer radius.
        diag = low + high
        diag[-1] += high[-1]
        eig = 4 * (np.sin(np.pi * np.arange(1, m.nz + 1) / (2*m.nz)) / m.dz)**2
        self.lower = -low
        self.invdiag = np.empty((m.nr, m.nz))
        self.upper = np.zeros_like(self.invdiag)
        for j in range(m.nr):
            d = diag[j] + eig
            if j:
                d -= self.lower[j] * self.upper[j-1]
            self.invdiag[j] = 1/d
            if j < m.nr-1:
                self.upper[j] = -high[j] * self.invdiag[j]

    def solve(self, rho):
        m = self.mesh
        rho = np.asarray(rho, dtype=float)
        if rho.shape != (m.nr, m.nz) or not np.isfinite(rho).all():
            raise ValueError('Invalid charge density')
        x = dst(rho/epsilon_0, type=2, axis=1, norm='ortho')
        x[0] *= self.invdiag[0]
        for j in range(1, m.nr):
            x[j] = (x[j]-self.lower[j]*x[j-1])*self.invdiag[j]
        for j in range(m.nr-2, -1, -1):
            x[j] -= self.upper[j]*x[j+1]
        return idst(x, type=2, axis=1, norm='ortho')

    def field_faces(self, u, Eapp):
        """Physical electric field; -Eapp along z in the neutral limit."""
        m = self.mesh
        er = np.zeros((m.nr+1, m.nz))
        ez = np.empty((m.nr, m.nz+1))
        er[1:-1] = -np.diff(u, axis=0)/m.dr
        er[-1] = 2*u[-1]/m.dr
        ez[:, 1:-1] = -np.diff(u, axis=1)/m.dz
        ez[:, 0] = -2*u[:, 0]/m.dz
        ez[:, -1] = 2*u[:, -1]/m.dz
        ez -= Eapp
        return er, ez


def neutral_seed(mesh, count, z0, sigma_r, sigma_z):
    """Finite Gaussian, truncated at three sigma in r and z, normalized."""
    if (not np.isfinite([count, z0, sigma_r, sigma_z]).all() or
            min(count, sigma_r, sigma_z) <= 0 or
            z0-3*sigma_z < 0 or z0+3*sigma_z > mesh.gap_m or
            3*sigma_r > mesh.radius_m):
        raise ValueError('Seed must fit inside the gas domain')
    rr = mesh.r[:, None]/sigma_r
    zz = (mesh.z[None, :]-z0)/sigma_z
    ne = np.exp(-.5*(rr**2+zz**2))*((rr <= 3)&(abs(zz) <= 3))
    total = mesh.integral(ne)
    if total <= 0:
        raise ValueError('Unresolved seed')
    ne *= count/total
    return np.array([ne, ne, np.zeros_like(ne)])


def _face_flux(n, v, D, h, axis, symmetric_low=False, advection="upwind"):
    """Donor-cell or minmod MUSCL advection, centred two-point diffusion.

    Zero exterior density; zero slopes in the two end cells. Interior
    reconstructed donor densities lie in [0, 1.5*n] for nonnegative n.
    Return flux and conservative upper bounds on outgoing coefficients.
    """
    n, v, D = (np.moveaxis(a, axis, 0) for a in (n, v, D))
    vf = np.concatenate((v[:1], .5*(v[:-1]+v[1:]), v[-1:]), axis=0)
    df = np.concatenate((2*D[:1], .5*(D[:-1]+D[1:]), 2*D[-1:]), axis=0)/h
    zero = np.zeros_like(n[:1])
    left = np.concatenate((zero, n), axis=0)
    right = np.concatenate((n, zero), axis=0)
    if symmetric_low:
        vf[0] = df[0] = 0
    a, b = np.maximum(vf, 0)+df, np.maximum(-vf, 0)+df
    flux = a*left-b*right
    if advection == "muscl":
        # Reconstruct advection only, never the diffusive gradient. The
        # half-slope is bounded by half the donor density, so the existing
        # positivity CFL can be extended with a factor 1.5 on advection.
        slope = np.zeros_like(n)
        dl, dr = n[1:-1]-n[:-2], n[2:]-n[1:-1]
        slope[1:-1] = np.where((np.sign(dl) == np.sign(dr)),
                               np.sign(dl)*np.minimum(abs(dl), abs(dr)), 0.)
        left_delta = np.concatenate((zero, .5*slope), axis=0)
        right_delta = np.concatenate((-.5*slope, zero), axis=0)
        flux += np.maximum(vf, 0)*left_delta + np.minimum(vf, 0)*right_delta
        a += .5*np.maximum(vf, 0)
        b += .5*np.maximum(-vf, 0)
    return tuple(np.moveaxis(x, 0, axis) for x in (flux, a[1:], b[:-1]))


class Avalanche:
    """Conservative explicit SSPRK2 transport with quasi-static Poisson solves.

    Table uses flux speed, isotropic diffusion and temporal reaction rates.
    No anisotropic diffusion claim. Electron losses tracked on three walls.
    """
    def __init__(self, mesh, table, Eapp, *, space=True, cfl=.4, advection="upwind"):
        if not np.isfinite([Eapp, cfl]).all() or Eapp < 0 or not 0 < cfl <= .5:
            raise ValueError('Invalid field or CFL')
        if advection not in ("upwind", "muscl"):
            raise ValueError("Unknown advection scheme")
        self.advection = advection
        table.evaluate(Eapp)
        self.mesh, self.table, self.Eapp = mesh, table, Eapp
        self.space, self.cfl = space, cfl
        self.poisson = Poisson(mesh) if space else None

    def rhs(self, y, *, track_charge=False):
        m = self.mesh
        ne = y[0]
        if self.space:
            u = self.poisson.solve(e*(y[1]-y[2]-ne))
            er, ez = self.poisson.field_faces(u, self.Eapp)
            Er, Ez = .5*(er[:-1]+er[1:]), .5*(ez[:, :-1]+ez[:, 1:])
        else:
            Er, Ez = np.zeros_like(ne), np.full_like(ne, -self.Eapp)
        mag = np.hypot(Er, Ez)
        speed, D, ion, attach = self.table.evaluate(mag)
        mobility = np.divide(speed, mag, out=np.zeros_like(speed), where=mag>0)
        fr, ar, br = _face_flux(ne, -mobility*Er, D, m.dr, 0, True, self.advection)
        fz, az, bz = _face_flux(ne, -mobility*Ez, D, m.dz, 1, advection=self.advection)
        Ri, Ra = ion*ne, attach*ne
        out = ((ar*m.r_faces[1:, None]+br*m.r_faces[:-1, None]) /
               (m.r[:, None]*m.dr) + (az+bz)/m.dz + attach)
        limit = min(self.cfl/max(float(out.max()), 1.), .1/max(float(ion.max()), 1.))
        losses = np.array([-np.sum(fz[:, :1]*m.area), np.sum(fz[:, -1:]*m.area),
                           np.sum(fr[-1])*2*np.pi*m.radius_m*m.dz])
        rates = np.array([-m.divergence(fr, fz)+Ri-Ra, Ri, Ra])
        if not track_charge:
            return rates, losses, limit
        # Ideal planar weighting w=z/g. Integrate the actual signed axial
        # flux with half-cell distances at electrode faces. The radial wall
        # has zero radial weighting gradient, but escaped charge carries w.
        axial = (np.sum(fz[:, 1:-1]*m.area) +
                 .5*np.sum((fz[:, :1]+fz[:, -1:])*m.area))*m.dz/m.gap_m
        side = np.sum(fr[-1]*(m.z/m.gap_m))*2*np.pi*m.radius_m*m.dz
        return rates, losses, limit, np.array([axial, side])

    def advance(self, initial, duration_s, *, max_steps=100000, track_charge=False):
        """Bounded time integration; return final state, losses and status.

        No clipping or extrapolation; invalid stage retries halve dt. Incomplete
        trajectories are explicit. Initial ions may be nonneutral in controls.
        """
        m = self.mesh
        y = np.array(initial, dtype=float, copy=True)
        if (y.shape != (3, m.nr, m.nz) or not np.isfinite(y).all() or
                np.min(y) < 0 or not np.isfinite(duration_s) or duration_s <= 0 or
                type(max_steps) is not int or max_steps < 1):
            raise ValueError('Invalid integration inputs')
        t, steps, loss, status = 0., 0, np.zeros(3), 'completed'
        initial_charge = m.integral(y[1]-y[2]-y[0])
        signal = np.zeros(2) if track_charge else None
        def evaluate(state):
            return self.rhs(state, track_charge=True) if track_charge else self.rhs(state)
        # Validate even the initial state against transport support.
        while t < duration_s and steps < max_steps:
            try:
                first = evaluate(y)
                k, f, limit = first[:3]
            except ValueError as exc:
                status = 'stopped: '+str(exc)
                break
            dt = min(limit, duration_s-t)
            accepted = False
            for _ in range(24):
                # A round-off-sized final remainder is not a failed
                # stability retry: permit that exact final step.
                if (dt < 1e-18 and dt != duration_s-t) or t+dt == t:
                    break
                stage = y+dt*k
                if np.isfinite(stage).all() and np.min(stage) >= 0:
                    try:
                        second = evaluate(stage)
                        k2, f2, limit2 = second[:3]
                    except ValueError:
                        pass
                    else:
                        trial = .5*(y+stage+dt*k2)
                        if dt <= limit2 and np.isfinite(trial).all() and np.min(trial) >= 0:
                            # Check final support without an extra solve per step:
                            # the next iteration checks it before advancing. At
                            # end, explicitly check it below before claiming success.
                            accepted = True
                            break
                dt *= .5
            if not accepted:
                status = 'stopped: stage stability or field support'
                break
            y = trial
            loss += .5*dt*(f+f2)
            if track_charge:
                signal += .5*dt*(first[3]+second[3])
            t += dt
            steps += 1
            if duration_s-t <= 4*np.spacing(duration_s):
                t = duration_s
        if status == 'completed':
            if t < duration_s:
                status = 'stopped: step budget'
            else:
                try:
                    self.rhs(y)
                except ValueError as exc:
                    status = 'stopped: final '+str(exc)
        N = m.integral(y[0])
        result = dict(state=y, time_s=t, steps=steps, status=status, losses_e=loss,
                    N=N, R_rms_m=np.sqrt(m.integral(y[0]*m.r[:, None]**2)/N) if N>0 else np.nan,
                    z_centroid_m=m.integral(y[0]*m.z[None, :])/N if N>0 else np.nan,
                    charge_residual_e=m.integral(y[1]-y[2]-y[0])-initial_charge-loss.sum())
        if track_charge:
            # Segment increments, not cumulative across calls to advance.
            result.update(electron_signal_e=float(signal[0]),
                          radial_weighted_loss_e=float(signal[1]))
        return result
