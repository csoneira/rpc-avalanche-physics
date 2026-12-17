"""Independent ideal-weighting analytic and finite-volume balance controls."""
import numpy as np
import pytest
from scipy.constants import e
from test_axisymmetric import table, Mesh, Avalanche, neutral_seed
from axisymmetric_charge import planar_charge


def diagnostics(mesh, initial, result):
    return planar_charge(mesh, initial, result['state'], result['losses_e'],
                         result['electron_signal_e'], result['radial_weighted_loss_e'])


def check_balances(mesh, initial, result):
    d = diagnostics(mesh, initial, result)
    scale = max(mesh.integral(result['state'][1]), 1)
    assert abs(d['moment_residual_e'])/scale < 2e-13
    assert abs(d['eventual_residual_e'])/scale < 2e-13
    return d


@pytest.mark.parametrize('scheme', ['upwind','muscl'])
def test_analytic_growth_signal(scheme):
    mesh = Mesh(10, 160, .0005, .004)
    y = neutral_seed(mesh, 100, .001, .00006, .0001)
    v, ion, attach, t = 50000., 3e8, 1e8, 4e-9
    sim = Avalanche(mesh, table(v=v,ion=ion,attach=attach), 1e5,
                    space=False, cfl=.2, advection=scheme)
    result = sim.advance(y,t,track_charge=True)
    assert result['status']=='completed'
    d = check_balances(mesh,y,result)
    k = ion-attach
    integ = 100*np.expm1(k*t)/k
    assert d['Qe_C']/e == pytest.approx(v*integ/mesh.gap_m, rel=.002)
    assert d['Qtotal_eventual_C']/e == pytest.approx(100+ion*integ, rel=.002)
    assert sum(result['losses_e']) < 1e-8


def test_full_collection_and_optional_diagnostics():
    mesh = Mesh(8, 80, .0005, .001)
    y = neutral_seed(mesh, 100, .0004, .00006, .00006)
    sim = Avalanche(mesh, table(v=50000.),1e5,space=False,advection='muscl')
    a = sim.advance(y,30e-9,track_charge=True)
    b = sim.advance(y,30e-9)
    assert a['status']==b['status']=='completed'
    np.testing.assert_array_equal(a['state'], b['state'])
    np.testing.assert_array_equal(a['losses_e'], b['losses_e'])
    assert a['steps']==b['steps']
    assert a['N'] < 1e-6
    assert a['losses_e'][1] == pytest.approx(100,abs=1e-6)
    assert 'electron_signal_e' not in b
    d=check_balances(mesh,y,a)
    expected=mesh.integral(y[0]*(1-mesh.z[None,:]/mesh.gap_m))
    assert d['Qe_C']/e == pytest.approx(expected,abs=1e-6)
    assert d['Qtotal_eventual_C']/e == pytest.approx(100,abs=1e-9)


def test_radial_loss_and_segment_additivity():
    mesh = Mesh(14,48,.0002,.0012)
    y=neutral_seed(mesh,100,.0004,.00006,.00006)
    sim=Avalanche(mesh,table(D=.15,ion=2e8,attach=1e8,v=20000.),1e5,
                  space=False,advection='muscl')
    a=sim.advance(y,3e-9,track_charge=True)
    b=sim.advance(a['state'],3e-9,track_charge=True)
    assert a['status']==b['status']=='completed'
    f=a['losses_e']+b['losses_e']; q=a['electron_signal_e']+b['electron_signal_e']
    side=a['radial_weighted_loss_e']+b['radial_weighted_loss_e']
    assert f[2]>1 and 0<side<f[2]
    result=dict(state=b['state'],losses_e=f,electron_signal_e=q,radial_weighted_loss_e=side)
    d=check_balances(mesh,y,result)
    assert d['Qtotal_eventual_C']/e < mesh.integral(b['state'][1])
    assert check_balances(mesh,a['state'],b)['Qe_C']+check_balances(mesh,y,a)['Qe_C']==pytest.approx(d['Qe_C'],rel=1e-13,abs=0.)
    # Deliberately omit the weighted side escape; the independent identity
    # must expose exactly that discrepancy.
    wrong=planar_charge(mesh,y,b['state'],f,q,0.)
    assert wrong['moment_residual_e']==pytest.approx(side,rel=1e-12)


def test_symmetric_diffusion_zero_net_signal():
    mesh=Mesh(12,40,.0003,.001)
    y=neutral_seed(mesh,100,.0005,.00009,.0001)
    result=Avalanche(mesh,table(D=.2),0.,space=False,advection='muscl').advance(y,5e-9,track_charge=True)
    assert result['status']=='completed'
    d=check_balances(mesh,y,result)
    assert abs(d['Qe_C']/e)<1e-10
    assert result['losses_e'][0]==pytest.approx(result['losses_e'][1],rel=1e-12)
    assert result['losses_e'][2]>0


def test_persisted_history_checksum_and_plan(tmp_path):
    import json
    from analyze_axisymmetric_charge import analyze
    from run_axisymmetric_smoke import digest
    mesh=Mesh(8,20,.0005,.001)
    y=neutral_seed(mesh,100,.0004,.00006,.00006)
    t=1e-9
    result=Avalanche(mesh,table(v=50000.),1e5,space=False).advance(y,t,track_charge=True)
    raw=tmp_path/'case.npz'
    np.savez(raw,r_m=mesh.r,z_m=mesh.z,times_s=[0.,t],densities=[y,result['state']],
             losses_e=[np.zeros(3),result['losses_e']],electron_signal_e=[0.,result['electron_signal_e']],
             radial_weighted_loss_e=[0.,result['radial_weighted_loss_e']])
    spec=dict(name='control',nr=mesh.nr,nz=mesh.nz,duration_ns=1.)
    case=dict(**spec,file=raw.name,sha256=digest(raw),actual_s=t,status='completed',steps=result['steps'],integration_s=0.)
    manifest=dict(schema_version=1,weighting='ideal planar z/g',outer_radius_m=mesh.radius_m,gap_m=mesh.gap_m,
                  planned_cases=[spec],cases=[case])
    mp=tmp_path/'manifest.json'; mp.write_text(json.dumps(manifest))
    out=tmp_path/'analysis.json'
    assert analyze(tmp_path,out)==0
    report=json.loads(out.read_text()); assert report['complete']
    assert report['cases'][0]['history'][-1]['Qe_C']==pytest.approx(diagnostics(mesh,y,result)['Qe_C'],rel=1e-13,abs=0.)
    with pytest.raises(FileExistsError): analyze(tmp_path,out)
    case['nr']+=1; mp.write_text(json.dumps(manifest))
    with pytest.raises(ValueError,match='resolved plan'): analyze(tmp_path,tmp_path/'wrong.json')
    case['nr']-=1; mp.write_text(json.dumps(manifest))
    with raw.open('ab') as stream: stream.write(b'corrupt')
    with pytest.raises(ValueError,match='checksum'): analyze(tmp_path,tmp_path/'corrupt.json')
