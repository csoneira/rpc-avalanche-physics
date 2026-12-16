"""Combine verified historical scalar budgets and anchored checkpoint diagnostics.

No density loading, field reconstruction, integration, or scientific CLI.
The suffix must be the in-memory result of a verified checkpoint_history call;
this module validates scalar continuity, not raw checkpoint provenance again.
"""
import json
from pathlib import Path
import numpy as np
from analyze_axisymmetric_charge_budget import CHARGES
from analyze_axisymmetric_checkpoint import collection_status
from axisymmetric_restart_anchor import MANIFEST_SHA, PAYLOAD_SHA, STEPS
from run_axisymmetric_smoke import digest

PREFIX_SHA='f34d93bb34b82a81b13ac0c47fee0cef35b2c3be2680863ffababc8e91a0313b'
PREFIX_INPUTS=dict(manifest=MANIFEST_SHA,payload=PAYLOAD_SHA,
                   charge='d83de74fefac17d297ac52ad3241f40222d84385dd689cb23d7a9dda8787079c',
                   growth='cb2f5832722734a82d2bb09f50df14a5a6fead29fe23184a002c588dfbe9bf58')
COUNTS=('N','Npositive','Nnegative')


def validate_rows(rows, targets_ns):
    if not rows or len(rows)!=len(targets_ns):
        raise ValueError('History length mismatch')
    times=np.asarray([r['t_ns'] for r in rows],dtype=float)
    if not np.isfinite(times).all() or np.any(np.diff(times)<=0):
        raise ValueError('Invalid history times')
    np.testing.assert_allclose(times,targets_ns,rtol=0,atol=1e-9)
    for r in rows:
        counts=np.asarray([r[k] for k in COUNTS],dtype=float)
        q=np.asarray([r[k] for k in CHARGES],dtype=float)
        loss=np.asarray(r['losses_e'],dtype=float)
        if (loss.shape!=(3,) or not np.isfinite(np.r_[counts,q,loss]).all()
                or np.any(counts<0) or np.any(loss<0)
                or min(r[k] for k in ('Qe_remaining_pC','Qpositive_projected_pC',
                                      'Qnegative_projected_pC'))<0):
            raise ValueError('Invalid scalar charge row')
        np.testing.assert_allclose(
            [r['Qe_projected_pC'],r['Qi_projected_pC'],r['Qtotal_projected_pC']],
            [r['Qe_accumulated_pC']+r['Qe_remaining_pC'],
             r['Qpositive_projected_pC']+r['Qnegative_projected_pC'],
             r['Qe_projected_pC']+r['Qi_projected_pC']],rtol=1e-12,atol=1e-14)
    if np.any(np.diff([r['losses_e'] for r in rows],axis=0)<0):
        raise ValueError('Cumulative losses decreased')


