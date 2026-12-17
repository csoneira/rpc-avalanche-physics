"""Read-only, provenance-pinned AXISYM-016 restart anchor preparation.

No CLI, no solver invocation, no checkpoint write. Actual historical import
requires a separately authorized packet and host resource checks.
"""
import json
import platform
from pathlib import Path
import numpy as np
import scipy
from axisymmetric import Mesh, neutral_seed
from axisymmetric_legacy_stream import scan_legacy
from run_axisymmetric_smoke import ROOT, TABLE, digest

MANIFEST_SHA='91bda3672823ad70d673c6cab6073fc3d55dec2bd55be1cb1ba3f1d5c8bfe1ba'
PAYLOAD_SHA='69f48b8867ee1e9ed84f05ee813b34d753e7990562a114072319786d50af81b6'
HISTORICAL_COMMIT='bf579c4b21d00e61890c66620f04c355ec75df30'
SOURCES={
    'axisymmetric.py':'31eabe568856e7b6faf195ce4fced3d025804651068f14fbec281e3bc1966a83',
    'modern_transport.py':'6be36ab83f0ef1435d9c06b5f86cf92a6b1b193b4bc8f400b6085192c3d6ade2',
    'run_axisymmetric_smoke.py':'a99aa55357da0e2634d850db87e8eacb3b9583674b8a2f1911468c1a64be74b2',
}
HISTORICAL_SOURCES={**SOURCES,
    'run_axisymmetric_charge_check.py':'84b09c89707013b9dd264dea5d54812d10ebe4384e4069b957b2bf589a7613a4',
    'run_axisymmetric_gain_extension.py':'d5f91206aa82b0a9a52c60781563a87bb8177d627a09f3d53f69de6ab77a4a1e'}
TRANSPORT={
    'transport.csv':'2831167f3d125369629be32e916399b54d38e8cd81a97957fd8f6825c9ecba31',
    'transport.json':'5b666f8e026d221bf75bee21e0152489b590f4780bb8f4d7afc9a50e9a32e153'}
SPEC=dict(name='growth_9kvcm_extended',nr=48,nz=500,Eapp_V_m=900000.,
          cfl=.4,duration_ns=35.,save_ns=.5)
STEPS=4115
MAX_STEPS=20000


def load_reference_anchor(root):
    root=Path(root).resolve()
    mp=root/'manifest.json'
    if digest(mp)!=MANIFEST_SHA:
        raise ValueError('Historical manifest checksum mismatch')
    m=json.loads(mp.read_text())
    required=dict(schema_version=1,data_kind='synthetic_test',weighting='ideal planar z/g',
                  diffusion='isotropic D_T=D_L',advection='muscl',space=True,
                  gap_m=.0025,outer_radius_m=.001,seed_N=100.,seed_z_m=.0002,
                  seed_sigma_r_m=.00005,seed_sigma_z_m=.00005,max_steps=MAX_STEPS,
                  transport_sha256=TRANSPORT,source_sha256=HISTORICAL_SOURCES,
                  planned_cases=[SPEC])
    if any(m.get(k)!=v for k,v in required.items()) or len(m['cases'])!=1:
        raise ValueError('Historical manifest contract mismatch')
    c=m['cases'][0]
    if (any(c.get(k)!=v for k,v in SPEC.items()) or c['status']!='completed'
            or c['steps']!=STEPS or c['sha256']!=PAYLOAD_SHA
            or not np.isfinite(c['actual_s']) or abs(c['actual_s']-35e-9)>1e-18):
        raise ValueError('Historical endpoint contract mismatch')
    raw=(root/c['file']).resolve()
    if raw.parent!=root:
        raise ValueError('Historical payload path mismatch')
    for paths, directory in ((SOURCES,ROOT/'software'),(TRANSPORT,TABLE)):
        if any(digest(directory/k)!=v for k,v in paths.items()):
            raise ValueError('Current physics source/transport mismatch')
    environment=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__)
    if any(m.get(k)!=v for k,v in environment.items()):
        raise ValueError('Historical numerical environment mismatch')
    mesh=Mesh(48,500,.001,.0025)
    times=np.r_[0.,np.linspace(.5,35.,70)*1e-9]
    saved=scan_legacy(raw,PAYLOAD_SHA,mesh,times)
    initial=saved['initial']
    np.testing.assert_array_equal(initial,neutral_seed(mesh,100.,.0002,.00005,.00005))
    if saved['time_s']!=c['actual_s']:
        raise ValueError('Exact historical endpoint time mismatch')
    anchor={k:saved[k] for k in ('state','time_s','losses_e','electron_signal_e',
                                  'radial_weighted_loss_e')}
    anchor['steps']=STEPS
    # Match the original absolute target convention, not a relative-time
    # schedule starting at zero. Preserve the actual saved anchor time.
    targets=np.r_[saved['time_s'],np.linspace(.5,65.,130)[70:]*1e-9]
    identity=dict(historical_commit=HISTORICAL_COMMIT,manifest_sha256=MANIFEST_SHA,
                  payload_sha256=PAYLOAD_SHA,source_sha256=SOURCES,
                  transport_sha256=TRANSPORT,environment=environment,
                  historical_frames=saved['frames'],historical_steps=STEPS,
                  sampled_prefix_peak_N=saved['sampled_peak_N'],
                  prefix_max_relative_balance_residual=saved['max_relative_balance_residual'],
                  continuation_source_sha256={k:digest(ROOT/'software'/k) for k in
                      ('axisymmetric_checkpoint.py','axisymmetric_legacy_stream.py',
                       'axisymmetric_restart_anchor.py','axisymmetric_charge.py')},
                  field_V_m=900000.,cfl=.4,advection='muscl',space=True)
    return dict(initial=initial,anchor=anchor,targets=targets,identity=identity,
                max_steps=MAX_STEPS)
