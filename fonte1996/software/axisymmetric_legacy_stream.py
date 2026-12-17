"""Read a legacy charge-history NPZ with bounded density-array memory.

No integration, checkpoint publication, or scientific CLI. The caller must
verify the complete external manifest, source/transport identity, geometry,
target schedule and cumulative endpoint step count before any restart.
"""
from pathlib import Path
from zipfile import ZipFile
import numpy as np
from numpy.lib import format as npformat
from axisymmetric_charge import planar_charge
from run_axisymmetric_smoke import digest

MEMBERS = {'r_m', 'z_m', 'times_s', 'densities', 'losses_e',
           'electron_signal_e', 'radial_weighted_loss_e'}


def iter_density_frames(path, shape):
    """Stream C-order float64 frames from the compressed NPY member.

    The consumer must exhaust the iterator to verify the final length/CRC
    and must not retain all yielded frames if bounded memory is required.
    """
    if len(shape)!=4 or shape[1]!=3 or any(type(n) is not int or n<=0 for n in shape):
        raise ValueError('Invalid expected density shape')
    with ZipFile(path) as archive:
        names=archive.namelist()
        if len(names)!=len(MEMBERS) or set(names)!={k+'.npy' for k in MEMBERS}:
            raise ValueError('Unexpected or duplicate NPZ members')
        with archive.open('densities.npy') as stream:
            version=npformat.read_magic(stream)
            if version==(1,0):
                actual,fortran,dtype=npformat.read_array_header_1_0(stream)
            elif version==(2,0):
                actual,fortran,dtype=npformat.read_array_header_2_0(stream)
            else:
                raise ValueError('Unsupported NPY version')
            if actual!=shape or fortran or dtype.kind!='f' or dtype.itemsize!=8:
                raise ValueError('Unexpected density shape/layout/dtype')
            count=3*shape[2]*shape[3]
            size=count*dtype.itemsize
            for _ in range(shape[0]):
                raw=stream.read(size)
                if len(raw)!=size:
                    raise ValueError('Truncated density history')
                frame=np.frombuffer(raw,dtype=dtype).reshape(shape[1:])
                if not np.isfinite(frame).all() or np.any(frame<0):
                    raise ValueError('Invalid density frame')
                yield frame
            if stream.read(1):
                raise ValueError('Trailing density bytes')


def scan_legacy(path, expected_sha, mesh, targets):
    """Verify all frames and return original seed and endpoint only.

    Target times use the original save schedule; no inference of historical
    per-frame accepted-step counts. Caller must pin the manifest separately.
    """
    path=Path(path).resolve()
    ts=np.asarray(targets,dtype=float)
    if (ts.ndim!=1 or len(ts)<2 or ts[0]!=0
            or not np.isfinite(ts).all() or np.any(np.diff(ts)<=0)):
        raise ValueError('Invalid expected times')
    if digest(path)!=expected_sha:
        raise ValueError('Legacy payload checksum mismatch')
    n=len(ts)
    # Bound the small-array decompression before np.load; do not touch
    # densities through np.load (which would inflate the entire history).
    small={'r_m':(mesh.nr,), 'z_m':(mesh.nz,), 'times_s':(n,),
           'losses_e':(n,3), 'electron_signal_e':(n,),
           'radial_weighted_loss_e':(n,)}
    with ZipFile(path) as archive:
        names=archive.namelist()
        if len(names)!=len(MEMBERS) or set(names)!={k+'.npy' for k in MEMBERS}:
            raise ValueError('Unexpected or duplicate NPZ members')
        for k,shape in small.items():
            if archive.getinfo(k+'.npy').file_size>8*int(np.prod(shape))+16384:
                raise ValueError('Oversized metadata member')
    with np.load(path,allow_pickle=False) as data:
        a={k:data[k] for k in small}
    for k,shape in small.items():
        if (a[k].shape!=shape or a[k].dtype.kind!='f'
                or a[k].dtype.itemsize!=8 or not np.isfinite(a[k]).all()):
            raise ValueError('Invalid metadata array: '+k)
    np.testing.assert_array_equal(a['r_m'],mesh.r)
    np.testing.assert_array_equal(a['z_m'],mesh.z)
    t=a['times_s']; loss=a['losses_e']; q=a['electron_signal_e']; side=a['radial_weighted_loss_e']
    np.testing.assert_allclose(t,ts,rtol=0,atol=1e-18)
    if (t[0]!=0 or np.any(np.diff(t)<=0) or np.any(loss<0)
            or np.any(np.diff(loss,axis=0)<0) or np.any(side<0)
            or np.any(np.diff(side)<0) or np.any(loss[0]!=0)
            or q[0]!=0 or side[0]!=0):
        raise ValueError('Invalid cumulative histories')
    initial=None
    peak=0.
    residual_max=0.
    for i,frame in enumerate(iter_density_frames(path,(n,3,mesh.nr,mesh.nz))):
        if initial is None:
            initial=frame.copy()
            net0=mesh.integral(initial[1]-initial[2]-initial[0])
        diag=planar_charge(mesh,initial,frame,loss[i],q[i],side[i])
        scale=max(mesh.integral(frame[1]),1.)
        charge=mesh.integral(frame[1]-frame[2]-frame[0])-net0-loss[i].sum()
        residual=max(abs(charge),abs(diag['moment_residual_e']),
                     abs(diag['eventual_residual_e']))/scale
        if not np.isfinite(residual) or residual>=1e-10:
            raise ValueError('Legacy charge balance failed')
        residual_max=max(residual_max,residual)
        peak=max(peak,mesh.integral(frame[0]))
    # Exhaustion of the generator is required before using the endpoint.
    return dict(initial=initial,state=frame.copy(),time_s=float(t[-1]),
                losses_e=loss[-1].copy(),electron_signal_e=float(q[-1]),
                radial_weighted_loss_e=float(side[-1]),sampled_peak_N=peak,
                max_relative_balance_residual=residual_max,frames=n,
                payload_sha256=expected_sha)
