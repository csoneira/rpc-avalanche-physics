"""Independent analytical limits and conservative transport contracts."""
import sys
from pathlib import Path
import numpy as np
from scipy.constants import epsilon_0
from scipy.special import j0, jn_zeros
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'software'))
from axisymmetric import Mesh, Poisson, Avalanche, neutral_seed
from modern_transport import TransportTable


def table(v=0., D=0., ion=0., attach=0.):
    values = [[0, 0, D, ion, attach], [1e5, v, D, ion, attach],
              [1e6, v, D, ion, attach]]
    return TransportTable(values, dict(convention='flux_temporal', B_T=0,
        source='analytic regression', mixture='synthetic', pressure_Pa=101325,
        temperature_K=293.15, data_kind='synthetic_test'))


def test_poisson_manufactured_convergence():
    errors = []
    for n in (16, 32, 64):
        m = Mesh(n, 2*n, .001, .002)
        p = Poisson(m)
        k, q = jn_zeros(0, 1)[0]/m.radius_m, np.pi/m.gap_m
        exact = j0(k*m.r[:, None])*np.sin(q*m.z[None, :])
        rho = epsilon_0*(k*k+q*q)*exact
        u = p.solve(rho)
        errors.append(np.sqrt(m.integral((u-exact)**2)/m.integral(exact**2)))
        er, ez = p.field_faces(u, 0)
        np.testing.assert_allclose(m.divergence(er, ez), rho/epsilon_0, atol=1e-5, rtol=2e-10)
    assert errors[0]/errors[1] > 3.5
    assert errors[1]/errors[2] > 3.5


def test_neutral_uniform_field():
    m = Mesh(8, 24, .001, .002)
    p = Poisson(m)
    er, ez = p.field_faces(p.solve(np.zeros((m.nr, m.nz))), 750000.)
    np.testing.assert_array_equal(er, 0)
    np.testing.assert_array_equal(ez, -750000.)


def test_radial_diffusion_moment():
    m = Mesh(60, 100, .0012, .002)
    y = neutral_seed(m, 100, .001, .00008, .00008)
    initial = m.integral(y[0]*m.r[:, None]**2)/100
    D, t = .05, 2e-9
    result = Avalanche(m, table(D=D), 1e5, space=False).advance(y, t)
    assert result['status'] == 'completed'
    # Cylindrical cell-centre moment has O(dr^2) discretization error.
    assert (result['R_rms_m']**2-initial)/(4*D*t) == pytest.approx(1, rel=.02)
    assert result['N'] == pytest.approx(100, rel=1e-6)
    assert abs(result['charge_residual_e']) < 1e-10


def test_temporal_townsend_attachment():
    m = Mesh(12, 24, .001, .002)
    y = neutral_seed(m, 100, .001, .0001, .0001)
    ion, attach, t = 3e8, 1e8, 1e-8
    result = Avalanche(m, table(ion=ion, attach=attach), 1e5, space=False, cfl=.1).advance(y, t)
    expected = 100*np.exp((ion-attach)*t)
    assert result['status'] == 'completed'
    assert result['N'] == pytest.approx(expected, rel=.002)
    assert m.integral(result['state'][2]) == pytest.approx(attach/(ion-attach)*(expected-100), rel=.003)
    assert abs(result['charge_residual_e']) < 1e-10


def test_coupled_collection_and_charge():
    m = Mesh(16, 40, .0008, .002)
    y = neutral_seed(m, 100, .0015, .0001, .0001)
    result = Avalanche(m, table(v=50000., D=.01, ion=1e8, attach=2e7), 5e5).advance(y, 15e-9)
    assert result['status'] == 'completed'
    assert result['losses_e'][1] > 100
    assert np.min(result['state']) >= 0
    assert abs(result['charge_residual_e']) < 1e-9


def test_step_budget_and_bad_seed():
    m = Mesh(12, 24, .001, .002)
    y = neutral_seed(m, 100, .001, .0001, .0001)
    result = Avalanche(m, table(v=50000.), 1e5, space=False).advance(y, 1e-6, max_steps=1)
    assert result['status'] == 'stopped: step budget'
    with pytest.raises(ValueError):
        neutral_seed(m, 100, .0001, .0001, .0001)
