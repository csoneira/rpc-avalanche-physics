"""Verify the frozen temporal control differs only in the CFL parameter."""
from test_axisymmetric import Mesh
import run_axisymmetric_axial_check as axial_check
import run_axisymmetric_temporal_check as temporal_check


def test_temporal_plan_and_dispatch(monkeypatch):
    reference, = axial_check.CASES
    case, = temporal_check.CASES
    assert case['cfl'] == reference['cfl'] / 2
    assert temporal_check.OUTER_RADIUS_M == axial_check.OUTER_RADIUS_M
    assert {k: v for k, v in case.items() if k not in ('name', 'cfl')} == {
        k: v for k, v in reference.items() if k not in ('name', 'cfl')}
    calls = []

    def fake_run(**kwargs):
        calls.append(kwargs)
        return 7

    monkeypatch.setattr(temporal_check, 'run_charge', fake_run)
    assert temporal_check.main() == 7
    assert calls == [dict(cases=temporal_check.CASES,
                          entrypoint='run_axisymmetric_temporal_check.py',
                          outer_radius_m=.001)]
