"""Visualize persisted synthetic axisymmetric verification data only; never simulate."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator


def digest(path):
    with Path(path).open('rb') as f:
        h = hashlib.sha256()
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def load_case(root, manifest, case):
    path = (root / case['file']).resolve()
    if not path.is_relative_to(root) or digest(path) != case['sha256']:
        raise ValueError(f'Payload identity mismatch: {path}')
    if case['status'] != 'completed':
        raise ValueError('This preview requires a completed numerical control')
    with np.load(path, allow_pickle=False) as f:
        return {key: f[key] for key in f.files}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--charge', type=Path, required=True)
    p.add_argument('--transport', type=Path, required=True)
    p.add_argument('--trajectories', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    args = p.parse_args()
    charge, transport = args.charge.resolve(), args.transport.resolve()
    cm = json.loads((charge / 'manifest.json').read_text())
    tm = json.loads((transport / 'manifest.json').read_text())
    assert cm['data_kind'] == tm['data_kind'] == 'synthetic_test'
    cc = next(c for c in cm['cases'] if c['name'] == 'collection')
    d = load_case(charge, cm, cc)
    assert cc['nr'] == 24 and cc['nz'] == 125 and cc['Eapp_V_m'] == 600000.
    raw_t = d['times_s'] * 1e9
    r, z = d['r_m'] * 1e3, d['z_m'] * 1e3
    den = d['densities'][:, 0]
    with args.trajectories.open(newline='') as f:
        records = [row for row in csv.DictReader(f) if row['case'] == 'collection']
    a = {key: np.array([float(row[key]) for row in records]) for key in records[0] if key != 'case'}
    t = a['t_ns']
    np.testing.assert_allclose(t, raw_t, rtol=0, atol=1e-10)
    dr = d['r_m'][1]-d['r_m'][0]; dz = d['z_m'][1]-d['z_m'][0]
    weights = (2*np.pi*d['r_m']*dr*dz)[None,:,None]
    np.testing.assert_allclose((den*weights).sum(axis=(1,2)), a['N'], rtol=1e-12)
    np.testing.assert_allclose(d['electron_signal_e']*1.602176634e-19, a['Qe_C'], rtol=1e-12, atol=1e-30)
    plt.rcParams.update({'svg.fonttype':'none', 'svg.hashsalt':'axisym-progress-v1',
                         'font.size':10, 'axes.titlesize':11, 'axes.labelsize':10,
                         'legend.fontsize':9, 'figure.titlesize':15})
    out = args.output.resolve(); out.mkdir(parents=True, exist_ok=False)
    def save(fig, name):
        fig.savefig(out/name, format='svg', metadata={'Date':None, 'Creator':'plot_axisymmetric_progress.py'})
        fig.savefig(out/name.replace('.svg','.png'), dpi=150)
        plt.close(fig)
    # Mirror the axisymmetric cross-section for visualization; values not doubled.
    rm = np.r_[-r[::-1], r]
    fig, axs = plt.subplots(2, 2, figsize=(11, 5.8), layout='constrained', sharex=True, sharey=True)
    axs = axs.ravel()
    levels = np.linspace(9,14,16)
    for ax, target in zip(axs, (0.,25.,47.5,60.)):
        i = int(np.argmin(abs(t-target)))
        n = den[i]; nm = np.concatenate((n[::-1], n), axis=0)
        log = np.log10(np.maximum(nm, 1e9))
        c = ax.contourf(z, rm, log, levels=levels, extend='max')
        ax.set(xlim=(0,2.5), ylim=(-.40,.40), ylabel='Signed r (mm)',
               title=f'{t[i]:g} ns   |   N = {a["N"][i]:.3g}')
        ax.set_aspect('equal', adjustable='box')
        ax.axhline(0, linewidth=.5, linestyle=':', color='white')
        if ax in axs[:2]: ax.tick_params(labelbottom=False)
    for ax in axs[2:]: ax.set_xlabel('Axial coordinate z (mm)  |  cathode → anode')
    bar=fig.colorbar(c, ax=axs, pad=.025, ticks=[9,10,11,12,13,14], shrink=.92)
    bar.set_label(r'$\log_{10}(n_e\ [\mathrm{m}^{-3}])$; values below $10^9$ shown at floor')
    fig.suptitle('Evolution of the axisymmetric electron cloud\n6.0 kV/cm · synthetic gas · 24 × 125 cells · mirrored r-section')
    save(fig,'01_electron_cloud.svg')
    # Population, charge, geometry and collection tail at actual saved times.
    fig, axs=plt.subplots(2,3,figsize=(12,7.2),layout='constrained')
    ax=axs[0,0]; ax.plot(t,a['N'],label='In-gap electrons'); ax.plot(t,a['escaped_anode_e'],label='Collected anode electrons'); ax.set(ylabel='Electron count',title='Multiplication and collection'); ax.legend(loc='upper left')
    ax=axs[0,1]; peak=a['N'].max(); ax.semilogy(t,a['N']/peak); ax.axhline(1e-6,linestyle='--',label='Effective collection threshold'); ax.set(ylabel=r'$N/N_{\mathrm{peak}}$',title='Remaining electron population'); ax.legend(loc='lower left')
    good=a['N']/peak>=1e-6
    ax=axs[0,2]; ax.plot(t[good],a['z_centroid_m'][good]*1e3); ax.axhline(2.5,linestyle='--',label='Anode'); ax.set(ylabel='Centroid z (mm)',title='Axial motion',ylim=(0,2.65)); ax.legend()
    ax=axs[1,0]; ax.plot(t[good],a['R_rms_m'][good]*1e6); ax.set(ylabel='RMS radius (µm)',title='Radial evolution')
    ax=axs[1,1]; ax.plot(t,a['Qe_C']*1e15,label='Electronic'); ax.plot(t,a['Qtotal_eventual_C']*1e15,label='Eventual total (conditional)'); ax.set(ylabel='Charge (fC)',title='Ideal planar weighting'); ax.legend()
    ax=axs[1,2]; ax.plot(t,a['Qe_over_Qtotal']*100); ax.set(ylabel=r'$Q_e/Q_{\mathrm{tot}}$ (%)',title='Charge ratio')
    for ax in axs.flat:
        ax.set_xlabel('Time (ns)'); ax.set_xlim(0,85); ax.grid(alpha=.22); ax.xaxis.set_major_locator(MaxNLocator(5))
    fig.suptitle('Complete low-gain electron collection · synthetic numerical control\n6.0 kV/cm, g = 2.5 mm, MUSCL, CFL 0.4 · geometry moments masked below $10^{-6}$ of sampled peak')
    save(fig,'02_collection_history.svg')
    # Actual final line densities, not Gaussian fits, for the four mesh/scheme cases.
    fig,axs=plt.subplots(1,2,figsize=(10,4.3),layout='constrained')
    widths={}
    for case in tm['cases']:
        x=load_case(transport,tm,case)
        r=x['r_m']; zz=x['z_m']; dr=r[1]-r[0]
        density=x['densities'][-1,0]
        line=(density*(2*np.pi*r*dr)[:,None]).sum(axis=0)*1e-3
        grid=f"{case['nr']} × {case['nz']}"
        scheme=case['advection']; label=grid+' '+('MUSCL' if scheme=='muscl' else 'donor-cell')
        axs[0].plot(zz*1e3,line,label=label,linestyle='-' if scheme=='muscl' else '--')
        widths.setdefault(scheme,[]).append((float(case['sigma_z_m'])*1e6, float(zz[1]-zz[0])*1e6))
    axs[0].set(xlim=(.05,.55),xlabel='z (mm)',ylabel='Electron line density (mm⁻¹)',title='Saved electron profiles at 2 ns')
    axs[0].legend()
    for scheme, pairs in widths.items():
        pairs=sorted(pairs,key=lambda x:x[1]); axs[1].plot([x[1] for x in pairs],[x[0] for x in pairs],marker='o',label='MUSCL' if scheme=='muscl' else 'Donor-cell')
    axs[1].set(xlabel='Axial cell width (µm)',ylabel='Longitudinal RMS width (µm)',title='Mesh sensitivity of spreading'); axs[1].legend()
    for ax in axs: ax.grid(alpha=.22)
    fig.suptitle('Numerical diffusion comparison · 7.5 kV/cm · synthetic gas')
    save(fig,'03_transport_comparison.svg')
    provenance={'charge_manifest_sha256':digest(charge/'manifest.json'), 'transport_manifest_sha256':digest(transport/'manifest.json'), 'trajectory_csv_sha256':digest(args.trajectories), 'charge_payload_sha256':cc['sha256'], 'transport_payload_sha256':{c['file']:c['sha256'] for c in tm['cases']}, 'figure_sha256':{f.name:digest(f) for f in sorted(out.glob('*.svg'))}, 'plot_source_sha256':digest(__file__), 'matplotlib':matplotlib.__version__, 'numpy':np.__version__}
    (out/'figure_manifest.json').write_text(json.dumps(provenance,indent=2)+'\n')

if __name__=='__main__': main()
