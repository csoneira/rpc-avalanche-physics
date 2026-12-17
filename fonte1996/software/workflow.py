"""Resolve proposals into fixed experiments; persist immutable execution inputs."""
import hashlib
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def sha256(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

def read_json(path):
    return json.loads(Path(path).read_text())

def write_json(path, data):
    path = Path(path)
    temp = path.with_suffix(path.suffix + '.tmp')
    temp.write_text(json.dumps(data, indent=2, allow_nan=False) + '\n')
    temp.replace(path)

def plan(path):
    path = Path(path).resolve()
    proposal = read_json(path)
    points = []
    for name, experiment in proposal['abstract_experiments'].items():
        physical = read_json(path.parent / experiment['physical_setup'])
        computational = read_json(path.parent / experiment['computational_setup'])
        if physical.keys() & computational.keys():
            raise ValueError('Setup keys must be distinct')
        fixed, axes = experiment.get('fixed', {}), experiment.get('axes', {})
        if fixed.keys() & axes.keys() or not (fixed.keys() | axes.keys()) <= (physical.keys() | computational.keys()):
            raise ValueError('Unknown or multiply specified variable')
        if any(not isinstance(v, list) or not v for v in axes.values()):
            raise ValueError('Sweep axes require nonempty lists')
        for index, values in enumerate(itertools.product(*axes.values())):
            changes = fixed | dict(zip(axes, values))
            p = physical | {k: v for k, v in changes.items() if k in physical}
            c = computational | {k: v for k, v in changes.items() if k in computational}
            points.append({'point_id': f'{name}-{index:03d}', 'physical': p, 'computational': c})
    return {'schema_version': 1, 'proposal_id': proposal['proposal_id'], 'points': points}
