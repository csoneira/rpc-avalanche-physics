"""Verify the frozen extended axial control and dispatch."""
import run_axisymmetric_gain_extension as extension
import run_axisymmetric_gain_axial_check as axial
import run_axisymmetric_gain_extension_axial as control


def test_extension_axial_plan_and_dispatch(monkeypatch):
    reference, = extension.CASES
    case, = control.CASES
    previous, = axial.CASES
    assert control.OUTER_RADIUS_M == extension.OUTER_RADIUS_M == axial.OUTER_RADIUS_M
    assert case['nz'] == 2 * reference['nz']
    assert {k: v for k, v in case.items() if k not in ('name', 'nz')} == {
        k: v for k, v in reference.items() if k not in ('name', 'nz')}
    assert {k: v for k, v in case.items() if k not in ('name', 'duration_ns')} == {
        k: v for k, v in previous.items() if k not in ('name', 'duration_ns')}
    calls = []

    def fake_run(**kwargs):
        calls.append(kwargs)
        return 7

    monkeypatch.setattr(control, 'run_charge', fake_run)
    assert control.main() == 7
    assert calls == [dict(cases=control.CASES,
                          entrypoint='run_axisymmetric_gain_extension_axial.py',
                          outer_radius_m=.001)]
