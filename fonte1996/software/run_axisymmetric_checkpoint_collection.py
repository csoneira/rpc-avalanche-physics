"""Bounded reference checkpoint driver, not an execution authorization.

Import, advance and charge analysis are separate invocations. Local use
requires an explicitly authorized packet and a separately enforced OS cap.
"""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace
from axisymmetric_resource_guard import resource_guard, thread_guard

MAX_SEGMENTS=5


def check_paths(historical,prefix,store,report,evidence):
    paths=[Path(p).resolve() for p in (historical,prefix,store,report)]
    h,p,s,r=paths
    evidence=Path(evidence).resolve()
    repo=Path(__file__).resolve().parents[2]
    if (any(not x.is_relative_to(evidence) or x==evidence
            or x.is_relative_to(repo) for x in paths)
            or not h.is_dir() or not p.is_file()
            or not s.parent.is_dir() or not r.parent.is_dir()
            or r.exists() or s==h or s.is_relative_to(h) or h.is_relative_to(s)
            or p.is_relative_to(s) or s.is_relative_to(p)
            or r.is_relative_to(s) or r.is_relative_to(h)
            or r==p or r.is_relative_to(p) or p.is_relative_to(r)
            or h.is_relative_to(r) or s.is_relative_to(r)):
        raise ValueError('Require distinct external evidence paths and fresh report')
    return paths


def dispatch(phase, historical, prefix, store, report, segments, *, evidence):
    if (phase not in ('import','advance','analyze')
            or type(segments) is not int
            or (phase=='advance' and not 1<=segments<=MAX_SEGMENTS)
            or (phase!='advance' and segments!=0)):
        raise ValueError('Invalid bounded phase or segment count')
    historical,prefix,store,report=check_paths(historical,prefix,store,report,evidence)
    if phase=='import' and store.exists():
        raise ValueError('Import requires a new checkpoint directory')
    if phase!='import' and not (store/'frame-000000.json').is_file():
        raise ValueError('Verified import must precede continuation')
    def guard():
        return thread_guard() or resource_guard(store.parent)
    reason=guard()
    if reason:
        return dict(status='blocked',phase=phase,reason=reason)
    # Numerical imports occur only inside the protected process.
    import numpy as np
    from axisymmetric import Mesh, Avalanche
    from modern_transport import TransportTable
    from axisymmetric_restart_anchor import load_reference_anchor
    from axisymmetric_checkpoint import run_segments
    from analyze_axisymmetric_checkpoint import checkpoint_history, write_report
    from analyze_axisymmetric_continuation_budget import reference_budget, PREFIX_SHA
    from run_axisymmetric_smoke import TABLE, digest

    if digest(prefix)!=PREFIX_SHA:
        raise ValueError('Historical scalar budget checksum mismatch')
    reason=guard()
    if reason:
        return dict(status='blocked',phase=phase,reason=reason)
    plan=load_reference_anchor(historical)
    m=Mesh(48,500,.001,.0025)
    plan['identity']['driver_source_sha256']={
        k:digest(Path(__file__).with_name(k)) for k in
        (Path(__file__).name,'axisymmetric_resource_guard.py',
         'analyze_axisymmetric_checkpoint.py','analyze_axisymmetric_continuation_budget.py',
         'analyze_axisymmetric_charge_budget.py','analyze_axisymmetric_growth.py')}
    reason=guard()
    if reason:
        return dict(status='blocked',phase=phase,reason=reason)
    if phase=='import':
        # No Poisson construction or time advance is needed to persist
        # and verify a historical state.
        imported=run_segments(store,SimpleNamespace(mesh=m),**plan,
                              max_new_segments=0,guard=guard)
        if imported.get('index')!=0 or imported.get('reason'):
            return dict(imported,phase=phase,store=str(store))
        reason=guard()
        if reason:
            return dict(status='blocked',phase=phase,reason=reason)
        suffix=checkpoint_history(store,m,**plan)
        result=reference_budget(prefix,suffix)
        if len(suffix['history'])!=1 or suffix['horizon_complete']:
            raise ValueError('Import must contain exactly the anchor')
        reason=guard()
        if reason:
            return dict(status='blocked',phase=phase,reason=reason)
        receipt=dict(status='imported',phase=phase,store=str(store),
                     plan_sha256=suffix['plan_sha256'],anchor_record=suffix['records'][0],
                     anchor=suffix['history'][0],historical_budget_sha256=result['historical_budget_sha256'],
                     historical_inputs=result['historical_inputs'],
                     historical_steps=plan['anchor']['steps'],
                     historical_frames=plan['identity']['historical_frames'],
                     observed_endpoint_ns=result['observed_endpoint_ns'],
                     reference_collection_verified=False)
        write_report(report,receipt)
        return receipt
    # Revalidate existing frames and the historical scalar seam before
    # either advancing or reporting. No growth reconstruction here.
    suffix=checkpoint_history(store,m,**plan)
    result=reference_budget(prefix,suffix)
    if phase=='analyze':
        result['suffix_diagnostics_source_sha256']=suffix['source_sha256']
        result['driver_phase']=phase
        reason=guard()
        if reason:
            return dict(status='blocked',phase=phase,reason=reason)
        write_report(report,result)
        return dict(status='analyzed',phase=phase,report=str(report),
                    sha256=digest(report),horizon_complete=result['horizon_complete'],
                    reference_collection_verified=result['reference_collection_verified'])

    if suffix['terminal'] is not None:
        raise ValueError('Terminal checkpoint evidence; no advance')
    reason=guard()
    if reason:
        return dict(status='blocked',phase=phase,reason=reason)
    # Construct the numerical solver only during an advance invocation.
    table=TransportTable(np.loadtxt(TABLE/'transport.csv',delimiter=',',skiprows=1),
                         json.loads((TABLE/'transport.json').read_text()))
    if table.metadata['data_kind']!='synthetic_test':
        raise ValueError('Transport data kind mismatch')
    sim=Avalanche(m,table,900000.,space=True,cfl=.4,advection='muscl')
    result=run_segments(store,sim,**plan,max_new_segments=segments,guard=guard)
    result=dict(result,phase=phase,store=str(store))
    write_report(report,result)
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--phase',required=True,choices=('import','advance','analyze'))
    for k in ('historical','prefix','store','report'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--segments',type=int,default=0)
    a=p.parse_args()
    evidence=Path.home()/'.local/state/rpc-avalanche-physics/axisym-evidence'
    result=dispatch(**vars(a),evidence=evidence)
    print(json.dumps(result,allow_nan=False),flush=True)
    return int(result['status'] in ('blocked','stopped') or bool(result.get('reason')))


if __name__=='__main__':
    raise SystemExit(main())
