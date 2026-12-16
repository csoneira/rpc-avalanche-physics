"""Verify the frozen higher-gain temporal control and dispatch."""
import run_axisymmetric_gain_check as gain
import run_axisymmetric_gain_temporal_check as temporal


def test_gain_temporal_plan_and_dispatch(monkeypatch):
    reference, = gain.CASES
    case, = temporal.CASES
    assert temporal.OUTER_RADIUS_M == gain.OUTER_RADIUS_M
    assert case['cfl'] == reference['cfl'] / 2 == .2
    assert {k: v for k, v in case.items() if k not in ('name', 'cfl')} == {
        k: v for k, v in reference.items() if k not in ('name', 'cfl')}
    calls = []

    def fake_run(**kwargs):
        calls.append(kwargs)
        return 7

    monkeypatch.setattr(temporal, 'run_charge', fake_run)
    assert temporal.main() == 7
    assert calls == [dict(cases=temporal.CASES,
                          entrypoint='run_axisymmetric_gain_temporal_check.py',
                          outer_radius_m=.001)]
