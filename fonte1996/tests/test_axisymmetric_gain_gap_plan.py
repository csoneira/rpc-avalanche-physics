"""Check longer-gap plan, persistence, and compatibility of the default."""
import inspect
import json
import sys
import numpy as np
import pytest
from test_axisymmetric import Mesh
import run_axisymmetric_charge_check as charge
import run_axisymmetric_gain_extension as extension
import run_axisymmetric_gain_gap_check as gap
from analyze_axisymmetric_growth import analyze as analyze_growth
from analyze_axisymmetric_charge import analyze as analyze_charge


def test_gain_gap_plan_and_dispatch(monkeypatch):
    reference, = extension.CASES
    case, = gap.CASES
    assert inspect.signature(charge.main).parameters['gap_m'].default == .0025
    assert gap.GAP_M == .0035
    assert gap.OUTER_RADIUS_M == extension.OUTER_RADIUS_M
    assert case['nz'] == 700
    assert {k: v for k, v in case.items() if k not in ('name', 'nz')} == {
        k: v for k, v in reference.items() if k not in ('name', 'nz')}
    a = Mesh(reference['nr'], reference['nz'], extension.OUTER_RADIUS_M, .0025)
    b = Mesh(case['nr'], case['nz'], gap.OUTER_RADIUS_M, gap.GAP_M)
    assert a.dr == b.dr
    assert a.dz == pytest.approx(b.dz, rel=1e-14)
    np.testing.assert_allclose(a.z, b.z[:a.nz], rtol=1e-14, atol=0.)
    calls = []

    def fake_run(**kwargs):
        calls.append(kwargs)
        return 7

    monkeypatch.setattr(gap, 'run_charge', fake_run)
    assert gap.main() == 7
    assert calls == [dict(cases=gap.CASES, entrypoint='run_axisymmetric_gain_gap_check.py',
                          outer_radius_m=.001, gap_m=.0035)]


def test_nondefault_gap_persistence_and_analyzers(tmp_path, monkeypatch):
    spec = dict(name='gap_smoke', nr=32, nz=70, Eapp_V_m=600000.,
                cfl=.4, duration_ns=.01, save_ns=.01)
    root = tmp_path/'run'
    monkeypatch.setattr(sys, 'argv', ['driver', '--output', str(root)])
    assert charge.main(cases=(spec,), gap_m=.0035) == 0
    manifest = json.loads((root/'manifest.json').read_text())
    assert manifest['gap_m'] == .0035
    c, = manifest['cases']
    assert c['status'] == 'completed'
    m = Mesh(32,70,.001,.0035)
    with np.load(root/c['file'], allow_pickle=False) as d:
        np.testing.assert_array_equal(d['z_m'], m.z)
        np.testing.assert_array_equal(d['r_m'], m.r)
        assert d['densities'].shape == (2,3,32,70)
        assert m.integral(d['densities'][0,0]) == pytest.approx(100.)
    assert analyze_charge(root,tmp_path/'charge.json') == 0
    growth = analyze_growth(root,tmp_path/'growth.json')
    assert growth['history'][0]['F_reaction'] == pytest.approx(1.)
    assert len(growth['history']) == 2
    assert growth['history'][-1]['instantaneous_balance_residual'] < 1e-10
