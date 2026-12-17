"""Read-only, framewise checkpoint charge and optional growth diagnostics.

Caller supplies the verified original seed, anchor, plan and matching mesh
(or matching solver for optional growth). No time integration, no CLI and
no automatic historical import. Only committed frames are analyzed.
"""
import fcntl
import json
from pathlib import Path
import numpy as np
from axisymmetric_charge import planar_charge
from axisymmetric_checkpoint import anchor_digest, load_json, read_frame, validate_frame, json_new
from analyze_axisymmetric_charge_budget import components, CHARGES
from analyze_axisymmetric_growth import snapshot
from run_axisymmetric_smoke import ROOT, digest


def collection_status(rows, prefix_peak_N):
    """Sampled collection and stability; never infer completion from horizon."""
    if not rows or not np.isfinite(prefix_peak_N) or prefix_peak_N<0:
        raise ValueError('Invalid collection history')
    peak=max(prefix_peak_N,max(r['N'] for r in rows))
    def qualifies(r):
        q,rem=r['Qe_accumulated_pC'],r['Qe_remaining_pC']
        return (peak>0 and 0<=r['N']/peak<=1e-6 and r['losses_e'][1]>0
                and q>0 and 0<=rem/q<=1e-5)
    eligible=[qualifies(r) for r in rows]
    first=next((i for i,v in enumerate(eligible) if v),None)
    persistent=first is not None and all(eligible[first:])
    observed=first is not None and first<len(rows)-1
    changes={}
    for key in ('Qe_accumulated_pC','Qtotal_projected_pC'):
        if first is None or abs(rows[first][key])<=1e-14:
            changes[key]=None
        else:
            start=rows[first][key]
            changes[key]=max(abs(r[key]-start)/abs(start) for r in rows[first:])
    stable=bool(persistent and observed and all(v is not None and v<=1e-5
                                                for v in changes.values()))
    return dict(sampled_peak_N=peak, first_qualifying_ns=rows[first]['t_ns'] if first is not None else None,
                persistent_suffix=bool(persistent), observed_stability_interval=bool(observed),
                max_relative_suffix_changes=changes, collection_stable=stable)


