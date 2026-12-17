"""Frozen-density anode boundary diagnostic; no transport time integration.

Independent extension of Fonte (1996). Moving the perturbation Dirichlet
face at fixed applied field is a counterfactual Poisson solve, not a new
physical trajectory. Keep the original cells and all charges fixed.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.constants import e, epsilon_0
from axisymmetric import Mesh, Poisson
from modern_transport import TransportTable
from run_axisymmetric_smoke import ROOT, TABLE, digest

# tag: (case, nz, manifest hash, NPZ hash, growth JSON hash)
INPUTS = {
    'coarse': ('growth_9kvcm_extended', 500,
               '91bda3672823ad70d673c6cab6073fc3d55dec2bd55be1cb1ba3f1d5c8bfe1ba',
               '69f48b8867ee1e9ed84f05ee813b34d753e7990562a114072319786d50af81b6',
               'cb2f5832722734a82d2bb09f50df14a5a6fead29fe23184a002c588dfbe9bf58'),
    'fine': ('growth_9kvcm_extended_axial2', 1000,
             '8335927949758900984f9f304b6fbebcb0b45baa50d3e3f5aa99fb4685b9c8ec',
             '1574bd4466235319bdab6f3acc630abdba950df5bff8053615c9cad6b41c02d9',
             '1acf4435c25927cd74def91c288147314362aa7f4adfb536cd09934637adb25d'),
}
SHIFTS_M = (0., .0005, .001, .002)
TIMES_NS = (0., *np.arange(25., 33., .5).tolist())
EAPP = 900000.


def padded_mesh(mesh, shift):
    """Retain old cells at their coordinates, append whole empty z cells."""
    add = round(shift/mesh.dz)
    if shift < 0 or not np.isclose(add*mesh.dz, shift, rtol=0., atol=1e-15):
        raise ValueError('Shift must be a nonnegative integer cell count')
    m = Mesh(mesh.nr, mesh.nz+add, mesh.radius_m, mesh.gap_m+add*mesh.dz)
    np.testing.assert_allclose(m.z[:mesh.nz], mesh.z, rtol=1e-14, atol=0.)
    np.testing.assert_array_equal(m.r, mesh.r)
    return m


def reaction(mesh, ne, field, table, Eapp):
    """Integrate temporal rates over original density only."""
    N = mesh.integral(ne)
    v, _, ion, attach = table.evaluate(field)
    v0, _, i0, a0 = table.evaluate(Eapp)
    nominal = float((i0-a0)/v0)
    P = mesh.integral(v*ne)
    I = mesh.integral(ion*ne)
    A = mesh.integral(attach*ne)
    if min(N, P, nominal) <= 0:
        raise ValueError('Undefined normalized reaction coefficient')
    mean = mesh.integral(field*ne)/N
    # Mean-field comparator uses electron weighting, not drift weighting.
    vm, _, im, am = table.evaluate(mean)
    mean_F = float((im-am)/vm/nominal) if vm > 0 else None
    return dict(N=N, P_e_m_s=P, I_e_s=I, A_e_s=A,
                alpha_nominal_m_inv=nominal, F=(I-A)/P/nominal,
                electron_weighted_field_V_m=mean,
                electron_weighted_field_std_V_m=float(np.sqrt(
                    mesh.integral(ne*(field-mean)**2)/N)),
                electron_fraction_above_Eapp=mesh.integral(ne*(field>Eapp))/N,
                ionization_fraction_above_Eapp=mesh.integral(ion*ne*(field>Eapp))/I if I>0 else None,
                F_at_electron_mean_field=mean_F,
                min_field_V_m=float(field.min()), max_field_V_m=float(field.max()))


def frozen(mesh, state, solver, table, Eapp=EAPP):
    """Same original density, different outer axial boundary; no evolution."""
    y = np.asarray(state, dtype=float)
    if y.shape != (3, mesh.nr, mesh.nz) or not np.isfinite(y).all() or np.any(y < 0):
        raise ValueError('Invalid frozen density')
    m = solver.mesh
    if m.nr != mesh.nr or m.nz < mesh.nz or m.radius_m != mesh.radius_m:
        raise ValueError('Incompatible frozen-state mesh')
    np.testing.assert_allclose(m.z[:mesh.nz], mesh.z, rtol=1e-14, atol=0.)
    rho = np.zeros((m.nr, m.nz))
    rho[:, :mesh.nz] = e*(y[1]-y[2]-y[0])
    er, ez = solver.field_faces(solver.solve(rho), Eapp)
    residual = float(np.max(np.abs(m.divergence(er, ez)-rho/epsilon_0)) /
                     max(np.max(np.abs(rho/epsilon_0)), abs(Eapp)/m.dz, 1.))
    if not np.isfinite(residual) or residual >= 1e-10:
        raise ValueError('Discrete Gauss-law failure')
    # Evaluate the identical face-centred reconstruction on the overlap,
    # including the old anode-adjacent cells. No artificial absorbing flux.
    field = np.hypot(.5*(er[:-1, :mesh.nz]+er[1:, :mesh.nz]),
                     .5*(ez[:, :mesh.nz]+ez[:, 1:mesh.nz+1]))
    out = reaction(mesh, y[0], field, table, Eapp)
    z = mesh.integral(y[0]*mesh.z[None,:])/out['N']
    out.update(gauss_residual=residual, z_centroid_m=z,
               distance_to_anode_m=m.gap_m-z,
               original_gap_m=mesh.gap_m, counterfactual_gap_m=m.gap_m)
    return out


def checked_json(path, expected):
    if digest(path) != expected:
        raise ValueError('Input checksum mismatch: '+str(path))
    return json.loads(Path(path).read_text())


def series(root, growth_path, spec):
    case, nz, mh, ph, gh = spec
    root = Path(root).resolve()
    mp = root/'manifest.json'
    manifest = checked_json(mp, mh)
    growth = checked_json(growth_path, gh)
    if (manifest['schema_version'] != 1 or manifest['data_kind'] != 'synthetic_test'
            or manifest['space'] is not True or growth['case'] != case
            or growth['data_kind'] != 'synthetic_test'
            or growth['input_manifest_sha256'] != mh or growth['payload_sha256'] != ph
            or len(manifest['cases']) != 1 or len(manifest['planned_cases']) != 1):
        raise ValueError('Unexpected trajectory contract')
    c = manifest['cases'][0]
    if (c['name'] != case or c['status'] != 'completed'
            or any(c.get(k) != v for k,v in manifest['planned_cases'][0].items())
            or (c['nr'], c['nz'], c['Eapp_V_m'], c['duration_ns'], c['save_ns'])
            != (48, nz, EAPP, 35., .5)
            or (manifest['outer_radius_m'], manifest['gap_m']) != (.001, .0025)):
        raise ValueError('Unexpected case')
    sources = {k:digest(Path(__file__).with_name(k))
               for k in ('axisymmetric.py','modern_transport.py')}
    transport = {k:digest(TABLE/k) for k in ('transport.csv','transport.json')}
    if (any(manifest['source_sha256'].get(k) != v for k,v in sources.items())
            or manifest['transport_sha256'] != transport
            or growth['transport_sha256'] != transport
            or any(growth['source_sha256'].get(k) != v for k,v in sources.items())
            or growth['source_sha256'].get('analyze_axisymmetric_growth.py')
               != digest(Path(__file__).with_name('analyze_axisymmetric_growth.py'))):
        raise ValueError('Source or transport checksum mismatch')
    raw = (root/c['file']).resolve()
    if not raw.is_relative_to(root) or c['sha256'] != ph or digest(raw) != ph:
        raise ValueError('Payload checksum/path mismatch')
    table = TransportTable(np.loadtxt(TABLE/'transport.csv',delimiter=',',skiprows=1),
                           json.loads((TABLE/'transport.json').read_text()))
    m = Mesh(48,nz,.001,.0025)
    solvers = {s:Poisson(padded_mesh(m,s)) for s in SHIFTS_M}
    rows = []
    with np.load(raw,allow_pickle=False) as data:
        np.testing.assert_array_equal(data['r_m'],m.r)
        np.testing.assert_array_equal(data['z_m'],m.z)
        ts, states = data['times_s']*1e9, data['densities']
        if states.shape != (71,3,m.nr,m.nz):
            raise ValueError('Wrong state shape')
        np.testing.assert_allclose(ts,np.arange(71)*.5,rtol=0.,atol=1e-9)
        history = growth['history']
        np.testing.assert_allclose([r['t_ns'] for r in history],ts,rtol=0.,atol=1e-9)
        for t in TIMES_NS:
            i = round(t/.5)
            r = history[i]
            if (r['F_reaction'] is None or r['loss_over_net_reaction'] is None
                    or not 0 <= r['loss_over_net_reaction'] < .01
                    or r['net_reaction_rate_s_inv'] <= 0
                    or not r['population_above_cutoff']):
                raise ValueError('Unexpected nonqualifying state')
            d = {str(s):frozen(m,states[i],p,table) for s,p in solvers.items()}
            for a,b in [('N','N'),('F','F_reaction'),('P_e_m_s','drift_path_rate_m_s'),
                        ('I_e_s','ionization_rate_s_inv'),('A_e_s','attachment_rate_s_inv')]:
                np.testing.assert_allclose(d['0.0'][a],r[b],rtol=1e-12,atol=0.)
            rows.append(dict(t_ns=float(ts[i]),loss_over_net_reaction=r['loss_over_net_reaction'],
                             conditions=d))
    return dict(input_sha256=dict(manifest=mh,payload=ph,growth=gh),
                mesh=[m.nr,m.nz],rows=rows)


def analyze(coarse, coarse_growth, fine, fine_growth, output):
    output = Path(output).resolve()
    if output.is_relative_to(ROOT.parent):
        raise ValueError('Output must be outside repository')
    if output.exists():
        raise FileExistsError(output)
    result = dict(schema_version=1,data_kind='synthetic_test',
                  diagnostic='frozen density, fixed applied field, shifted anode',
                  shifts_m=SHIFTS_M, source_sha256={k:digest(Path(__file__).with_name(k))
                  for k in (Path(__file__).name,'axisymmetric.py','modern_transport.py',
                            'analyze_axisymmetric_growth.py')},
                  transport_sha256={k:digest(TABLE/k) for k in ('transport.csv','transport.json')},
                  series={'coarse':series(coarse,coarse_growth,INPUTS['coarse']),
                          'fine':series(fine,fine_growth,INPUTS['fine'])})
    serialized = json.dumps(result,indent=2,allow_nan=False)+'\n'
    with output.open('x') as stream:
        stream.write(serialized)
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for k in ('coarse','coarse-growth','fine','fine-growth','output'):
        p.add_argument('--'+k,type=Path,required=True)
    analyze(**vars(p.parse_args()))


if __name__ == '__main__':
    main()