def merge_budget(prefix, suffix, prefix_targets_ns, suffix_targets_ns, cuts_ns):
    """Merge a trusted prefix and verified analyzer result, without offsets.

    Preserve the old scalar rows and use the suffix anchor at the seam.
    Historical accepted-step counts are unknown except at seed and anchor.
    Partial histories use the actual observed endpoint, not the planned one.
    """
    prefix_targets=np.asarray(prefix_targets_ns,dtype=float)
    suffix_targets=np.asarray(suffix_targets_ns,dtype=float)
    if (prefix_targets.ndim!=1 or suffix_targets.ndim!=1
            or len(prefix_targets)<2 or len(suffix_targets)<2
            or prefix_targets[0]!=0 or not np.isfinite(prefix_targets).all()
            or not np.isfinite(suffix_targets).all()
            or np.any(np.diff(prefix_targets)<=0) or np.any(np.diff(suffix_targets)<=0)
            or abs(prefix_targets[-1]-suffix_targets[0])>1e-9):
        raise ValueError('Invalid merge plan')
    tail=suffix['history']
    if (not tail or len(tail)>len(suffix_targets)
            or suffix['schema_version']!=1 or suffix['data_kind']!='synthetic_test'):
        raise ValueError('Invalid suffix contract')
    validate_rows(prefix,prefix_targets)
    validate_rows(tail,suffix_targets[:len(tail)])
    ident=suffix['identity']
    peak=max(r['N'] for r in prefix)
    if ident['historical_frames']!=len(prefix):
        raise ValueError('Historical frame count mismatch')
    np.testing.assert_allclose(ident['sampled_prefix_peak_N'],peak,rtol=1e-12,atol=0)
    if (type(ident['historical_steps']) is not int or ident['historical_steps']<=0
            or tail[0]['steps']!=ident['historical_steps']
            or any(type(r['steps']) is not int for r in tail)
            or any(b['steps']<=a['steps'] for a,b in zip(tail,tail[1:]))):
        raise ValueError('Historical step count mismatch')
    a,b=prefix[-1],tail[0]
    np.testing.assert_allclose([a[k] for k in COUNTS],[b[k] for k in COUNTS],
                               rtol=1e-12,atol=1e-10,err_msg='Anchor population mismatch')
    np.testing.assert_allclose([a[k] for k in CHARGES],[b[k] for k in CHARGES],
                               rtol=1e-12,atol=1e-14,err_msg='Anchor charge mismatch')
    np.testing.assert_allclose(a['losses_e'],b['losses_e'],rtol=1e-12,atol=0,
                               err_msg='Anchor losses mismatch')
    # Preserve the historical growth scalars at the seam. If reconstructed
    # suffix growth is available, retain it separately rather than overwrite.
    rows=[dict(r,steps=0 if i==0 else None,origin='historical')
          for i,r in enumerate(prefix[:-1])]
    rows.append(dict(a,**{k:v for k,v in b.items() if k not in a},
                     origin='verified_anchor'))
    # Use the checkpoint's accepted-step count and actual time at the seam.
    rows[-1].update(steps=b['steps'],t_ns=b['t_ns'])
    rows.extend(dict(r,origin='continuation') for r in tail[1:])
    validate_rows(rows,np.r_[prefix_targets[:-1],suffix_targets[:len(tail)]])
    full=len(tail)==len(suffix_targets) and suffix['terminal'] is None
    if suffix['horizon_complete'] is not full:
        raise ValueError('Suffix horizon status mismatch')
    # Require exact boolean status, and never upgrade a partial store.
    status=collection_status(rows,peak)
    verified=bool(full and status['collection_stable']
                  and suffix['reference_collection_verified'] is True)

    def locate(t):
        indices=[i for i,r in enumerate(rows) if abs(r['t_ns']-t)<=1e-9]
        if len(indices)!=1:
            raise ValueError('Missing unique budget time')
        return indices[0]

    cuts=list(cuts_ns)
    if (not cuts or cuts[0]!=0 or not np.isfinite(cuts).all()
            or any(b<=a for a,b in zip(cuts,cuts[1:]))
            or cuts[-1]>suffix_targets[-1]+1e-9):
        raise ValueError('Invalid charge budget cuts')
    last=rows[-1]['t_ns']
    indices=[locate(t) for t in cuts if t<=last+1e-9]
    if indices[-1]!=len(rows)-1:
        indices.append(len(rows)-1)
    denom={k:rows[-1][k]-rows[0][k] for k in CHARGES}

    def interval(i,j):
        a,b=rows[i],rows[j]
        delta={k:b[k]-a[k] for k in CHARGES}
        return dict(start_ns=a['t_ns'],end_ns=b['t_ns'],delta_pC=delta,
                    fraction_of_observed_endpoint_change_since_seed={
                        k:delta[k]/denom[k] if abs(denom[k])>1e-14 else None for k in CHARGES},
                    new_positive_ions=b['Npositive']-a['Npositive'],
                    new_negative_ions=b['Nnegative']-a['Nnegative'],
                    electron_escape_increment_e=[y-x for x,y in zip(a['losses_e'],b['losses_e'])])

    disjoint=[interval(i,j) for i,j in zip(indices,indices[1:])]
    late=[interval(i,len(rows)-1) for i in indices[1:-1]]
    for k in CHARGES:
        np.testing.assert_allclose(sum(r['delta_pC'][k] for r in disjoint),
                                   denom[k],rtol=1e-12,atol=1e-14)
    result=dict(schema_version=1,data_kind='synthetic_test',identity=ident,
                source_sha256={Path(__file__).name:digest(__file__)},
                suffix_plan_sha256=suffix['plan_sha256'],suffix_records=suffix['records'],
                terminal=suffix['terminal'],horizon_complete=full,
                reference_collection_verified=verified,collection=status,
                observed_endpoint_ns=last,endpoint_change_since_seed_pC=denom,
                disjoint_intervals=disjoint,late_to_observed_endpoint=late,history=rows,
                caveat='All fractions share the observed endpoint denominator. Signed temporal changes are not causal rebound contributions. Ionic charges are conditional projections.')
    json.dumps(result,allow_nan=False)
    return result


def reference_budget(prefix_path, suffix):
    """Pinned AXISYM-021 coarse scalar prefix; no actual import here."""
    if digest(prefix_path)!=PREFIX_SHA:
        raise ValueError('Historical scalar budget checksum mismatch')
    doc=json.loads(Path(prefix_path).read_text())
    c=doc['series']['coarse']
    ident=suffix['identity']
    if (doc['schema_version']!=1 or doc['data_kind']!='synthetic_test'
            or c['mesh']!=[48,500] or c['gap_m']!=.0025
            or c['input_sha256']!=PREFIX_INPUTS
            or ident['manifest_sha256']!=MANIFEST_SHA or ident['payload_sha256']!=PAYLOAD_SHA
            or ident['historical_steps']!=STEPS):
        raise ValueError('Reference provenance mismatch')
    result=merge_budget(c['history'],suffix,np.arange(71)*.5,
                        np.arange(70,131)*.5,[0.,25.,30.,32.5,35.,65.])
    result['historical_budget_sha256']=PREFIX_SHA
    result['historical_inputs']=PREFIX_INPUTS
    return result
