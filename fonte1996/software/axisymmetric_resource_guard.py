"""Fail-closed Linux resource gate; standard library only.

Requires an externally installed cgroup-v2 memory cap, not merely an
environment flag. This module does not create scopes or change the host.
"""
import math
import os
from pathlib import Path
import shutil

MIB=1024**2
MIN_AVAILABLE=1536*MIB
# PSI avg10 is expressed in percentage points, not a fraction.
MAX_PSI_SOME=1.0
MAX_PSI_FULL=0.1
MAX_MEMORY=512*MIB
MIN_DISK=800*MIB


def read_memory_pressure(path):
    """Read system memory PSI; missing, malformed or nonfinite data block."""
    result={}
    for line in Path(path).read_text().splitlines():
        fields=line.split()
        if not fields or fields[0] not in ('some','full'):
            raise ValueError('Unexpected memory PSI row')
        kind=fields[0]
        if kind in result:
            raise ValueError('Duplicate memory PSI row')
        matches=[f.split('=',1)[1] for f in fields[1:] if f.startswith('avg10=')]
        if len(matches)!=1:
            raise ValueError('Missing or duplicate memory PSI avg10')
        value=float(matches[0])
        if not math.isfinite(value) or not 0<=value<=100:
            raise ValueError('Invalid memory PSI avg10')
        result[kind]=value
    if set(result)!={'some','full'} or result['full']>result['some']:
        raise ValueError('Incomplete or inconsistent memory PSI')
    return result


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
    pressure=read_memory_pressure(proc/'pressure/memory')
    return dict(psi_some=pressure['some'],psi_full=pressure['full'],
                available=mem['MemAvailable'],swap_total=mem['SwapTotal'],
                swap_free=mem['SwapFree'],memory_max=limit('memory.max'),
                memory_current=limit('memory.current'),swap_max=limit('memory.swap.max'),
                disk_free=shutil.disk_usage(directory).free,cgroup=str(cg))


def reason_for_pause(r):
    if (r['memory_max'] is None or not 0<r['memory_max']<=MAX_MEMORY
            or r['swap_max']!=0):
        return 'Dedicated finite memory cap and zero cgroup swap required'
    if r['available']<MIN_AVAILABLE:
        return 'Host available memory below 1.5 GiB'
    # Swap occupancy is recorded but not used as a hard host gate.
    # Zero swap for this job and the hard cgroup cap remain mandatory.
    if not 0<=r['swap_free']<=r['swap_total']:
        return 'Invalid host swap observations'
    some,full=r.get('psi_some'),r.get('psi_full')
    if (not isinstance(some,(int,float)) or not isinstance(full,(int,float))
            or not math.isfinite(some) or not math.isfinite(full)
            or not 0<=full<=some<=100):
        return 'Invalid or missing memory PSI'
    if some>=MAX_PSI_SOME or full>=MAX_PSI_FULL:
        return 'Host memory pressure above permitted PSI threshold'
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
