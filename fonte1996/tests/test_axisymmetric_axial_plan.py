"""Verify the frozen further axial refinement and unchanged physics."""
import pytest
from test_axisymmetric import Mesh
import run_axisymmetric_mesh_check as mesh_check
import run_axisymmetric_axial_check as axial_check


def test_axial_plan_and_dispatch(monkeypatch):
    reference = mesh_check.CASES[-1]
    case, = axial_check.CASES
    assert case['nz'] == 2 * reference['nz']
    assert axial_check.OUTER_RADIUS_M == .001
    assert {k: v for k, v in case.items() if k not in ('name', 'nz')} == {
        k: v for k, v in reference.items() if k not in ('name', 'nz')}
    old = Mesh(reference['nr'], reference['nz'], .001, .0025)
    new = Mesh(case['nr'], case['nz'], axial_check.OUTER_RADIUS_M, .0025)
    assert new.dr == old.dr
    assert new.dz == pytest.approx(old.dz / 2)
    calls = []

    def fake_run(**kwargs):
        calls.append(kwargs)
        return 7

    monkeypatch.setattr(axial_check, 'run_charge', fake_run)
    assert axial_check.main() == 7
    assert calls == [dict(cases=axial_check.CASES,
                          entrypoint='run_axisymmetric_axial_check.py',
                          outer_radius_m=.001)]
