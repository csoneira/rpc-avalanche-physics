"""Verify collection-extension configuration and dispatch."""
import run_axisymmetric_gain_extension as extension
import run_axisymmetric_gain_collection as collection


def test_gain_collection_plan_and_dispatch(monkeypatch):
    reference, = extension.CASES
    case, = collection.CASES
    assert collection.OUTER_RADIUS_M == extension.OUTER_RADIUS_M == .001
    assert case['duration_ns'] == 65.
    assert reference['duration_ns'] == 35.
    assert {k:v for k,v in case.items() if k not in ('name','duration_ns')} == {
        k:v for k,v in reference.items() if k not in ('name','duration_ns')}
    calls = []

    def fake_run(**kwargs):
        calls.append(kwargs)
        return 7

    monkeypatch.setattr(collection,'run_charge',fake_run)
    assert collection.main() == 7
    assert calls == [dict(cases=collection.CASES,
                          entrypoint='run_axisymmetric_gain_collection.py',
                          outer_radius_m=.001)]
