"""Frozen-state anode diagnostics, no time integration."""
import numpy as np
import pytest
from test_axisymmetric import Mesh, Poisson, Avalanche, neutral_seed, table
from analyze_axisymmetric_growth import snapshot
from analyze_axisymmetric_anode import padded_mesh, frozen, checked_json


def test_neutral_shift_invariance():
    m = Mesh(12,40,.001,.002)
    y = neutral_seed(m,100.,.001,.0001,.0001)
    gas = table(v=50000.,ion=3e8,attach=1e8)
    for shift in (0.,.0005,.001,.002):
        d = frozen(m,y,Poisson(padded_mesh(m,shift)),gas,5e5)
        assert d['F'] == pytest.approx(1.,rel=1e-14)
        assert d['N'] == pytest.approx(100.)
        assert d['electron_weighted_field_std_V_m'] < 1e-9
        assert d['gauss_residual'] < 1e-12


def test_charged_baseline_and_shift():
    m = Mesh(12,40,.001,.002)
    y = neutral_seed(m,1e6,.0017,.00008,.00008)
    # A finite ion trail, separated from the electron packet.
    y[1] = neutral_seed(m,1e6,.0013,.00008,.00008)[0]
    gas = table(v=50000.,ion=3e8,attach=1e8)
    ref = snapshot(Avalanche(m,gas,5e5),y)
    d = frozen(m,y,Poisson(m),gas,5e5)
    assert d['F'] == pytest.approx(ref['F_reaction'],rel=1e-13)
    assert d['P_e_m_s'] == pytest.approx(ref['drift_path_rate_m_s'],rel=1e-13)
    new = frozen(m,y,Poisson(padded_mesh(m,.001)),gas,5e5)
    assert new['N'] == d['N']
    assert new['distance_to_anode_m']-d['distance_to_anode_m'] == pytest.approx(.001)
    assert abs(new['electron_weighted_field_V_m']-d['electron_weighted_field_V_m']) > 1.
    assert new['gauss_residual'] < 1e-10


def test_invalid_shift_and_checksum(tmp_path):
    m = Mesh(12,40,.001,.002)
    with pytest.raises(ValueError):
        padded_mesh(m,.000011)
    with pytest.raises(ValueError):
        padded_mesh(m,-.0005)
    p = tmp_path/'x.json'
    p.write_text('{}')
    with pytest.raises(ValueError,match='checksum'):
        checked_json(p,'wrong')
