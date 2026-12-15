"""Verify fixed-spacing domain plan and persisted radius propagation."""
import json
import sys
import numpy as np
import pytest
from test_axisymmetric import Mesh
import run_axisymmetric_mesh_check as mesh_check
import run_axisymmetric_domain_check as domain_check
import run_axisymmetric_charge_check as charge_check
from analyze_axisymmetric_charge import analyze


def test_domain_plan_and_dispatch(monkeypatch):
    reference = mesh_check.CASES[-1]
    case, = domain_check.CASES
    assert case['nr'] == 2 * reference['nr']
    assert domain_check.OUTER_RADIUS_M / case['nr'] == pytest.approx(.001 / reference['nr'])
    assert {k: v for k, v in case.items() if k not in ('name', 'nr')} == {
        k: v for k, v in reference.items() if k not in ('name', 'nr')}
    calls = []

    def fake_run(**kwargs):
        calls.append(kwargs)
        return 7

    monkeypatch.setattr(domain_check, 'run_charge', fake_run)
    assert domain_check.main() == 7
    assert calls == [dict(cases=domain_check.CASES,
                          entrypoint='run_axisymmetric_domain_check.py',
                          outer_radius_m=.002)]


def test_radius_persisted_and_analyzed(tmp_path, monkeypatch):
    # Tiny software smoke, not a physical trajectory study.
    spec = dict(name='radius_smoke', nr=32, nz=50, Eapp_V_m=600000.,
                cfl=.4, duration_ns=.01, save_ns=.01)
    out = tmp_path / 'run'
    monkeypatch.setattr(sys, 'argv', ['driver', '--output', str(out)])
    assert charge_check.main(cases=(spec,), outer_radius_m=.002) == 0
    manifest = json.loads((out / 'manifest.json').read_text())
    assert manifest['outer_radius_m'] == .002
    assert manifest['planned_cases'] == [spec]
    mesh = Mesh(32, 50, .002, .0025)
    with np.load(out / 'radius_smoke.npz', allow_pickle=False) as data:
        np.testing.assert_array_equal(data['r_m'], mesh.r)
        np.testing.assert_array_equal(data['z_m'], mesh.z)
        assert data['densities'].shape[1:] == (3, 32, 50)
    assert analyze(out, tmp_path / 'analysis.json') == 0
