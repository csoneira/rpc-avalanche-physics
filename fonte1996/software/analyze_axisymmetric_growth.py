"""Reconstruct local-field growth diagnostics from saved charge trajectories.

No time integration or parameter fitting. Reaction coefficients are per
electron drift length, not SST coefficients or inferred from d(log N)/dz.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.constants import e
from axisymmetric import Mesh, Avalanche
from modern_transport import TransportTable
from run_axisymmetric_smoke import TABLE, ROOT, digest


def snapshot(sim, state):
    m = sim.mesh
    y = np.asarray(state, dtype=float)
    if (y.shape != (3, m.nr, m.nz) or not np.isfinite(y).all()
            or np.any(y < 0)):
        raise ValueError('Invalid saved densities')
    ne = y[0]
    if sim.space:
        u = sim.poisson.solve(e*(y[1]-y[2]-ne))
        er, ez = sim.poisson.field_faces(u, sim.Eapp)
        mag = np.hypot(.5*(er[:-1]+er[1:]), .5*(ez[:, :-1]+ez[:, 1:]))
    else:
        mag = np.full_like(ne, sim.Eapp)
    speed, _, ion, attach = sim.table.evaluate(mag)
    N = m.integral(ne)
    drift = m.integral(speed*ne)
    birth = m.integral(ion*ne)
    attachment = m.integral(attach*ne)
    net = birth-attachment
    # Evaluate the discrete RHS at this saved state, without advancing.
    rates, wall, _ = sim.rhs(y)
    loss = float(wall.sum())
    change = m.integral(rates[0])
    residual = abs(change-net+loss)/max(birth+attachment+abs(loss), 1.)
    v0, _, i0, a0 = sim.table.evaluate(sim.Eapp)
    nominal = float((i0-a0)/v0) if v0 > 0 else None
    alpha = net/drift if drift > 0 else None
    return dict(N=N, drift_path_rate_m_s=drift, ionization_rate_s_inv=birth,
                attachment_rate_s_inv=attachment, net_reaction_rate_s_inv=net,
                wall_loss_rates_s_inv=wall.tolist(), population_rate_s_inv=change,
                instantaneous_balance_residual=residual,
                alpha_nominal_m_inv=nominal, alpha_reaction_m_inv=alpha,
                alpha_population_m_inv=change/drift if drift > 0 else None,
                F_reaction=alpha/nominal if alpha is not None and nominal is not None
                and nominal > 0 else None,
                loss_over_net_reaction=loss/net if net > 0 else None,
                electron_weighted_field_V_m=m.integral(mag*ne)/N if N > 0 else None,
                min_field_V_m=float(mag.min()), max_field_V_m=float(mag.max()))


def analyze(root, output, transport_dir=TABLE):
    root, output, transport_dir = map(lambda p: Path(p).resolve(),
                                      (root, output, transport_dir))
    if output.is_relative_to(ROOT.parent):
        raise ValueError('Output must be outside repository')
    if output.exists():
        raise FileExistsError(output)
    mp = root/'manifest.json'
    manifest = json.loads(mp.read_text())
    if (manifest['schema_version'] != 1
            or manifest['weighting'] != 'ideal planar z/g'
            or manifest['diffusion'] != 'isotropic D_T=D_L'
            or manifest['space'] is not True):
        raise ValueError('Unsupported trajectory contract')
    cases, planned = manifest['cases'], manifest['planned_cases']
    if (len(cases) != 1 or len(planned) != 1 or cases[0]['status'] != 'completed'
            or any(cases[0].get(k) != v for k, v in planned[0].items())):
        raise ValueError('Need one complete case matching plan')
    c = cases[0]
    sources = {f: digest(Path(__file__).with_name(f))
               for f in ('axisymmetric.py', 'modern_transport.py')}
    if any(manifest['source_sha256'].get(k) != v for k, v in sources.items()):
        raise ValueError('Solver/transport source checksum mismatch')
    transport = {f: digest(transport_dir/f) for f in ('transport.csv', 'transport.json')}
    if manifest['transport_sha256'] != transport:
        raise ValueError('Transport checksum mismatch')
    table = TransportTable(np.loadtxt(transport_dir/'transport.csv', delimiter=',', skiprows=1),
                           json.loads((transport_dir/'transport.json').read_text()))
    if table.metadata['data_kind'] != manifest['data_kind']:
        raise ValueError('Transport provenance mismatch')
    m = Mesh(c['nr'], c['nz'], manifest['outer_radius_m'], manifest['gap_m'])
    sim = Avalanche(m, table, c['Eapp_V_m'], cfl=c['cfl'], advection=manifest['advection'])
    raw = (root/c['file']).resolve()
    if not raw.is_relative_to(root) or digest(raw) != c['sha256']:
        raise ValueError('Payload checksum/path mismatch')
    with np.load(raw, allow_pickle=False) as d:
        np.testing.assert_array_equal(d['r_m'], m.r)
        np.testing.assert_array_equal(d['z_m'], m.z)
        times, states, losses = d['times_s'], d['densities'], d['losses_e']
    expected = np.r_[0., np.linspace(c['save_ns'], c['duration_ns'],
                          round(c['duration_ns']/c['save_ns']))]*1e-9
    if (times.shape != expected.shape or not np.isfinite(times).all()
            or not np.allclose(times, expected, rtol=0., atol=1e-18)
            or np.any(np.diff(times) <= 0)
            or not np.isclose(c['actual_s'], expected[-1], rtol=1e-12, atol=0.)
            or states.shape != (len(times), 3, m.nr, m.nz)
            or losses.shape != (len(times), 3) or not np.isfinite(losses).all()
            or np.any(losses[0] != 0) or np.any(np.diff(losses, axis=0) < 0)):
        raise ValueError('Invalid saved trajectory or time grid')
    rows = []
    for t, y, escaped in zip(times, states, losses):
        row = snapshot(sim, y)
        row.update(t_ns=float(t*1e9), cumulative_escapes_e=escaped.tolist())
        rows.append(row)
    peak = max(row['N'] for row in rows)
    for row in rows:
        row['population_above_cutoff'] = bool(peak > 0 and row['N']/peak > 1e-6)
    result = dict(schema_version=1, data_kind=manifest['data_kind'],
                  case=c['name'], input_manifest_sha256=digest(mp),
                  payload_sha256=digest(raw), transport_sha256=transport,
                  source_sha256={**sources, Path(__file__).name: digest(__file__)},
                  sampled_peak_N=peak, history=rows)
    # Serialize before opening output, so nonfinite data cannot leave a
    # misleading partial JSON report.
    serialized = json.dumps(result, indent=2, allow_nan=False)+'\n'
    with output.open('x') as stream:
        stream.write(serialized)
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--transport-dir', type=Path, default=TABLE)
    a = p.parse_args()
    analyze(a.input, a.output, a.transport_dir)


if __name__ == '__main__':
    main()
