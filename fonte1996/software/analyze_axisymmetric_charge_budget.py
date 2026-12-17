"""Species-resolved charge budgets of preserved synthetic trajectories.

No transport or Poisson solve. Actual electron signal is stage-integrated;
future electron/ion signals are conditional ideal-planar projections only.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.constants import e
from axisymmetric import Mesh
from axisymmetric_charge import planar_charge
from analyze_axisymmetric_geometry_law import RUNS, checked
from run_axisymmetric_smoke import ROOT, digest

# Immutable manifest and payload identities, independently published.
RAW = {
    'coarse': ('91bda3672823ad70d673c6cab6073fc3d55dec2bd55be1cb1ba3f1d5c8bfe1ba',
               '69f48b8867ee1e9ed84f05ee813b34d753e7990562a114072319786d50af81b6',500),
    'fine': ('8335927949758900984f9f304b6fbebcb0b45baa50d3e3f5aa99fb4685b9c8ec',
             '1574bd4466235319bdab6f3acc630abdba950df5bff8053615c9cad6b41c02d9',1000),
    'long': ('a8860f7084c44f2ab480d63f31982bff261849c575eb6e9310d32a9270a769a9',
             '801bf5988e6ffaa51ebd4f3b857815c260451000ee21f6c06db597a33f0cef79',700),
}
CHARGES = ('Qe_accumulated_pC','Qe_remaining_pC','Qe_projected_pC',
           'Qpositive_projected_pC','Qnegative_projected_pC',
           'Qi_projected_pC','Qtotal_projected_pC')
CUTS = (0.,25.,30.,32.5,35.)
PC = e*1e12


def components(mesh, initial, state, loss, signal, side):
    """Split the existing planar conditional eventual-charge contract."""
    q = planar_charge(mesh, initial, state, loss, signal, side)
    ne,np_,nm = np.asarray(state)
    w = mesh.z[None,:]/mesh.gap_m
    qe = PC*signal
    rem = PC*mesh.integral(ne*(1-w))
    pos = PC*mesh.integral(np_*w)
    neg = PC*mesh.integral(nm*(1-w))
    out = dict(Qe_accumulated_pC=qe,Qe_remaining_pC=rem,
               Qe_projected_pC=qe+rem,Qpositive_projected_pC=pos,
               Qnegative_projected_pC=neg,Qi_projected_pC=pos+neg,
               Qtotal_projected_pC=qe+rem+pos+neg)
    np.testing.assert_allclose(out['Qtotal_projected_pC'],
                               q['Qtotal_eventual_C']*1e12,rtol=1e-12,atol=1e-14)
    np.testing.assert_allclose(qe,q['Qe_moment_C']*1e12,rtol=1e-10,atol=1e-13)
    return out


def interval_budget(rows, start, end):
    def at(t):
        candidates = [r for r in rows if abs(r['t_ns']-t)<=1e-9]
        if len(candidates)!=1:
            raise ValueError('Missing unique budget time')
        return candidates[0]
    a,b,initial = at(start),at(end),at(0.)
    delta = {k:b[k]-a[k] for k in CHARGES}
    # Fraction of endpoint change since seed; not a causal attribution.
    fraction = {k:delta[k]/(b[k]-initial[k]) if abs(b[k]-initial[k])>1e-14 else None
                for k in CHARGES}
    return dict(start_ns=start,end_ns=end,delta_pC=delta,
                fraction_of_endpoint_change_since_seed=fraction,
                new_positive_ions=b['Npositive']-a['Npositive'],
                new_negative_ions=b['Nnegative']-a['Nnegative'],
                electron_escape_increment_e=[x-y for x,y in zip(b['losses_e'],a['losses_e'])])


def series(tag, root, charge_path, growth_path):
    case,gap,_,gh,ch = RUNS[tag]
    mh,ph,nz = RAW[tag]
    root = Path(root).resolve()
    mp = root/'manifest.json'
    manifest = checked(mp,mh)
    charge,growth = checked(charge_path,ch),checked(growth_path,gh)
    if (manifest['schema_version']!=1 or manifest['data_kind']!='synthetic_test'
            or manifest['weighting']!='ideal planar z/g' or manifest['space'] is not True
            or manifest['gap_m']!=gap or manifest['outer_radius_m']!=.001
            or len(manifest['cases'])!=1 or len(manifest['planned_cases'])!=1
            or charge['schema_version']!=1 or not charge['complete']
            or charge['manifest_sha256']!=mh or len(charge['cases'])!=1
            or charge['cases'][0]['name']!=case or charge['cases'][0]['status']!='completed'
            or growth['schema_version']!=1 or growth['data_kind']!='synthetic_test'
            or growth['case']!=case or growth['input_manifest_sha256']!=mh
            or growth['payload_sha256']!=ph):
        raise ValueError('Unexpected saved trajectory contract')
    c = manifest['cases'][0]
    if (c['name']!=case or c['status']!='completed' or c['sha256']!=ph
            or any(c.get(k)!=v for k,v in manifest['planned_cases'][0].items())
            or (c['nr'],c['nz'],c['duration_ns'],c['save_ns'],c['Eapp_V_m'])!=(48,nz,35.,.5,900000.)):
        raise ValueError('Unexpected case')
    raw=(root/c['file']).resolve()
    if not raw.is_relative_to(root) or digest(raw)!=ph:
        raise ValueError('Payload checksum/path mismatch')
    m=Mesh(48,nz,.001,gap)
    h=charge['cases'][0]['history']
    g=growth['history']
    rows=[]
    with np.load(raw,allow_pickle=False) as data:
        np.testing.assert_array_equal(data['r_m'],m.r)
        np.testing.assert_array_equal(data['z_m'],m.z)
        ts=data['times_s']*1e9
        y=data['densities']
        losses=data['losses_e']
        sig=data['electron_signal_e']
        side=data['radial_weighted_loss_e']
        np.testing.assert_allclose(ts,np.arange(71)*.5,rtol=0,atol=1e-9)
        np.testing.assert_allclose([r['t_ns'] for r in h],ts,rtol=0,atol=1e-9)
        np.testing.assert_allclose([r['t_ns'] for r in g],ts,rtol=0,atol=1e-9)
        if (y.shape!=(71,3,m.nr,m.nz) or losses.shape!=(71,3)
                or sig.shape!=(71,) or side.shape!=(71,)
                or not all(np.isfinite(a).all() for a in (y,losses,sig,side))
                or np.any(y<0) or np.any(losses<0) or np.any(np.diff(losses,axis=0)<0)
                or np.any(losses[0]!=0) or sig[0]!=0 or side[0]!=0):
            raise ValueError('Invalid saved arrays')
        for t,state,loss,s,wside,cr,gr in zip(ts,y,losses,sig,side,h,g):
            counts=[m.integral(a) for a in state]
            np.testing.assert_allclose(counts,[cr['N'],cr['Npositive'],cr['Nnegative']],rtol=1e-12,atol=1e-10)
            np.testing.assert_allclose(counts[0],gr['N'],rtol=1e-12,atol=1e-10)
            np.testing.assert_allclose(loss,cr['losses_e'],rtol=1e-12,atol=0)
            q=components(m,y[0],state,loss,s,wside)
            np.testing.assert_allclose([q['Qe_accumulated_pC'],q['Qtotal_projected_pC']],
                                       [cr['Qe_C']*1e12,cr['Qtotal_eventual_C']*1e12],
                                       rtol=1e-12,atol=1e-14)
            if gr['instantaneous_balance_residual']>=1e-10 or any(
                    cr[k]>=1e-10 for k in ('relative_charge_residual','relative_moment_residual',
                                           'relative_eventual_residual')):
                raise ValueError('Saved balance contract failed')
            rows.append(dict(t_ns=float(t),N=counts[0],Npositive=counts[1],Nnegative=counts[2],
                             losses_e=loss.tolist(),F=gr['F_reaction'],
                             loss_over_net_reaction=gr['loss_over_net_reaction'],**q))
    intervals=[interval_budget(rows,a,b) for a,b in zip(CUTS[:-1],CUTS[1:])]
    late=[interval_budget(rows,a,35.) for a in CUTS[1:-1]]
    return dict(gap_m=gap,mesh=[48,nz],input_sha256=dict(manifest=mh,payload=ph,charge=ch,growth=gh),
                history=rows,disjoint_intervals=intervals,late_to_endpoint=late,
                endpoint_remaining_N_over_peak=rows[-1]['N']/max(r['N'] for r in rows),
                endpoint_projected_electron_fraction=rows[-1]['Qe_projected_pC']/rows[-1]['Qtotal_projected_pC'])


def analyze(paths,output):
    output=Path(output).resolve()
    if output.is_relative_to(ROOT.parent) or output.exists():
        raise ValueError('Require new external output')
    result=dict(schema_version=1,data_kind='synthetic_test',
                source_sha256={k:digest(Path(__file__).with_name(k)) for k in
                    (Path(__file__).name,'axisymmetric.py','axisymmetric_charge.py',
                     'analyze_axisymmetric_geometry_law.py','run_axisymmetric_smoke.py')},
                series={k:series(k,paths[k+'_root'],paths[k+'_charge'],paths[k+'_growth']) for k in RUNS},
                caveat='Stationary ions; projections assume no further reactions or lateral loss. Interval changes are not causal contributions of rebound.')
    with output.open('x') as stream:
        stream.write(json.dumps(result,indent=2,allow_nan=False)+'\n')
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in RUNS:
        for kind in ('root','charge','growth'):
            p.add_argument('--'+k+'-'+kind,type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    args=vars(p.parse_args())
    out=args.pop('output')
    analyze(args,out)


if __name__=='__main__':
    main()
