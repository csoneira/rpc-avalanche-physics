"""Exploratory geometry-aware coefficient closure on pinned synthetic data.

Train coarse saved states and their frozen electrostatic controls only.
Score held-out fine numerical states and self-consistent longer-gap states.
No Poisson solve, transport integration, population or charge prediction.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from scipy.special import expit, jn_zeros
from analyze_axisymmetric_reduced import branch, errors
from run_axisymmetric_smoke import ROOT, digest

# case, gap, expected qualifying count, growth hash, charge hash
RUNS = {
    'coarse': ('growth_9kvcm_extended', .0025, 66,
               'cb2f5832722734a82d2bb09f50df14a5a6fead29fe23184a002c588dfbe9bf58',
               'd83de74fefac17d297ac52ad3241f40222d84385dd689cb23d7a9dda8787079c'),
    'fine': ('growth_9kvcm_extended_axial2', .0025, 66,
             '1acf4435c25927cd74def91c288147314362aa7f4adfb536cd09934637adb25d',
             '0a3fe2bf228176278e1d4716373be2612d19d4fa841daedf7000d88a9121fb40'),
    'long': ('growth_9kvcm_gap35', .0035, 71,
             '84c7b66ddfaed414dc39f8687642a59d4ca274407ef6f0625a3d52b383f2e825',
             '89a185fc003d0fe4d589c1c5f36d918e2e48c86c635e1e559f30c23cc49c5136'),
}
FROZEN_SHA = '5330210e1d7a511816731b1abcf1a8ee79c76516a613bdda368fd5e7a3bbd8e7'
SHIFTS = (0., .0005, .001, .002)
RADIUS = .001
K_MODE = float(2*jn_zeros(0,1)[0])
MODELS = ('m3', 'floor', 'geometry_fixed', 'geometry_free')


def checked(path, expected):
    if digest(path) != expected:
        raise ValueError('Input checksum mismatch: '+str(path))
    return json.loads(Path(path).read_text())


def trajectory(growth_path, charge_path, spec):
    case, gap, count, gh, ch = spec
    g, c = checked(growth_path, gh), checked(charge_path, ch)
    if (g['schema_version'] != 1 or g['data_kind'] != 'synthetic_test'
            or g['case'] != case or c['schema_version'] != 1 or not c['complete']
            or len(c['cases']) != 1 or c['cases'][0]['name'] != case
            or c['cases'][0]['status'] != 'completed'
            or c['manifest_sha256'] != g['input_manifest_sha256']):
        raise ValueError('Unexpected trajectory contract')
    h, q = g['history'], c['cases'][0]['history']
    ts = np.arange(71)*.5
    np.testing.assert_allclose([r['t_ns'] for r in h], ts, rtol=0, atol=1e-9)
    np.testing.assert_allclose([r['t_ns'] for r in q], ts, rtol=0, atol=1e-9)
    np.testing.assert_allclose([r['N'] for r in h], [r['N'] for r in q], rtol=1e-12, atol=0)
    np.testing.assert_allclose([r['alpha_nominal_m_inv'] for r in h],
                               8302.722482048692, rtol=1e-10, atol=0)
    b = branch(h)
    if len(b) != count:
        raise ValueError('Qualifying branch changed')
    d = gap-np.asarray([r['z_centroid_m'] for r in q[:count]], dtype=float)
    a = np.column_stack((b[:,0], b[:,1], d, b[:,2], np.ones(count)))
    validate_rows(a)
    return a


def validate_rows(a):
    # columns: t ns, N electrons, anode distance m, observed F, fit weight
    if (a.ndim != 2 or a.shape[1] != 5 or not np.isfinite(a).all()
            or np.any(a[:,1] <= 0) or np.any(a[:,2] <= 0)
            or np.any(a[:,4] <= 0)):
        raise ValueError('Invalid closure data')


def frozen_rows(data, tag, actual):
    s = data['series'][tag]
    expected_mesh = [48,500 if tag == 'coarse' else 1000]
    if s['mesh'] != expected_mesh or s['input_sha256']['growth'] != RUNS[tag][3]:
        raise ValueError('Frozen provenance mismatch')
    rows = s['rows']
    np.testing.assert_allclose([r['t_ns'] for r in rows],
                               [0., *np.arange(25.,33.,.5)], rtol=0, atol=1e-9)
    out = []
    for r in rows:
        t = r['t_ns']
        ref = actual[round(t/.5)]
        if set(r['conditions']) != {str(x) for x in SHIFTS}:
            raise ValueError('Unexpected shift inventory')
        for shift in SHIFTS:
            v = r['conditions'][str(shift)]
            np.testing.assert_allclose(v['N'], ref[1], rtol=1e-12, atol=0)
            np.testing.assert_allclose(v['distance_to_anode_m'], ref[2]+shift,
                                       rtol=1e-12, atol=1e-15)
            if shift == 0:
                np.testing.assert_allclose(v['F'], ref[3], rtol=1e-12, atol=0)
            if t > 1e-9: # t=0 already represented by actual trajectory
                out.append([t,v['N'],v['distance_to_anode_m'],v['F'],.25])
    a = np.asarray(out,dtype=float)
    validate_rows(a)
    return a


def predict(model, n, d, p):
    n, d = np.asarray(n,dtype=float), np.asarray(d,dtype=float)
    if (not np.isfinite(n).all() or not np.isfinite(d).all()
            or np.any(n<=0) or np.any(d<=0)):
        raise ValueError('Invalid prediction state')
    shape = expit(-p[1]*(np.log(n)-p[0]))
    if model == 'm3':
        return shape
    floor = p[2]
    base = floor+(1-floor)*shape
    if model == 'floor':
        return base
    if model not in ('geometry_fixed','geometry_free'):
        raise ValueError('Unknown model')
    k = K_MODE if model == 'geometry_fixed' else p[4]
    # Leading radial-mode round-trip decay motivates the fixed k.
    # This is a phenomenological coefficient correction, not an exact field law.
    return base+p[3]*(n/1e7)*np.exp(-k*d/RADIUS)


def fit(model, a):
    validate_rows(a)
    _, n, d, y, w = a.T
    lo, hi = [np.log(100.),.05], [np.log(1e11),5.]
    if model != 'm3':
        lo += [0.]; hi += [.99]
    if model in ('geometry_fixed','geometry_free'):
        lo += [0.]; hi += [10.]
    if model == 'geometry_free':
        lo += [.1]; hi += [30.]
    starts = []
    for nc in (1e6,1e7,1e8):
        for b in (.5,1.5):
            p = [np.log(nc),b]
            if model != 'm3':
                p += [.5]
            if model in ('geometry_fixed','geometry_free'):
                p += [.3]
            if model == 'geometry_free':
                p += [K_MODE]
            starts.append(p)
    trials = [least_squares(lambda p:(predict(model,n,d,p)-y)*np.sqrt(w), p,
                            bounds=(lo,hi), ftol=1e-12, xtol=1e-12, gtol=1e-12,
                            max_nfev=1500) for p in starts]
    good = [r for r in trials if r.success and np.isfinite(r.cost)]
    if not good:
        raise RuntimeError('No successful finite optimizer result')
    r = min(good,key=lambda r:r.cost)
    p = r.x
    s = np.linalg.svd(r.jac,compute_uv=False)
    res = predict(model,n,d,p)-y
    return dict(parameters=p.tolist(), N_c=float(np.exp(p[0])), B=float(p[1]),
                floor=float(p[2]) if len(p)>=3 else 0.,
                amplitude=float(p[3]) if len(p)>=4 else 0.,
                k=float(p[4]) if len(p)>=5 else (K_MODE if len(p)==4 else None),
                weighted_rmse=float(np.sqrt(np.sum(w*res**2)/w.sum())),
                errors=errors(y+res,y), starts_successful=len(good), starts=len(trials),
                at_parameter_bound=bool(np.any(r.active_mask) or
                    np.any(np.minimum(p-np.asarray(lo),np.asarray(hi)-p)<1e-6)),
                singular_values=s.tolist(), condition=float(s[0]/s[-1]) if s[-1]>0 else None)


def evaluate(a, fits, support):
    t,n,d,y,w = a.T
    pred = {m:predict(m,n,d,r['parameters']) for m,r in fits.items()}
    inside = ((n>=support['N'][0]) & (n<=support['N'][1]) &
              (d>=support['d_m'][0]) & (d<=support['d_m'][1]))
    masks = {'all':np.ones(len(a),dtype=bool), 'late':t>=25-1e-9,
             'late_inside_rectangle':(t>=25-1e-9)&inside,
             'late_outside_rectangle':(t>=25-1e-9)&~inside,
             'above_training_N':n>support['N'][1]}
    return dict(scores={k:{m:errors(v[mask],y[mask]) for m,v in pred.items()}
                        for k,mask in masks.items()},
                rows=[dict(t_ns=float(t[i]),N=float(n[i]),distance_m=float(d[i]),
                           F=float(y[i]),weight=float(w[i]),inside_rectangle=bool(inside[i]),
                           predictions={m:float(v[i]) for m,v in pred.items()})
                      for i in range(len(a))])


def analyze(paths, output):
    output = Path(output).resolve()
    if output.is_relative_to(ROOT.parent) or output.exists():
        raise ValueError('Require new external output')
    a = {k:trajectory(paths[k+'_growth'],paths[k+'_charge'],spec) for k,spec in RUNS.items()}
    f = checked(paths['frozen'],FROZEN_SHA)
    if f['schema_version']!=1 or f['data_kind']!='synthetic_test' or tuple(f['shifts_m'])!=SHIFTS:
        raise ValueError('Wrong frozen contract')
    coarse = frozen_rows(f,'coarse',a['coarse'])
    fine = frozen_rows(f,'fine',a['fine'])
    train = np.vstack((a['coarse'][a['coarse'][:,0]<25-1e-9],coarse))
    if len(train)!=114 or abs(train[:,4].sum()-66)>1e-12 or len(fine)!=64:
        raise ValueError('Unexpected training or holdout inventory')
    fits = {m:fit(m,train) for m in MODELS}
    support = {'N':[float(train[:,1].min()),float(train[:,1].max())],
               'd_m':[float(train[:,2].min()),float(train[:,2].max())]}
    sets = {'training':train,'coarse_actual':a['coarse'],'fine_actual':a['fine'],
            'fine_frozen':fine,'long_actual':a['long']}
    result = dict(schema_version=1,data_kind='synthetic_test',training_points=len(train),
                  training_weight=float(train[:,4].sum()),training_support=support,
                  radius_m=RADIUS,k_mode=K_MODE,
                  input_sha256={k:digest(v) for k,v in paths.items()},
                  source_sha256={k:digest(Path(__file__).with_name(k))
                    for k in (Path(__file__).name,'analyze_axisymmetric_reduced.py',
                              'run_axisymmetric_smoke.py')},
                  fits=fits, evaluations={k:evaluate(v,fits,support) for k,v in sets.items()},
                  caveat='Coefficient evaluation at observed N and centroid; rectangle is not joint support; no independent physical validation.')
    with output.open('x') as stream:
        stream.write(json.dumps(result,indent=2,allow_nan=False)+'\n')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for tag in RUNS:
        for kind in ('growth','charge'):
            parser.add_argument('--'+tag+'-'+kind,type=Path,required=True)
    parser.add_argument('--frozen',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args = vars(parser.parse_args())
    out = args.pop('output')
    analyze(args,out)


if __name__ == '__main__':
    main()
