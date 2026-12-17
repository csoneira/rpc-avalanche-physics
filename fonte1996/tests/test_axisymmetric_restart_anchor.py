"""Manufactured absolute-time anchors; no private data and no large runs."""
import json
import numpy as np
import pytest
from test_axisymmetric_checkpoint import setup, frames
from axisymmetric_checkpoint import run_segments
from axisymmetric_restart_anchor import load_reference_anchor


def test_anchor_preserves_absolute_time_and_cumulative_signal(tmp_path):
    sim,y=setup()
    targets=[0.,.1e-9,.2e-9,.3e-9]
    a=tmp_path/'direct'
    opts=dict(max_steps=1000,guard=lambda:None)
    assert run_segments(a,sim,y,targets,{'test':'direct'},
                        max_new_segments=3,**opts)['status']=='completed'
    direct=frames(a)
    anchor=direct[1]
    b=tmp_path/'resume'
    ident={'test':'anchor','historical_steps':anchor['steps']}
    assert run_segments(b,sim,y,targets[1:],ident,anchor=anchor,
                        max_new_segments=1,**opts)['index']==1
    sim2,y2=setup()
    assert run_segments(b,sim2,y2,targets[1:],ident,anchor=anchor,
                        max_new_segments=1,**opts)['status']=='completed'
    resumed=frames(b)
    assert len(resumed)==3
    for actual,expected in zip(resumed,direct[1:]):
        for k in ('state','losses_e'):
            np.testing.assert_array_equal(actual[k],expected[k])
        for k in ('time_s','steps','electron_signal_e','radial_weighted_loss_e'):
            assert actual[k]==expected[k]
    assert resumed[0]['electron_signal_e']>0
    assert resumed[0]['steps']>0


def test_anchor_identity_and_global_step_budget(tmp_path):
    sim,y=setup()
    a=sim.advance(y,.1e-9,track_charge=True)
    anchor={k:a[k] for k in ('state','time_s','steps','losses_e',
                              'electron_signal_e','radial_weighted_loss_e')}
    assert a['status']=='completed'
    opts=dict(max_steps=anchor['steps'],max_new_segments=0,guard=lambda:None)
    ident={'test':'budget'}
    targets=[.1e-9,.2e-9]
    assert run_segments(tmp_path,sim,y,targets,ident,anchor=anchor,**opts)['index']==0
    changed=dict(anchor,steps=anchor['steps']-1)
    if changed['steps']>0:
        with pytest.raises(ValueError,match='provenance'):
            run_segments(tmp_path,sim,y,targets,ident,anchor=changed,**opts)
    with pytest.raises(ValueError,match='Invalid restart anchor'):
        run_segments(tmp_path,sim,y,targets,ident,anchor=dict(anchor,time_s=0.),**opts)
    opts['max_new_segments']=1
    result=run_segments(tmp_path,sim,y,targets,ident,anchor=anchor,**opts)
    assert result['status']=='stopped' and result['reason']=='step budget'
    assert len(frames(tmp_path))==1
    assert json.loads((tmp_path/'terminal.json').read_text())['status']=='step budget'


def test_unpinned_historical_manifest_rejected(tmp_path):
    (tmp_path/'manifest.json').write_text('{}')
    with pytest.raises(ValueError,match='checksum'):
        load_reference_anchor(tmp_path)
