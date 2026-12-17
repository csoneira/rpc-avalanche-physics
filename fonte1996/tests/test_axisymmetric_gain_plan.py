"""Verify the frozen higher-gain exploratory configuration."""
import run_axisymmetric_sampling_check as sampling
import run_axisymmetric_gain_check as gain


def test_gain_plan_and_dispatch(monkeypatch):
    reference, = sampling.CASES
    case, = gain.CASES
    assert gain.OUTER_RADIUS_M == sampling.OUTER_RADIUS_M
    assert case['Eapp_V_m'] == 900000.
    assert case['duration_ns'] == 25.
    assert {k: v for k, v in case.items()
            if k not in ('name', 'Eapp_V_m', 'duration_ns')} == {
        k: v for k, v in reference.items()
        if k not in ('name', 'Eapp_V_m', 'duration_ns')}
    calls = []

    def fake_run(**kwargs):
        calls.append(kwargs)
        return 7

    monkeypatch.setattr(gain, 'run_charge', fake_run)
    assert gain.main() == 7
    assert calls == [dict(cases=gain.CASES,
                          entrypoint='run_axisymmetric_gain_check.py',
                          outer_radius_m=.001)]