def checkpoint_history(root, mesh, initial, targets, identity, *, max_steps,
                       anchor, growth_sim=None):
    """Analyze verified committed frames under a nonblocking shared lock.

    A partial or terminal store can provide diagnostic rows, but never a
    completed-reference claim. Optional growth reconstructs fields and RHS
    using the existing snapshot routine, not advance().
    """
    root=Path(root).resolve()
    if root.is_relative_to(ROOT.parent):
        raise ValueError('Checkpoint store must be outside repository')
    targets=np.asarray(targets,dtype=float)
    y0=np.asarray(initial,dtype=float)
    if (targets.ndim!=1 or len(targets)<2 or not np.isfinite(targets).all()
            or np.any(np.diff(targets)<=0) or targets[0]<=0
            or type(max_steps) is not int or max_steps<1
            or type(anchor['steps']) is not int or not 0<anchor['steps']<=max_steps
            or abs(anchor['time_s']-targets[0])>1e-18):
        raise ValueError('Invalid diagnostic plan')
    validate_frame(mesh,y0,anchor)
    config=json.loads(json.dumps(dict(schema_version=1,identity=identity,
        targets_s=targets.tolist(),max_steps=max_steps,
        mesh=[mesh.nr,mesh.nz,mesh.radius_m,mesh.gap_m],
        anchor_sha256=anchor_digest(y0,anchor)),allow_nan=False))
    if growth_sim is not None:
        gm=growth_sim.mesh
        if [gm.nr,gm.nz,gm.radius_m,gm.gap_m]!=config['mesh']:
            raise ValueError('Growth mesh mismatch')
        # For a pinned physical identity, verify the supplied growth solver.
        if 'field_V_m' in identity and growth_sim.Eapp!=identity['field_V_m']:
            raise ValueError('Growth applied field mismatch')
        if 'space' in identity and growth_sim.space!=identity['space']:
            raise ValueError('Growth space-charge mismatch')
    rows=[]
    records=[]
    with (root/'writer.lock').open('rb') as lock:
        fcntl.flock(lock,fcntl.LOCK_SH|fcntl.LOCK_NB)
        if load_json(root/'plan.json')!=config:
            raise ValueError('Checkpoint plan/provenance mismatch')
        paths=sorted(root.glob('frame-*.json'))
        if not paths or len(paths)>len(targets):
            raise ValueError('Invalid checkpoint inventory')
        prev=None
        net0=mesh.integral(y0[1]-y0[2]-y0[0])
        for i,path in enumerate(paths):
            if path.name!=f'frame-{i:06d}.json':
                raise ValueError('Noncontiguous checkpoint sequence')
            record=load_json(path)
            if (record['index']!=i or not np.isfinite(record['time_s'])
                    or abs(record['time_s']-targets[i])>1e-18
                    or type(record['steps']) is not int or not 0<=record['steps']<=max_steps):
                raise ValueError('Invalid checkpoint record')
            frame=read_frame(root,record)
            validate_frame(mesh,y0,frame)
            if i==0:
                if anchor_digest(y0,frame)!=config['anchor_sha256']:
                    raise ValueError('Checkpoint anchor mismatch')
            elif (frame['time_s']<=prev['time_s'] or frame['steps']<=prev['steps']
                    or np.any(frame['losses_e']<prev['losses_e'])
                    or frame['radial_weighted_loss_e']<prev['radial_weighted_loss_e']):
                raise ValueError('Invalid cumulative checkpoint history')
            y=frame['state']; loss=frame['losses_e']
            sig=frame['electron_signal_e']; side=frame['radial_weighted_loss_e']
            n,p,m=(mesh.integral(a) for a in y)
            diag=planar_charge(mesh,y0,y,loss,sig,side)
            scale=max(p,1.)
            q=components(mesh,y0,y,loss,sig,side)
            residuals=dict(relative_charge_residual=abs(mesh.integral(y[1]-y[2]-y[0])-net0-loss.sum())/scale,
                           relative_moment_residual=abs(diag['moment_residual_e'])/scale,
                           relative_eventual_residual=abs(diag['eventual_residual_e'])/scale)
            row=dict(t_ns=float(frame['time_s']*1e9),steps=frame['steps'],N=n,
                     Npositive=p,Nnegative=m,losses_e=loss.tolist(),
                     radial_weighted_loss_e=side,z_centroid_m=mesh.integral(y[0]*mesh.z[None,:])/n if n>0 else None,
                     R_rms_m=float(np.sqrt(mesh.integral(y[0]*mesh.r[:,None]**2)/n)) if n>0 else None,
                     **q,**residuals)
            if growth_sim is not None:
                g=snapshot(growth_sim,y)
                if g['instantaneous_balance_residual']>=1e-10:
                    raise ValueError('Instantaneous balance failed')
                np.testing.assert_allclose(g['N'],n,rtol=1e-12,atol=0.)
                row['growth']=g
            rows.append(row)
            records.append(dict(record_sha256=digest(path),**record))
            prev={k:frame[k] for k in ('time_s','steps','losses_e','radial_weighted_loss_e')}
        terminal_path=root/'terminal.json'
        terminal=None
        if terminal_path.exists():
            terminal=dict(sha256=digest(terminal_path),record=load_json(terminal_path))
        plan_sha=digest(root/'plan.json')
    prefix_peak=identity['sampled_prefix_peak_N']
    status=collection_status(rows,prefix_peak)
    full=len(rows)==len(targets) and terminal is None
    result=dict(schema_version=1,data_kind='synthetic_test',plan_sha256=plan_sha,
                source_sha256={k:digest(Path(__file__).with_name(k)) for k in
                    (Path(__file__).name,'axisymmetric_checkpoint.py','axisymmetric_charge.py',
                     'analyze_axisymmetric_charge_budget.py','analyze_axisymmetric_growth.py',
                     'axisymmetric.py','modern_transport.py')},
                identity=config['identity'],records=records,terminal=terminal,
                horizon_complete=full,reference_collection_verified=bool(full and status['collection_stable']),
                growth_reconstructed=growth_sim is not None,collection=status,history=rows,
                caveat='Conditional ion projections, not ionic current. Collection criteria apply to sampled states; no causal recovery attribution.')
    # Reject nonfinite scalars before returning or publishing any report.
    json.dumps(result,allow_nan=False)
    return result


def write_report(output,result):
    output=Path(output).resolve()
    if output.is_relative_to(ROOT.parent):
        raise ValueError('Output must be outside repository')
    json_new(output,result)
