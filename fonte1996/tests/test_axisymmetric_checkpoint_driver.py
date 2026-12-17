"""Hosted tiny positive-path dispatch integration; no real host or archive access.

Only resource checks, historical loader and reference-specific pin constants
are substituted. The actual solver, checkpoint store, charge analyzer and
scalar merge run on a small synthetic manufactured history.
"""
import json
import numpy as np
import pytest
from test_axisymmetric import Mesh, Avalanche, neutral_seed
import axisymmetric
import axisymmetric_restart_anchor as anchor_module
import analyze_axisymmetric_continuation_budget as budget_module
import run_axisymmetric_checkpoint_collection as driver
from run_axisymmetric_smoke import TABLE,digest
from modern_transport import TransportTable
from analyze_axisymmetric_charge_budget import components


def fixture(tmp_path,monkeypatch):
    hist=tmp_path/'historical'; hist.mkdir()
    prefix=tmp_path/'prefix.json'
    store=tmp_path/'store'
    mesh=Mesh(8,20,.001,.0025)
    y=neutral_seed(mesh,100.,.0004,.00006,.00006)
    table=TransportTable(np.loadtxt(TABLE/'transport.csv',delimiter=',',skiprows=1),
                         json.loads((TABLE/'transport.json').read_text()))
    sim=Avalanche(mesh,table,900000.,space=True,cfl=.4,advection='muscl')
    r=sim.advance(y,.1e-9,track_charge=True)
    assert r['status']=='completed'
    anchor={k:r[k] for k in ('state','time_s','steps','losses_e',
                              'electron_signal_e','radial_weighted_loss_e')}
    def row(t,state,loss,sig,side):
        n,p,m=(mesh.integral(a) for a in state)
        return dict(t_ns=t,N=n,Npositive=p,Nnegative=m,losses_e=loss.tolist(),
                    **components(mesh,y,state,loss,sig,side))
    rows=[row(0.,y,np.zeros(3),0.,0.),
          row(r['time_s']*1e9,r['state'],r['losses_e'],r['electron_signal_e'],
              r['radial_weighted_loss_e'])]
    prefix.write_text(json.dumps(rows,allow_nan=False))
    prefix_sha=digest(prefix)
    def load(_):
        return dict(initial=y.copy(),anchor=dict(anchor),targets=np.array([.1e-9,.2e-9,.3e-9]),
                    identity=dict(historical_frames=2,historical_steps=r['steps'],
                                  sampled_prefix_peak_N=max(x['N'] for x in rows)),
                    max_steps=1000)
    def merge(p,suffix):
        assert digest(p)==prefix_sha
        result=budget_module.merge_budget(json.loads(p.read_text()),suffix,
                                          [0.,.1],[.1,.2,.3],[0.,.1,.3])
        result.update(historical_budget_sha256=prefix_sha,historical_inputs={'test':'manufactured'})
        return result
    monkeypatch.setattr(driver,'thread_guard',lambda:None)
    monkeypatch.setattr(driver,'resource_guard',lambda p:None)
    monkeypatch.setattr(axisymmetric,'Mesh',lambda *args,**kwargs:mesh)
    monkeypatch.setattr(anchor_module,'load_reference_anchor',load)
    monkeypatch.setattr(budget_module,'PREFIX_SHA',prefix_sha)
    monkeypatch.setattr(budget_module,'reference_budget',merge)
    return hist,prefix,store,anchor


def test_import_advance_analyze_pipeline(tmp_path,monkeypatch):
    hist,prefix,store,anchor=fixture(tmp_path,monkeypatch)
    calls=[]
    original=axisymmetric.Avalanche.advance
    def spy(self,*args,**kwargs):
        calls.append(kwargs)
        return original(self,*args,**kwargs)
    monkeypatch.setattr(axisymmetric.Avalanche,'advance',spy)
    def run(phase,n=0,name=None):
        return driver.dispatch(phase,hist,prefix,store,tmp_path/(name or phase+'.json'),
                               n,evidence=tmp_path)
    receipt=run('import')
    assert receipt['status']=='imported' and calls==[]
    assert receipt['anchor']['steps']==anchor['steps']
    assert receipt['historical_frames']==2
    assert len(list(store.glob('frame-*.json')))==1
    assert json.loads((tmp_path/'import.json').read_text())==receipt
    partial=run('analyze',name='partial.json')
    assert not partial['horizon_complete'] and calls==[]
    assert len(json.loads((tmp_path/'partial.json').read_text())['history'])==2
    assert run('advance',1,name='advance1.json')['index']==1
    assert len(calls)==1
    assert run('advance',1,name='advance2.json')['status']=='completed'
    assert len(calls)==2
    before={p.name:digest(p) for p in store.iterdir()}
    final=run('analyze')
    assert final['horizon_complete'] and not final['reference_collection_verified']
    assert len(calls)==2
    assert {p.name:digest(p) for p in store.iterdir()}==before
    data=json.loads((tmp_path/'analyze.json').read_text())
    np.testing.assert_allclose([r['t_ns'] for r in data['history']],[0.,.1,.2,.3],rtol=0,atol=1e-9)
    assert data['history'][1]['steps']==anchor['steps']
    assert data['history'][-1]['steps']>anchor['steps']
    assert data['history'][-1]['Qe_accumulated_pC']>data['history'][1]['Qe_accumulated_pC']


def test_import_rejects_bad_scalar_seam_before_advancement(tmp_path,monkeypatch):
    hist,prefix,store,anchor=fixture(tmp_path,monkeypatch)
    merge=budget_module.reference_budget
    def reject(p,suffix):
        bad=dict(suffix,history=[dict(suffix['history'][0],N=suffix['history'][0]['N']+100.)])
        return merge(p,bad)
    monkeypatch.setattr(budget_module,'reference_budget',reject)
    def forbidden(*args,**kwargs):
        pytest.fail('must not advance')
    monkeypatch.setattr(axisymmetric.Avalanche,'advance',forbidden)
    with pytest.raises(AssertionError,match='Anchor population'):
        driver.dispatch('import',hist,prefix,store,tmp_path/'import.json',0,evidence=tmp_path)
    assert not (tmp_path/'import.json').exists()
    # The committed anchor is preserved but cannot bypass the seam check.
    with pytest.raises(AssertionError,match='Anchor population'):
        driver.dispatch('advance',hist,prefix,store,tmp_path/'advance.json',1,evidence=tmp_path)
    assert len(list(store.glob('frame-*.json')))==1
