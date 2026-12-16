"""Small compressed-history streaming controls; no real evidence access."""
import numpy as np
import pytest
from test_axisymmetric import Mesh, neutral_seed
from run_axisymmetric_smoke import digest
from axisymmetric_legacy_stream import iter_density_frames, scan_legacy


def fixture(path, *, dtype=np.float64, fortran=False, bad_signal=False):
    m=Mesh(4,10,.001,.0025)
    y=neutral_seed(m,100.,.0004,.00006,.00006)
    t=np.array([0.,.5e-9,1e-9])
    states=np.stack([y,y,y]).astype(dtype)
    if fortran:
        states=np.asfortranarray(states)
    np.savez_compressed(path,r_m=m.r,z_m=m.z,times_s=t,densities=states,
                        losses_e=np.zeros((3,3)),
                        electron_signal_e=np.array([0.,0.,1. if bad_signal else 0.]),
                        radial_weighted_loss_e=np.zeros(3))
    return m,y,t


def test_stream_exact_endpoint_and_seed(tmp_path):
    p=tmp_path/'history.npz'
    m,y,t=fixture(p)
    out=scan_legacy(p,digest(p),m,t)
    np.testing.assert_array_equal(out['initial'],y)
    np.testing.assert_array_equal(out['state'],y)
    assert out['frames']==3 and out['time_s']==t[-1]
    assert out['sampled_peak_N']==pytest.approx(100.)
    assert out['electron_signal_e']==0.
    assert out['max_relative_balance_residual']<1e-10


@pytest.mark.parametrize('kwargs',[{'dtype':np.float32},{'fortran':True}])
def test_reject_unsupported_density_layout(tmp_path,kwargs):
    p=tmp_path/'history.npz'
    m,y,t=fixture(p,**kwargs)
    with pytest.raises(ValueError,match='shape/layout/dtype'):
        list(iter_density_frames(p,(3,3,m.nr,m.nz)))


def test_reject_hash_and_charge_disagreement(tmp_path):
    p=tmp_path/'history.npz'
    m,y,t=fixture(p,bad_signal=True)
    with pytest.raises(ValueError,match='checksum'):
        scan_legacy(p,'wrong',m,t)
    with pytest.raises(ValueError,match='balance'):
        scan_legacy(p,digest(p),m,t)
