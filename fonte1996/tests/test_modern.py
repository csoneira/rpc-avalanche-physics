import sys
from pathlib import Path
import numpy as np
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'software'))
from modern_transport import TransportTable
from modern_sim import simulate


def table(ion=2e8,attach=1e8,diff=0.01):
    return TransportTable([[0,0,diff,ion,attach],[1e6,1e5,diff,ion,attach],[2e6,2e5,diff,ion,attach]],
        dict(convention='flux_temporal',B_T=0,source='synthetic regression only',mixture='synthetic',pressure_Pa=1e5,temperature_K=293.15,data_kind='synthetic_test'))


def run(tab,n=200,**changes):
    p=dict(gap_m=.004,radius_m=.0003,E_V_m=1e6,n=n,duration_ns=2.,seed_N=100.,seed_center_m=.001,seed_sigma_m=.0001,space=False)
    return simulate(tab,**(p|changes))


def test_table():
    t=table(); assert t.evaluate(-1e6)[0]==-1e5
    assert t.net_per_drift_length(1e6)==1000
    with pytest.raises(ValueError): t.evaluate(2.1e6)
    with pytest.raises(ValueError): t.net_per_drift_length(0)


def test_reaction_and_charge():
    r=run(table()); assert r['status']=='completed'
    N=r['ne'].sum(axis=1)*r['dx_m']; expected=100*np.exp(1e8*r['t_ns']*1e-9)
    np.testing.assert_allclose(N,expected,rtol=1e-4)
    assert np.max(abs(r['charge_balance_e']))<1e-9
    np.testing.assert_allclose(r['nneg'][-1].sum()*r['dx_m'],N[-1]-100,rtol=1e-4)


def test_diffusion_refines():
    # Compare variance increase to 2Dt, allowing known upwind numerical diffusion.
    def error(n):
        r=run(table(0,0,.1),n=n); x=r['x']; y=r['ne']; mu=(y@x)/y.sum(axis=1)
        var=(y*(x[None,:]-mu[:,None])**2).sum(axis=1)/y.sum(axis=1)
        return abs(var[-1]-var[0]-2*.1*2e-9)
    assert error(400)<error(200)


def test_space_charge_balance():
    r=run(table(),space=True); assert r['status']=='completed'
    assert np.max(abs(r['charge_balance_e']))<1e-9


def test_negative_net_growth():
    r=run(table(1e8,2e8)); N=r['ne'].sum(axis=1)*r['dx_m']
    np.testing.assert_allclose(N,100*np.exp(-1e8*r['t_ns']*1e-9),rtol=1e-4)
    assert np.min(r['npos'])>=0 and np.min(r['nneg'])>=0
    assert np.max(abs(r['charge_balance_e']))<1e-9


def test_collection_balance():
    r=run(table(0,0,.01),seed_center_m=.0038,duration_ns=5)
    assert r['escaped'][-1]>90
    assert np.max(abs(r['charge_balance_e']))<1e-9
