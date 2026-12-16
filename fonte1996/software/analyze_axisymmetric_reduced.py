"""Fit descriptive reduced laws to immutable saved growth diagnostics.

No transport integration, no fit to population loss, no experimental claims.
All five input identities are fixed to the reviewed synthetic campaign.
"""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from scipy.special import expit

# tag: (case, growth-analysis SHA-256)
INPUTS = {
    'reference': ('growth_9kvcm', '14d5a5c326263f5f848c29f6579fb8fd936d02be3ebe311946ba357b2b0e3cbf'),
    'radial': ('growth_9kvcm_radial2', '1e76ffe20dd8df1a1b3799290f82d243025a35142c1c6faba2fcd369e6710771'),
    'axial': ('growth_9kvcm_axial2', '0c4e9ed29d261a3c8d71c1f35f749ebcf74dd75b0271d2f26e6581b1fdac67d6'),
    'temporal': ('growth_9kvcm_cfl02', 'f188b6adb0fd860800a4316420f1098b6badfdb17c301ed1afd47ae805f67325'),
    'domain': ('growth_9kvcm_domain2', '599c01f161a4eff153ab50d710266b729dba3f2b3c48b08927a17ac12619621f'),
}
MODELS = ('null', 'm3_b1', 'm3', 'exponential')
WINDOWS = (20., 22.5, 25.)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def branch(rows):
    """Initial contiguous reaction-dominated increasing-population branch."""
    peak = max(float(r['N']) for r in rows)
    keep = []
    for r in rows:
        n, t = float(r['N']), float(r['t_ns'])
        F, loss = r['F_reaction'], r['loss_over_net_reaction']
        if not (n > 0 and n/peak > 1e-6 and F is not None
                and loss is not None and r['net_reaction_rate_s_inv'] > 0
                and 0 <= loss < .01 and np.isfinite([n, t, F, loss]).all()
                and (not keep or (n > keep[-1][1] and t > keep[-1][0]))):
            break
        keep.append((t, n, float(F)))
    return np.asarray(keep, dtype=float).reshape(-1, 3)


def load(path, case, expected_sha):
    raw = Path(path).read_bytes()
    if digest(raw) != expected_sha:
        raise ValueError('Growth analysis checksum mismatch')
    d = json.loads(raw)
    if d['schema_version'] != 1 or d['data_kind'] != 'synthetic_test' or d['case'] != case:
        raise ValueError('Wrong growth-analysis contract')
    rows = d['history']
    ts = np.array([r['t_ns'] for r in rows])
    if len(ts) != 51 or not np.allclose(ts, np.arange(51)*.5, rtol=0, atol=1e-9):
        raise ValueError('Wrong saved time grid')
    vals = np.array([[r[k] for k in ('N', 'F_reaction', 'alpha_nominal_m_inv',
                                      'instantaneous_balance_residual')] for r in rows], dtype=float)
    if (not np.isfinite(vals).all() or np.any(vals[:, 0] <= 0)
            or not np.allclose(vals[:, 2], 8302.722482048692, rtol=1e-10, atol=0)
            or np.any(vals[:, 3] < 0) or np.any(vals[:, 3] >= 1e-10)
            or abs(vals[0, 0]-100.) > 1e-10 or abs(vals[0, 1]-1.) > 1e-12
            or not np.isclose(d['sampled_peak_N'], vals[:, 0].max(), rtol=1e-12, atol=0)):
        raise ValueError('Invalid diagnostic values')
    q = branch(rows)
    if len(q) != 51:
        raise ValueError('Reviewed full qualifying branch not reproduced')
    return q


def predict(model, n, p):
    n = np.asarray(n, dtype=float)
    if model == 'null':
        return np.ones_like(n)
    x = np.log(n)-p[0]
    if model == 'm3':
        return expit(-p[1]*x)
    if model == 'm3_b1':
        return expit(-x)
    if model == 'exponential':
        return np.exp(-np.log(2.)*np.exp(x))
    raise ValueError('Unknown reduced model')


def errors(pred, observed):
    r = np.asarray(pred)-np.asarray(observed)
    if not len(r):
        return None
    return dict(points=len(r), rmse=float(np.sqrt(np.mean(r*r))),
                max_abs=float(np.max(np.abs(r))), bias=float(np.mean(r)))


