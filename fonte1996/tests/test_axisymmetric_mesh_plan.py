"""Check the frozen mesh plan and that the launcher delegates unchanged."""
from test_axisymmetric import Mesh  # establishes software import path
import run_axisymmetric_mesh_check as mesh_check
import run_axisymmetric_charge_check as charge_check


def test_mesh_plan_and_dispatch(monkeypatch):
    reference = next(c for c in charge_check.CASES if c['name'] == 'collection')
    assert [(c['nr'], c['nz']) for c in mesh_check.CASES] == [(24, 250), (48, 250)]
    for case in mesh_check.CASES:
        assert {k: v for k, v in case.items() if k not in ('name', 'nr', 'nz')} == {
            k: v for k, v in reference.items() if k not in ('name', 'nr', 'nz')}
    calls = []

    def fake_run(**kwargs):
        calls.append(kwargs)
        return 7

    monkeypatch.setattr(mesh_check, 'run_charge', fake_run)
    assert mesh_check.main() == 7
    assert calls == [dict(cases=mesh_check.CASES,
                          entrypoint='run_axisymmetric_mesh_check.py')]
