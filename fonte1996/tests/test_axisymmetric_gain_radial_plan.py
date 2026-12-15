"""Verify the frozen higher-gain radial refinement and dispatch."""
import pytest
from test_axisymmetric import Mesh
import run_axisymmetric_gain_check as gain
import run_axisymmetric_gain_radial_check as radial


def test_gain_radial_plan_and_dispatch(monkeypatch):
    reference, = gain.CASES
    case, = radial.CASES
    assert radial.OUTER_RADIUS_M == gain.OUTER_RADIUS_M
    assert case['nr'] == 2 * reference['nr']
    assert {k: v for k, v in case.items() if k not in ('name', 'nr')} == {
        k: v for k, v in reference.items() if k not in ('name', 'nr')}
    old = Mesh(reference['nr'], reference['nz'], gain.OUTER_RADIUS_M, .0025)
    new = Mesh(case['nr'], case['nz'], radial.OUTER_RADIUS_M, .0025)
    assert new.dr == pytest.approx(old.dr / 2)
    assert new.dz == old.dz
    calls = []

    def fake_run(**kwargs):
        calls.append(kwargs)
        return 7

    monkeypatch.setattr(radial, 'run_charge', fake_run)
    assert radial.main() == 7
    assert calls == [dict(cases=radial.CASES,
                          entrypoint='run_axisymmetric_gain_radial_check.py',
                          outer_radius_m=.001)]
