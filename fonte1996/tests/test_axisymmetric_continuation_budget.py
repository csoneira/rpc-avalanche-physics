"""Tiny hosted scalar-history merge controls; no real data or integration."""
import copy
import numpy as np
import pytest
from analyze_axisymmetric_continuation_budget import merge_budget, reference_budget


def row(t,n,q,rem,pos,neg,steps=None):
    r=dict(t_ns=t,N=n,Npositive=100.+t,Nnegative=0.,losses_e=[0.,t,0.],
           Qe_accumulated_pC=q,Qe_remaining_pC=rem,Qe_projected_pC=q+rem,
           Qpositive_projected_pC=pos,Qnegative_projected_pC=neg,
           Qi_projected_pC=pos+neg,Qtotal_projected_pC=q+rem+pos+neg)
    if steps is not None:
        r['steps']=steps
    return r


def fixture():
    prefix=[row(0,100,0,1,1,0),row(1,1e8,1,2,3,1),row(2,1e6,3,2,5,1)]
    tail=[dict(prefix[-1],steps=4115),row(3,10,5,0,6,1,4116),
          row(4,0,5,0,6,1,4117)]
    suffix=dict(schema_version=1,data_kind='synthetic_test',history=tail,
                identity=dict(historical_frames=3,historical_steps=4115,sampled_prefix_peak_N=1e8),
                terminal=None,horizon_complete=True,reference_collection_verified=True,
                plan_sha256='test',records=[])
    return prefix,suffix


def merge(prefix,suffix):
    return merge_budget(prefix,suffix,[0.,1.,2.],[2.,3.,4.],[0.,1.,2.,4.])


def test_merge_preserves_seam_and_common_denominator():
    prefix,suffix=fixture()
    before=copy.deepcopy((prefix,suffix))
    result=merge(prefix,suffix)
    rows=result['history']
    assert [r['t_ns'] for r in rows]==[0,1,2,3,4]
    assert [r['steps'] for r in rows]==[0,None,4115,4116,4117]
    assert rows[-1]['Qe_accumulated_pC']==5
    assert result['reference_collection_verified']
    for k in ('Qe_accumulated_pC','Qtotal_projected_pC'):
        assert sum(r['fraction_of_observed_endpoint_change_since_seed'][k]
                   for r in result['disjoint_intervals'])==pytest.approx(1.)
    assert result['disjoint_intervals'][0]['fraction_of_observed_endpoint_change_since_seed']['Qe_accumulated_pC']==.2
    assert (prefix,suffix)==before


def test_partial_history_uses_observed_endpoint():
    prefix,suffix=fixture()
    suffix['history']=suffix['history'][:2]
    suffix['horizon_complete']=False
    suffix['reference_collection_verified']=False
    result=merge(prefix,suffix)
    assert result['observed_endpoint_ns']==3
    assert not result['reference_collection_verified']
    assert result['disjoint_intervals'][-1]['end_ns']==3
    suffix['horizon_complete']=True
    with pytest.raises(ValueError,match='horizon'):
        merge(prefix,suffix)


def test_mismatched_anchor_and_steps_rejected():
    prefix,suffix=fixture()
    suffix['history'][0]['N']+=10
    with pytest.raises(AssertionError,match='Anchor population'):
        merge(prefix,suffix)
    prefix,suffix=fixture()
    suffix['history'][0]['steps']-=1
    with pytest.raises(ValueError,match='step count'):
        merge(prefix,suffix)


def test_unpinned_prefix_rejected(tmp_path):
    p=tmp_path/'result.json'
    p.write_text('{}')
    with pytest.raises(ValueError,match='checksum'):
        reference_budget(p,{})