def fit(model, n, y):
    n, y = np.asarray(n, dtype=float), np.asarray(y, dtype=float)
    if (n.ndim != 1 or y.shape != n.shape or len(n) < 5
            or not np.isfinite(n).all() or not np.isfinite(y).all()
            or np.any(n <= 0) or np.any(np.diff(n) <= 0)):
        raise ValueError('Invalid fitting support')
    if model == 'null':
        p, bound, singular, success, evaluations = [], False, [], True, 0
    else:
        lo, hi = ([0., .01], [40., 10.]) if model == 'm3' else ([0.], [40.])
        # Multistart in the same log-Ns/B bounds as the historical M3 fit.
        starts = [[float(np.clip(np.log(n[-1])+offset, 1e-6, 40-1e-6))]
                  for offset in (-1., 1., 4.)]
        if model == 'm3':
            starts = [s+[b] for s in starts for b in (.5, 1., 2.)]
        trials = [least_squares(lambda p: predict(model, n, p)-y, s,
                                bounds=(lo, hi), ftol=1e-13, xtol=1e-13,
                                gtol=1e-13, max_nfev=1000) for s in starts]
        good = [r for r in trials if r.success and np.isfinite(r.cost)]
        if not good:
            raise RuntimeError('No successful finite optimizer result')
        r = min(good, key=lambda a: a.cost)
        p, success = r.x.tolist(), bool(r.success)
        bound = bool(np.any(r.active_mask) or
                     np.any(np.minimum(r.x-np.asarray(lo), np.asarray(hi)-r.x) < 1e-6))
        singular = np.linalg.svd(r.jac, compute_uv=False).tolist()
        evaluations = sum(int(a.nfev) for a in trials)
    half = float(np.exp(p[0])) if p else None
    return dict(model=model, parameters=p, N_half=half,
                B=p[1] if model == 'm3' else (1. if model == 'm3_b1' else None),
                success=success, at_parameter_bound=bound, jacobian_singular_values=singular,
                jacobian_condition=singular[0]/singular[-1] if singular and singular[-1]>0 else None,
                evaluations=evaluations, min_F=float(y.min()),
                N_min=float(n[0]), N_max=float(n[-1]),
                N_max_over_N_half=float(n[-1]/half) if half else None,
                half_suppression_observed=bool(y.min() <= .5),
                half_population_outside_support=bool(half is not None and not n[0]<=half<=n[-1]),
                training=errors(predict(model, n, p), y))


def compare(q):
    t, n, y = q.T
    result = {}
    for end in WINDOWS:
        train = t <= end+1e-9
        fit_set = {}
        for model in MODELS:
            r = fit(model, n[train], y[train])
            r['holdout'] = errors(predict(model, n[~train], r['parameters']), y[~train])
            fit_set[model] = r
        result[str(end)] = fit_set
    return result


def analyze(paths, output):
    output = Path(output).resolve()
    if output.is_relative_to(Path(__file__).resolve().parents[2]):
        raise ValueError('Output must be outside repository')
    if output.exists():
        raise FileExistsError(output)
    if set(paths) != set(INPUTS):
        raise ValueError('Require exactly five reviewed input analyses')
    branches = {k: load(paths[k], *INPUTS[k]) for k in INPUTS}
    fits = {k: compare(q) for k, q in branches.items()}
    # A common log-N grid separates support/weighting changes from the
    # individual equal-time fit sensitivity. Never extrapolate data.
    lo = max(q[0, 1] for q in branches.values())
    hi = min(q[-1, 1] for q in branches.values())
    grid = np.geomspace(lo, hi, 51)
    common = {}
    ref = None
    for k, q in branches.items():
        yy = np.interp(np.log(grid), np.log(q[:, 1]), q[:, 2])
        common[k] = dict(fits={m: fit(m, grid, yy) for m in MODELS})
        if k == 'reference':
            ref = common[k]['fits']
        common[k]['reference_fit_errors'] = {
            m: errors(predict(m, grid, ref[m]['parameters']), yy) for m in MODELS}
    q = branches['reference']
    curves = [dict(t_ns=float(t), N=float(n), F=float(y),
                   full={m: float(predict(m, n, fits['reference']['25.0'][m]['parameters']))
                         for m in MODELS},
                   trained_through_20_ns={m: float(predict(m, n, fits['reference']['20.0'][m]['parameters']))
                                          for m in MODELS}) for t,n,y in q]
    result = dict(schema_version=1, data_kind='synthetic_test',
                  input_sha256={k: v[1] for k,v in INPUTS.items()},
                  source_sha256=digest(Path(__file__).read_bytes()),
                  equal_time_fits=fits, common_log_N_support=[float(lo), float(hi)],
                  common_log_N_points=len(grid), common_log_N_fits=common,
                  reference_curves=curves,
                  caveat='Descriptive correlated snapshots; no statistical confidence intervals or independent physical validation.')
    serialized = json.dumps(result, indent=2, allow_nan=False)+'\n'
    with output.open('x') as stream:
        stream.write(serialized)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in INPUTS:
        parser.add_argument('--'+key, type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = vars(parser.parse_args())
    out = args.pop('output')
    analyze(args, out)


if __name__ == '__main__':
    main()
