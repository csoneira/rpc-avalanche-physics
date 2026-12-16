"""Experimental append-only save-boundary checkpoint store.

No scientific CLI. Caller supplies a canonical, provenance-pinned identity,
solver, original state, and exact target times. One frame in RAM at a time.
Only a completed segment is restartable; a failed segment is terminal evidence.
Linux filesystem/locking semantics required. No dependency changes.
"""
from contextlib import contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import tempfile
import uuid
import numpy as np
from axisymmetric_charge import planar_charge
from run_axisymmetric_smoke import digest, ROOT


def sync_dir(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def atomic_new(path, writer):
    """Fsync content, publish without replacement, fsync directory."""
    path = Path(path)
    fd, tmp = tempfile.mkstemp(prefix='.pending-', dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as stream:
            writer(stream)
            stream.flush()
            os.fsync(stream.fileno())
        os.link(tmp, path)
        sync_dir(path.parent)
    finally:
        os.unlink(tmp)


def json_new(path, data):
    blob = (json.dumps(data, sort_keys=True, allow_nan=False, indent=2)+'\n').encode()
    atomic_new(path, lambda stream: stream.write(blob))


def load_json(path):
    return json.loads(path.read_text())


@contextmanager
def locked(root):
    root = Path(root).resolve()
    if root.is_relative_to(ROOT.parent):
        raise ValueError('Checkpoint store must be outside repository')
    root.mkdir(parents=True, exist_ok=True)
    with (root/'writer.lock').open('a+b') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield root


def validate_frame(mesh, initial, frame):
    y = frame['state']
    loss = frame['losses_e']
    q, side = frame['electron_signal_e'], frame['radial_weighted_loss_e']
    diag = planar_charge(mesh, initial, y, loss, q, side)
    scale = max(mesh.integral(y[1]), 1.)
    net0 = mesh.integral(initial[1]-initial[2]-initial[0])
    residual = mesh.integral(y[1]-y[2]-y[0])-net0-loss.sum()
    if max(abs(residual), abs(diag['moment_residual_e']),
           abs(diag['eventual_residual_e']))/scale >= 1e-10:
        raise ValueError('Checkpoint charge balance failed')


def publish_frame(root, index, frame):
    # Unique payload name avoids overwriting orphan evidence after interruption.
    raw = root / ('payload-'+uuid.uuid4().hex+'.npz')
    atomic_new(raw, lambda s: np.savez(s, state=frame['state'],
        losses_e=frame['losses_e'], electron_signal_e=frame['electron_signal_e'],
        radial_weighted_loss_e=frame['radial_weighted_loss_e']))
    record = dict(index=index, time_s=frame['time_s'], steps=frame['steps'],
                  payload=raw.name, sha256=digest(raw))
    json_new(root/f'frame-{index:06d}.json', record)


def read_frame(root, record):
    name = record['payload']
    if not isinstance(name,str) or not name.startswith('payload-') or Path(name).name!=name:
        raise ValueError('Invalid checkpoint payload name')
    raw=(root/name).resolve()
    if raw.parent!=root or digest(raw)!=record['sha256']:
        raise ValueError('Checkpoint payload checksum mismatch')
    with np.load(raw,allow_pickle=False) as d:
        if set(d.files)!={'state','losses_e','electron_signal_e','radial_weighted_loss_e'}:
            raise ValueError('Unexpected checkpoint arrays')
        out=dict(state=d['state'],losses_e=d['losses_e'],
                 electron_signal_e=float(d['electron_signal_e']),
                 radial_weighted_loss_e=float(d['radial_weighted_loss_e']))
    out.update(time_s=record['time_s'],steps=record['steps'])
    return out


def anchor_digest(initial, frame):
    """Fingerprint original seed, anchor arrays, absolute time and counters."""
    h=hashlib.sha256()
    for a in (initial,frame['state'],frame['losses_e']):
        a=np.ascontiguousarray(a,dtype='<f8')
        h.update(json.dumps(a.shape).encode()+b'\n')
        h.update(memoryview(a).cast('B'))
    h.update(json.dumps([frame[k] for k in
        ('time_s','steps','electron_signal_e','radial_weighted_loss_e')],
        allow_nan=False).encode())
    return h.hexdigest()


def run_segments(root, sim, initial, targets, identity, *, max_steps,
                 max_new_segments, guard, anchor=None):
    """Advance at most max_new_segments save intervals, checking guard first.

    Returns only latest frame metadata, never a dense history. No automatic
    retry after solver failure; caller must preserve terminal record.
    guard() returns None when safe or a nonempty pause reason.
    An optional verified anchor uses absolute targets starting at its saved
    time; initial remains the original seed. Frame zero is the imported
    endpoint, not a fabricated history. Cumulative step budget is retained.
    """
    targets = np.asarray(targets,dtype=float)
    m=sim.mesh
    y0=np.asarray(initial,dtype=float)
    if (targets.ndim!=1 or len(targets)<2 or targets[0]<0 or (anchor is None and targets[0]!=0)
            or not np.isfinite(targets).all() or np.any(np.diff(targets)<=0)
            or type(max_steps) is not int or max_steps<1
            or type(max_new_segments) is not int or max_new_segments<0
            or not isinstance(identity,dict) or not identity):
        raise ValueError('Invalid checkpoint plan')
    # JSON round trip canonicalizes tuples; no implicit floating point tolerance
    # for the plan, source identity or saved target schedule.
    config=json.loads(json.dumps(dict(schema_version=1,identity=identity,
        targets_s=targets.tolist(),max_steps=max_steps,
        mesh=[m.nr,m.nz,m.radius_m,m.gap_m]),allow_nan=False))
    seed=dict(state=y0,losses_e=np.zeros(3),electron_signal_e=0.,
              radial_weighted_loss_e=0.,time_s=0.,steps=0)
    if anchor is not None:
        if set(anchor)!=set(seed):
            raise ValueError('Unexpected anchor fields')
        seed=dict(state=np.asarray(anchor['state'],dtype=float),
                  losses_e=np.asarray(anchor['losses_e'],dtype=float),
                  electron_signal_e=float(anchor['electron_signal_e']),
                  radial_weighted_loss_e=float(anchor['radial_weighted_loss_e']),
                  time_s=float(anchor['time_s']),steps=anchor['steps'])
        if (not np.isfinite(seed['time_s']) or seed['time_s']<=0
                or abs(seed['time_s']-targets[0])>1e-18
                or type(seed['steps']) is not int or not 0<seed['steps']<=max_steps):
            raise ValueError('Invalid restart anchor')
        validate_frame(m,y0,seed)
        config['anchor_sha256']=anchor_digest(y0,seed)
    with locked(root) as root:
        cfg=root/'plan.json'
        records=sorted(root.glob('frame-*.json'))
        if (root/'terminal.json').exists():
            raise ValueError('Terminal failure record exists; no automatic retry')
        validate_frame(m,y0,seed)
        if cfg.exists():
            if load_json(cfg)!=config:
                raise ValueError('Checkpoint plan/provenance mismatch')
        else:
            if records:
                raise ValueError('Checkpoint records without plan')
            reason=guard()
            if reason:
                return dict(status='paused',reason=reason,index=None)
            json_new(cfg,config)
        if not records:
            reason=guard()
            if reason:
                return dict(status='paused',reason=reason,index=None)
            publish_frame(root,0,seed)
            records=[root/'frame-000000.json']
        previous=None
        for i,path in enumerate(records):
            if i>=len(targets) or path.name!=f'frame-{i:06d}.json':
                raise ValueError('Noncontiguous checkpoint sequence')
            record=load_json(path)
            if (record['index']!=i or not np.isfinite(record['time_s'])
                    or abs(record['time_s']-targets[i])>1e-18
                    or type(record['steps']) is not int or not 0<=record['steps']<=max_steps):
                raise ValueError('Invalid checkpoint time/step record')
            frame=read_frame(root,record)
            validate_frame(m,y0,frame)
            if i==0:
                np.testing.assert_array_equal(frame['state'],seed['state'])
                np.testing.assert_array_equal(frame['losses_e'],seed['losses_e'])
                if any(frame[k]!=seed[k] for k in
                       ('time_s','steps','electron_signal_e','radial_weighted_loss_e')):
                    raise ValueError('Invalid initial checkpoint')
            elif (frame['steps']<=previous['steps']
                    or np.any(frame['losses_e']<previous['losses_e'])
                    or frame['radial_weighted_loss_e']<previous['radial_weighted_loss_e']):
                raise ValueError('Invalid cumulative checkpoint history')
            previous=frame
        index=len(records)-1
        for _ in range(max_new_segments):
            if index==len(targets)-1:
                break
            reason=guard()
            if reason:
                return dict(status='paused',reason=reason,index=index)
            remaining=max_steps-frame['steps']
            if remaining<=0:
                json_new(root/'terminal.json',dict(index=index,status='step budget'))
                return dict(status='stopped',index=index,reason='step budget')
            result=sim.advance(frame['state'],float(targets[index+1]-frame['time_s']),
                               max_steps=remaining,track_charge=True)
            nxt=dict(state=result['state'],time_s=frame['time_s']+result['time_s'],
                     steps=frame['steps']+result['steps'],
                     losses_e=frame['losses_e']+result['losses_e'],
                     electron_signal_e=frame['electron_signal_e']+result['electron_signal_e'],
                     radial_weighted_loss_e=frame['radial_weighted_loss_e']+result['radial_weighted_loss_e'])
            if result['status']!='completed':
                # Preserve even incomplete valid segment separately, never
                # publish it as a save-boundary frame.
                raw=root/('failed-'+uuid.uuid4().hex+'.npz')
                atomic_new(raw,lambda s:np.savez(s,**nxt))
                json_new(root/'terminal.json',dict(index=index,status=result['status'],
                    payload=raw.name,sha256=digest(raw)))
                return dict(status='stopped',index=index,reason=result['status'])
            validate_frame(m,y0,nxt)
            if (abs(nxt['time_s']-targets[index+1])>1e-18
                    or not frame['steps']<nxt['steps']<=max_steps
                    or np.any(nxt['losses_e']<frame['losses_e'])
                    or nxt['radial_weighted_loss_e']<frame['radial_weighted_loss_e']):
                raise ValueError('Invalid completed segment')
            publish_frame(root,index+1,nxt)
            index+=1
            frame=nxt
        return dict(status='completed' if index==len(targets)-1 else 'paused',
                    index=index,steps=frame['steps'])
