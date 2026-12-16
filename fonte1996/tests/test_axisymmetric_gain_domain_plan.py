"""Verify fixed-spacing higher-gain domain plan and dispatch."""
import numpy as np
import run_axisymmetric_gain_check as gain
import run_axisymmetric_gain_domain_check as domain
from test_axisymmetric import Mesh, neutral_seed


def test_gain_domain_plan_and_dispatch(monkeypatch):
    reference, = gain.CASES
    case, = domain.CASES
    assert domain.OUTER_RADIUS_M == 2 * gain.OUTER_RADIUS_M == .002
    assert case['nr'] == 2 * reference['nr']
    assert {k: v for k, v in case.items() if k not in ('name', 'nr')} == {
        k: v for k, v in reference.items() if k not in ('name', 'nr')}
    a = Mesh(reference['nr'], reference['nz'], gain.OUTER_RADIUS_M, .0025)
    b = Mesh(case['nr'], case['nz'], domain.OUTER_RADIUS_M, .0025)
    assert a.dr == b.dr and a.dz == b.dz
    np.testing.assert_array_equal(a.r, b.r[:a.nr])
    np.testing.assert_array_equal(a.z, b.z)
    y0 = neutral_seed(a, 100., .0002, .00005, .00005)
    y1 = neutral_seed(b, 100., .0002, .00005, .00005)
    np.testing.assert_allclose(y1[:, :a.nr, :], y0, rtol=1e-14, atol=0.)
    assert not np.any(y1[:, a.nr:, :])
    calls = []

    def fake_run(**kwargs):
        calls.append(kwargs)
        return 7

    monkeypatch.setattr(domain, 'run_charge', fake_run)
    assert domain.main() == 7
    assert calls == [dict(cases=domain.CASES,
                          entrypoint='run_axisymmetric_gain_domain_check.py',
                          outer_radius_m=.002)]
