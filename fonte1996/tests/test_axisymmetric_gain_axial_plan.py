"""Verify the frozen higher-gain axial refinement and dispatch."""
import pytest
from test_axisymmetric import Mesh
import run_axisymmetric_gain_check as gain
import run_axisymmetric_gain_axial_check as axial


def test_gain_axial_plan_and_dispatch(monkeypatch):
    reference, = gain.CASES
    case, = axial.CASES
    assert axial.OUTER_RADIUS_M == gain.OUTER_RADIUS_M
    assert case['nz'] == 2 * reference['nz']
    assert {k: v for k, v in case.items() if k not in ('name', 'nz')} == {
        k: v for k, v in reference.items() if k not in ('name', 'nz')}
    old = Mesh(reference['nr'], reference['nz'], gain.OUTER_RADIUS_M, .0025)
    new = Mesh(case['nr'], case['nz'], axial.OUTER_RADIUS_M, .0025)
    assert new.dz == pytest.approx(old.dz / 2)
    assert new.dr == old.dr
    calls = []

    def fake_run(**kwargs):
        calls.append(kwargs)
        return 7

    monkeypatch.setattr(axial, 'run_charge', fake_run)
    assert axial.main() == 7
    assert calls == [dict(cases=axial.CASES,
                          entrypoint='run_axisymmetric_gain_axial_check.py',
                          outer_radius_m=.001)]
