"""Tiny hosted-only checkpoint diagnostic controls."""
import json
import numpy as np
import pytest
from test_axisymmetric_checkpoint import setup, frames
from axisymmetric_checkpoint import run_segments, locked
from analyze_axisymmetric_checkpoint import checkpoint_history, collection_status, write_report
from analyze_axisymmetric_charge_budget import components
from analyze_axisymmetric_growth import snapshot


def fixture(root,count):
    sim,y=setup()
    start=sim.advance(y,.1e-9,track_charge=True)
    assert start['status']=='completed'
    anchor={k:start[k] for k in ('state','time_s','steps','losses_e',
                                  'electron_signal_e','radial_weighted_loss_e')}
    targets=[.1e-9,.2e-9,.3e-9]
    identity=dict(test='diagnostic',sampled_prefix_peak_N=max(100.,start['N']))
    run_segments(root,sim,y,targets,identity,max_steps=1000,
                 max_new_segments=count,guard=lambda:None,anchor=anchor)
    return sim,y,targets,identity,anchor


def test_checkpoint_charge_and_optional_growth_match_existing(tmp_path,monkeypatch):
    root=tmp_path/'store'
    sim,y,t,ident,a=fixture(root,2)
    def forbidden(*args,**kwargs):
        pytest.fail('analysis advanced simulation')
    monkeypatch.setattr(sim,'advance',forbidden)
    before={p.name:p.read_bytes() for p in root.iterdir()}
    args=dict(max_steps=1000,anchor=a)
    result=checkpoint_history(root,sim.mesh,y,t,ident,**args)
    assert result['horizon_complete'] and not result['reference_collection_verified']
    assert not result['growth_reconstructed']
    growth=checkpoint_history(root,sim.mesh,y,t,ident,growth_sim=sim,**args)
    for r,g,f in zip(result['history'],growth['history'],frames(root)):
        expected=components(sim.mesh,y,f['state'],f['losses_e'],
                            f['electron_signal_e'],f['radial_weighted_loss_e'])
        assert all(r[k]==v for k,v in expected.items())
        assert 'growth' not in r and g['growth']==snapshot(sim,f['state'])
    assert {p.name:p.read_bytes() for p in root.iterdir()}==before
    out=tmp_path/'report.json'
    write_report(out,result)
    assert json.loads(out.read_text())==result
    with pytest.raises(FileExistsError):
        write_report(out,result)


def test_partial_store_and_lock_and_provenance(tmp_path):
    root=tmp_path/'store'
    sim,y,t,ident,a=fixture(root,1)
    args=dict(max_steps=1000,anchor=a)
    result=checkpoint_history(root,sim.mesh,y,t,ident,**args)
    assert not result['horizon_complete'] and not result['reference_collection_verified']
    with locked(root):
        with pytest.raises(BlockingIOError):
            checkpoint_history(root,sim.mesh,y,t,ident,**args)
    with pytest.raises(ValueError,match='provenance'):
        checkpoint_history(root,sim.mesh,y,t,dict(ident,test='changed'),**args)
    p=root/'frame-000001.json'
    payload=root/json.loads(p.read_text())['payload']
    with payload.open('ab') as stream:
        stream.write(b'corrupt')
    with pytest.raises(ValueError,match='checksum'):
        checkpoint_history(root,sim.mesh,y,t,ident,**args)


def test_collection_requires_persistent_stable_suffix_and_prefix_peak():
    def row(t,n,q=2.,rem=1e-6,total=10.):
        return dict(t_ns=t,N=n,losses_e=[0.,100.,0.],
                    Qe_accumulated_pC=q,Qe_remaining_pC=rem,Qtotal_projected_pC=total)
    rows=[row(35,1e7),row(40,50),row(45,1)]
    s=collection_status(rows,1e8)
    assert s['first_qualifying_ns']==40 and s['collection_stable']
    assert not collection_status(rows[:2],1e8)['collection_stable']
    assert not collection_status(rows+[row(50,200)],1e8)['collection_stable']
    assert not collection_status(rows+[row(50,0,total=10.01)],1e8)['collection_stable']
    assert not collection_status(rows,1e7)['collection_stable']
