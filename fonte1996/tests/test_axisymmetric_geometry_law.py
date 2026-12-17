"""Regression tests for exploratory geometry closure, no evolution."""
import numpy as np
import pytest
from analyze_axisymmetric_geometry_law import K_MODE, predict, fit, evaluate, checked


def test_geometry_limits_and_m3():
    n = np.array([1e7,1e7])
    d = np.array([.0003,.003])
    p = [np.log(1e7),1.,.4,.5]
    assert np.allclose(predict('m3',n,d,p[:2]),.5)
    assert np.allclose(predict('floor',n,d,p[:3]),.7)
    f = predict('geometry_fixed',n,d,p)
    assert f[0]>f[1]>.7
    np.testing.assert_allclose(f,predict('geometry_free',n,d,p+[K_MODE]))


def test_exact_geometry_recovery_and_support():
    n = np.repeat(np.geomspace(1e4,8e7,30),4)
    d = np.tile([.00025,.0005,.001,.002],30)
    p = [np.log(8e6),.85,.5,.4,K_MODE]
    y = predict('geometry_free',n,d,p)
    a = np.column_stack((np.arange(len(n)),n,d,y,np.full(len(n),.25)))
    r = fit('geometry_free',a)
    assert r['weighted_rmse'] < 1e-9
    assert r['parameters'] == pytest.approx(p,rel=1e-6,abs=1e-6)
    out = evaluate(a,{'geometry_free':r},{'N':[n.min(),n.max()],
                                           'd_m':[d.min(),d.max()]})
    assert out['scores']['all']['geometry_free']['rmse'] < 1e-9
    assert out['scores']['above_training_N']['geometry_free'] is None


def test_invalid_input(tmp_path):
    with pytest.raises(ValueError):
        predict('m3',0.,.001,[10.,1.])
    with pytest.raises(ValueError):
        predict('geometry_fixed',1e7,-.001,[10.,1.,.5,.1])
    p = tmp_path/'input.json'
    p.write_text('{}')
    with pytest.raises(ValueError,match='checksum'):
        checked(p,'wrong')
