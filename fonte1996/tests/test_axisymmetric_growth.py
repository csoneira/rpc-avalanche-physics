"""Independent limits of saved-state reaction and collection diagnostics."""
import json
import sys
import numpy as np
import pytest
from test_axisymmetric import Mesh, Avalanche, neutral_seed, table
import run_axisymmetric_charge_check as charge
from analyze_axisymmetric_growth import snapshot, analyze


def test_reaction_coefficient_uniform_neutral_field():
    m = Mesh(12, 40, .001, .002)
    y = neutral_seed(m, 100, .001, .0001, .0001)
    sim = Avalanche(m, table(v=50000., ion=3e8, attach=1e8), 1e5)
    d = snapshot(sim, y)
    assert d['N'] == pytest.approx(100)
    assert d['drift_path_rate_m_s'] == pytest.approx(5e6)
    assert d['net_reaction_rate_s_inv'] == pytest.approx(2e10)
    assert d['alpha_reaction_m_inv'] == pytest.approx(4000)
    assert d['alpha_population_m_inv'] == pytest.approx(4000)
    assert d['F_reaction'] == pytest.approx(1)
    assert d['instantaneous_balance_residual'] < 1e-13


def test_collection_is_not_reaction_suppression():
    m = Mesh(8, 24, .001, .001)
    ne = np.ones((m.nr, m.nz))
    ne *= 100/m.integral(ne)
    y = np.array([ne, ne, np.zeros_like(ne)])
    sim = Avalanche(m, table(v=50000., ion=3e6, attach=1e6), 1e5,
                    advection='muscl')
    d = snapshot(sim, y)
    assert d['F_reaction'] == pytest.approx(1)
    assert d['alpha_reaction_m_inv'] == pytest.approx(40)
    assert d['alpha_population_m_inv'] < 0
    assert d['loss_over_net_reaction'] > 1
    assert d['instantaneous_balance_residual'] < 1e-13


def test_undefined_ratios_are_null():
    m = Mesh(12, 40, .001, .002)
    y = neutral_seed(m, 100, .001, .0001, .0001)
    d = snapshot(Avalanche(m, table(ion=3e8, attach=1e8), 1e5), y)
    assert d['alpha_nominal_m_inv'] is None
    assert d['alpha_reaction_m_inv'] is None
    assert d['alpha_population_m_inv'] is None
    assert d['F_reaction'] is None
    sim = Avalanche(m, table(v=50000., ion=1e8, attach=3e8), 1e5)
    assert snapshot(sim, y)['F_reaction'] is None
    d = snapshot(sim, np.zeros_like(y))
    assert d['alpha_reaction_m_inv'] is None
    assert d['electron_weighted_field_V_m'] is None


def test_persisted_growth_checksums_and_no_overwrite(tmp_path, monkeypatch):
    spec = dict(name='growth_smoke', nr=32, nz=50, Eapp_V_m=600000.,
                cfl=.4, duration_ns=.01, save_ns=.01)
    root = tmp_path/'run'
    monkeypatch.setattr(sys, 'argv', ['driver', '--output', str(root)])
    assert charge.main(cases=(spec,)) == 0
    out = tmp_path/'growth.json'
    d = analyze(root, out)
    assert d['data_kind'] == 'synthetic_test'
    assert len(d['history']) == 2
    assert d['history'][0]['F_reaction'] == pytest.approx(1)
    assert json.loads(out.read_text()) == d
    with pytest.raises(FileExistsError):
        analyze(root, out)
    with (root/'growth_smoke.npz').open('ab') as stream:
        stream.write(b'corrupt')
    with pytest.raises(ValueError, match='Payload checksum'):
        analyze(root, tmp_path/'wrong.json')
