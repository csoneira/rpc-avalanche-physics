"""Verify the frozen extended-horizon configuration and dispatch."""
import run_axisymmetric_gain_check as gain
import run_axisymmetric_gain_extension as extension


def test_gain_extension_plan_and_dispatch(monkeypatch):
    reference, = gain.CASES
    case, = extension.CASES
    assert extension.OUTER_RADIUS_M == gain.OUTER_RADIUS_M == .001
    assert reference['duration_ns'] == 25.
    assert case['duration_ns'] == 35.
    assert {k: v for k, v in case.items() if k not in ('name', 'duration_ns')} == {
        k: v for k, v in reference.items() if k not in ('name', 'duration_ns')}
    calls = []

    def fake_run(**kwargs):
        calls.append(kwargs)
        return 7

    monkeypatch.setattr(extension, 'run_charge', fake_run)
    assert extension.main() == 7
    assert calls == [dict(cases=extension.CASES,
                          entrypoint='run_axisymmetric_gain_extension.py',
                          outer_radius_m=.001)]
