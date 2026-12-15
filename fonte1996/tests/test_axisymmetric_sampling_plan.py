"""Verify the frozen save-cadence control and nested observation times."""
import numpy as np
from test_axisymmetric import Mesh
import run_axisymmetric_axial_check as axial_check
import run_axisymmetric_sampling_check as sampling_check


def test_sampling_plan_and_dispatch(monkeypatch):
    reference, = axial_check.CASES
    case, = sampling_check.CASES
    assert case['save_ns'] == reference['save_ns'] / 5
    assert sampling_check.OUTER_RADIUS_M == axial_check.OUTER_RADIUS_M
    assert {k: v for k, v in case.items() if k not in ('name', 'save_ns')} == {
        k: v for k, v in reference.items() if k not in ('name', 'save_ns')}
    def times(spec):
        return np.r_[0., np.linspace(spec['save_ns'], spec['duration_ns'],
                                    round(spec['duration_ns']/spec['save_ns']))]
    assert len(times(case)) == 171
    np.testing.assert_array_equal(times(case)[::5], times(reference))
    calls = []

    def fake_run(**kwargs):
        calls.append(kwargs)
        return 7

    monkeypatch.setattr(sampling_check, 'run_charge', fake_run)
    assert sampling_check.main() == 7
    assert calls == [dict(cases=sampling_check.CASES,
                          entrypoint='run_axisymmetric_sampling_check.py',
                          outer_radius_m=.001)]
