"""Tiny numerical and fault-injection checkpoint controls only."""
import json
import numpy as np
import pytest
from test_axisymmetric import Mesh, Avalanche, neutral_seed, table
from axisymmetric_checkpoint import run_segments, read_frame, atomic_new, locked


def setup():
    m=Mesh(8,20,.001,.0025)
    y=neutral_seed(m,100.,.0004,.00006,.00006)
    return Avalanche(m,table(v=50000.,ion=2e8,attach=1e8),1e5,
                     space=True,advection='muscl'),y


def run(root,sim,y,count,guard=lambda:None,identity=None,steps=1000):
    return run_segments(root,sim,y,[0.,.1e-9,.2e-9,.3e-9],
                        identity or {'test':'tiny'},max_steps=steps,
                        max_new_segments=count,guard=guard)


def frames(root):
    return [read_frame(root,json.loads(p.read_text()))
            for p in sorted(root.glob('frame-*.json'))]


def test_restart_matches_legacy_save_boundaries(tmp_path):
    a=tmp_path/'direct'; b=tmp_path/'resume'
    sim,y=setup()
    assert run(a,sim,y,3)['status']=='completed'
    assert run(b,sim,y,1)['index']==1
    # Reconstruct solver as a fresh process would.
    sim2,y2=setup()
    assert run(b,sim2,y2,2)['status']=='completed'
    old=y.copy(); t=0.; loss=np.zeros(3); q=side=0.; steps=0
    fa,fb=frames(a),frames(b)
    for i,target in enumerate([0.,.1e-9,.2e-9,.3e-9]):
        if i:
            r=sim.advance(old,target-t,max_steps=1000-steps,track_charge=True)
            assert r['status']=='completed'
            old=r['state'];t+=r['time_s'];steps+=r['steps']
            loss+=r['losses_e'];q+=r['electron_signal_e'];side+=r['radial_weighted_loss_e']
        for f in (fa[i],fb[i]):
            np.testing.assert_array_equal(f['state'],old)
            np.testing.assert_array_equal(f['losses_e'],loss)
            assert (f['time_s'],f['steps'],f['electron_signal_e'],f['radial_weighted_loss_e'])==(t,steps,q,side)


def test_pause_guard_and_mismatched_plan(tmp_path):
    sim,y=setup()
    assert run(tmp_path,sim,y,1)['index']==1
    before={p.name:p.read_bytes() for p in tmp_path.glob('frame-*.json')}
    assert run(tmp_path,sim,y,2,guard=lambda:'low memory')['status']=='paused'
    assert {p.name:p.read_bytes() for p in tmp_path.glob('frame-*.json')}==before
    with pytest.raises(ValueError,match='provenance'):
        run(tmp_path,sim,y,2,identity={'test':'changed'})
    assert run(tmp_path,sim,y,2)['status']=='completed'


def test_corrupt_payload_and_missing_frame(tmp_path):
    sim,y=setup()
    run(tmp_path,sim,y,2)
    p=tmp_path/'frame-000001.json'
    raw=tmp_path/json.loads(p.read_text())['payload']
    with raw.open('ab') as f:
        f.write(b'corrupt')
    with pytest.raises(ValueError,match='checksum'):
        run(tmp_path,sim,y,1)
    p.rename(tmp_path/'preserved-frame.json')
    with pytest.raises(ValueError,match='Noncontiguous'):
        run(tmp_path,sim,y,1)


def test_interrupted_publication_and_lock(tmp_path):
    p=tmp_path/'record'
    def fail(s):
        s.write(b'partial')
        raise RuntimeError('injected')
    with pytest.raises(RuntimeError,match='injected'):
        atomic_new(p,fail)
    assert not p.exists()
    atomic_new(p,lambda s:s.write(b'original'))
    with pytest.raises(FileExistsError):
        atomic_new(p,lambda s:s.write(b'new'))
    assert p.read_bytes()==b'original'
    with locked(tmp_path):
        with pytest.raises(BlockingIOError):
            with locked(tmp_path):
                pytest.fail('second writer acquired lock')


def test_terminal_failure_no_retry(tmp_path):
    sim,y=setup()
    def stopped(state,*args,**kwargs):
        return dict(state=state,time_s=0.,steps=0,status='stopped: injected',
                    losses_e=np.zeros(3),electron_signal_e=0.,radial_weighted_loss_e=0.)
    sim.advance=stopped
    assert run(tmp_path,sim,y,1)['status']=='stopped'
    assert len(frames(tmp_path))==1
    record=json.loads((tmp_path/'terminal.json').read_text())
    assert (tmp_path/record['payload']).is_file()
    with pytest.raises(ValueError,match='Terminal'):
        run(tmp_path,sim,y,1)
