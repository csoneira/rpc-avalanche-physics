"""Fail-closed Linux resource gate; standard library only.

Requires an externally installed cgroup-v2 memory cap, not merely an
environment flag. This module does not create scopes or change the host.
"""
import os
from pathlib import Path
import shutil

MIB=1024**2
MIN_AVAILABLE=2048*MIB
MIN_SWAP_FREE=256*MIB
MAX_MEMORY=512*MIB
MIN_DISK=800*MIB


def inspect_resources(directory, *, proc=Path('/proc'), cgroup=Path('/sys/fs/cgroup')):
    """Return measured values; unsupported layouts fail closed."""
    mem={}
    for line in (proc/'meminfo').read_text().splitlines():
        key,_,value=line.partition(':')
        if key in ('MemAvailable','SwapTotal','SwapFree'):
            fields=value.split()
            if len(fields)!=2 or fields[1]!='kB':
                raise ValueError('Unexpected meminfo units')
            mem[key]=int(fields[0])*1024
    memberships=[s[3:] for s in (proc/'self/cgroup').read_text().splitlines()
                 if s.startswith('0::')]
    if len(memberships)!=1 or not memberships[0].startswith('/') or memberships[0]=='/':
        raise ValueError('Need a dedicated cgroup-v2 scope')
    root=cgroup.resolve()
    cg=(root/memberships[0].lstrip('/')).resolve()
    if not cg.is_relative_to(root) or cg==root:
        raise ValueError('Invalid cgroup path')
    def limit(name):
        s=(cg/name).read_text().strip()
        return None if s=='max' else int(s)
    return dict(available=mem['MemAvailable'],swap_total=mem['SwapTotal'],
                swap_free=mem['SwapFree'],memory_max=limit('memory.max'),
                memory_current=limit('memory.current'),swap_max=limit('memory.swap.max'),
                disk_free=shutil.disk_usage(directory).free,cgroup=str(cg))


def reason_for_pause(r):
    if (r['memory_max'] is None or not 0<r['memory_max']<=MAX_MEMORY
            or r['swap_max']!=0):
        return 'Dedicated finite memory cap and zero cgroup swap required'
    if r['available']<MIN_AVAILABLE:
        return 'Host available memory below 2 GiB'
    if r['swap_total']>0 and r['swap_free']<MIN_SWAP_FREE:
        return 'Host free swap below 256 MiB'
    if r['memory_current'] is None or not 0<=r['memory_current']<.75*r['memory_max']:
        return 'Cgroup memory usage at or above 75 percent of cap'
    if r['disk_free']<MIN_DISK:
        return 'Free disk below 800 MiB'
    return None


def resource_guard(directory):
    try:
        return reason_for_pause(inspect_resources(directory))
    except (OSError,ValueError,KeyError,OverflowError) as exc:
        return 'Resource inspection unavailable: '+str(exc)


def thread_guard():
    """Require single-thread numerical libraries before importing NumPy."""
    for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS',
                 'BLIS_NUM_THREADS','NUMEXPR_NUM_THREADS'):
        if os.environ.get(name)!='1':
            return 'Set '+name+'=1 before launching Python'
    return None
