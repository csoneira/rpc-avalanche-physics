"""Execute a resolved modern experiment. No analysis or plotting."""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import shutil
import numpy as np
import scipy
from modern_transport import COLUMNS, TransportTable
from modern_sim import simulate


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('experiment',type=Path); p.add_argument('--output',type=Path,required=True)
    p.add_argument('--allow-synthetic',action='store_true'); a=p.parse_args()
    spec=json.loads(a.experiment.read_text()); base=a.experiment.parent
    csv=base/spec['transport_csv']; meta=base/spec['transport_metadata']
    with csv.open() as f:
        if tuple(f.readline().strip().split(','))!=COLUMNS: raise ValueError('Incorrect SI column header')
    table=TransportTable(np.loadtxt(csv,delimiter=',',skiprows=1),json.loads(meta.read_text()))
    if table.metadata['data_kind']=='synthetic_test' and not a.allow_synthetic:
        p.error('Synthetic input requires explicit --allow-synthetic')
    a.output.mkdir(parents=True,exist_ok=False)
    shutil.copyfile(csv,a.output/'transport.csv'); shutil.copyfile(meta,a.output/'transport.json')
    shutil.copyfile(a.experiment,a.output/'experiment.json')
    manifest=dict(schema_version=1,state='running',input_sha256={k:digest(a.output/k) for k in ('transport.csv','transport.json','experiment.json')},
                  python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
                  source_sha256={k:digest(Path(__file__).with_name(k)) for k in ('run_modern.py','modern_sim.py','modern_transport.py')})
    def save_manifest():
        tmp=a.output/'manifest.tmp'; tmp.write_text(json.dumps(manifest,indent=2)+'\n'); tmp.replace(a.output/'run_manifest.json')
    save_manifest()
    try:
        r=simulate(table,**spec['simulation']); np.savez_compressed(a.output/'result.npz',**r)
        manifest.update(state='completed' if r['status']=='completed' else 'incomplete',status=r['status'],last_ns=float(r['t_ns'][-1]),result_sha256=digest(a.output/'result.npz'))
    except Exception as exc:
        manifest.update(state='failed',error=repr(exc)); save_manifest(); raise
    save_manifest()
    if manifest['state']!='completed': raise SystemExit(2)


if __name__=='__main__': main()
