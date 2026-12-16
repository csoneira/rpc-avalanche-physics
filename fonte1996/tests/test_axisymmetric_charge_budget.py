"""Analytic charge-budget identities independent of transport evolution."""
import numpy as np
import pytest
from test_axisymmetric import Mesh
from analyze_axisymmetric_charge_budget import components, interval_budget, CHARGES, PC


def cell(mesh,j,count):
    a=np.zeros((mesh.nr,mesh.nz))
    a[0,j]=count/mesh.volume[0,0]
    return a


def test_neutral_seed_and_collection_projection():
    m=Mesh(4,10,.001,.002)
    y=np.array([cell(m,3,100.),cell(m,3,100.),np.zeros((4,10))])
    q=components(m,y,y,np.zeros(3),0.,0.)
    assert q['Qe_projected_pC']==pytest.approx(65*PC)
    assert q['Qpositive_projected_pC']==pytest.approx(35*PC)
    assert q['Qtotal_projected_pC']==pytest.approx(100*PC)
    z=y.copy()
    z[0]=0.
    collected=components(m,y,z,[0.,100.,0.],65.,0.)
    assert collected['Qe_remaining_pC']==0.
    for k in ('Qe_projected_pC','Qi_projected_pC','Qtotal_projected_pC'):
        assert collected[k]==pytest.approx(q[k])


def test_attachment_transfers_remaining_electron_signal_to_negative_ions():
    m=Mesh(4,10,.001,.002)
    y=np.array([cell(m,3,100.),cell(m,3,100.),np.zeros((4,10))])
    z=y.copy()
    z[0]=cell(m,3,60.)
    z[2]=cell(m,3,40.)
    q=components(m,y,z,np.zeros(3),0.,0.)
    assert q['Qe_projected_pC']==pytest.approx(39*PC)
    assert q['Qnegative_projected_pC']==pytest.approx(26*PC)
    assert q['Qpositive_projected_pC']==pytest.approx(35*PC)
    assert q['Qtotal_projected_pC']==pytest.approx(100*PC)


def test_interval_changes_use_seed_subtraction_and_signed_delta():
    rows=[]
    for t,val in [(0.,1.),(25.,3.),(35.,5.)]:
        rows.append(dict(t_ns=t,Npositive=val,Nnegative=0.,losses_e=[0.,0.,0.],
                         **{k:val for k in CHARGES}))
    rows[-1]['Qe_remaining_pC']=0.
    r=interval_budget(rows,25.,35.)
    assert r['delta_pC']['Qi_projected_pC']==2.
    assert r['fraction_of_endpoint_change_since_seed']['Qi_projected_pC']==.5
    assert r['delta_pC']['Qe_remaining_pC']==-3.
    with pytest.raises(ValueError):
        interval_budget(rows,30.,35.)
