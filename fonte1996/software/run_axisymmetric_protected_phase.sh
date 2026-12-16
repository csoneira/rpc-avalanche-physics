#!/usr/bin/env bash
# Run only INSIDE a new, independently capped systemd user scope.
# No shell command strings or eval: each scientific command is an argv array.
set -u
set -o pipefail

fail() { printf '%s\n' "$*" >&2; exit 20; }
[[ $# -ge 3 ]] || fail 'Need scope name, fresh log directory, phase'
scope=$1
logs=$2
phase=$3
shift 3
[[ "$logs" = /* && -d "$logs" ]] || fail 'Need absolute existing phase log directory'
for name in cgroup.txt cgroup-procs-before.txt cgroup-limits.txt memory-events-before.txt memory-events-after.txt memory-peak.txt gate-before.json gate-after.json time.txt command-exit.txt command.txt; do
    [[ ! -e "$logs/$name" ]] || fail "Existing phase evidence: $name"
done
case "$phase" in
    test) [[ $# -eq 0 ]] || fail 'Test takes no data arguments' ;;
    import|analyze) [[ $# -eq 4 ]] || fail 'Need historical, prefix, store, report' ;;
    advance)
        [[ $# -eq 4 || $# -eq 5 ]] || fail 'Need historical, prefix, store, report, optional segments'
        [[ "${5:-1}" =~ ^[1-5]$ ]] || fail 'Advance segments must be 1 through 5'
        ;;
    *) fail 'Invalid phase' ;;
esac
repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd -P) || fail 'Repository path unavailable'
cd -- "$repo" || fail 'Cannot enter repository'
cg=$(sed -n 's/^0:://p' /proc/self/cgroup) || fail 'Cannot read membership'
[[ "$cg" = /* && "$cg" != / && "$cg" != *..* && "${cg##*/}" = "$scope.scope" ]] || fail 'Wrong dedicated scope'
dir="/sys/fs/cgroup$cg"
[[ $(cat "$dir/memory.max") = 536870912 && $(cat "$dir/memory.swap.max") = 0 ]] || fail 'Wrong actual cgroup limits'
printf '%s\n' "$cg" > "$logs/cgroup.txt" || fail 'Cannot record scope'
cat "$dir/cgroup.procs" > "$logs/cgroup-procs-before.txt" || fail 'Cannot record membership'
cat "$dir/memory.max" "$dir/memory.swap.max" > "$logs/cgroup-limits.txt" || fail 'Cannot record limits'
cat "$dir/memory.events" > "$logs/memory-events-before.txt" || fail 'Cannot record events'
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
export PYTHONPATH="$repo/fonte1996/software"

gate() {
    python3 -B -c 'import json,sys
from axisymmetric_resource_guard import inspect_resources,reason_for_pause,thread_guard
try:
    r=inspect_resources(sys.argv[1])
    reason=thread_guard() or reason_for_pause(r)
    print(json.dumps(dict(resources=r,reason=reason),allow_nan=False),flush=True)
    sys.exit(0 if reason is None else 20)
except (OSError,ValueError,KeyError,OverflowError) as exc:
    print(json.dumps(dict(reason=str(exc))),flush=True)
    sys.exit(20)' "$logs"
}
rc=20
if gate > "$logs/gate-before.json"; then
    if [[ "$phase" = test ]]; then
        cmd=(python3 -B -m pytest -q -p no:cacheprovider fonte1996/tests/test_axisymmetric_resource_guard.py)
    else
        segments=0
        [[ "$phase" != advance ]] || segments="${5:-1}"
        cmd=(python3 -B fonte1996/software/run_axisymmetric_checkpoint_collection.py --phase "$phase" --historical "$1" --prefix "$2" --store "$3" --report "$4" --segments "$segments")
    fi
    printf '%q ' "${cmd[@]}" > "$logs/command.txt" || fail 'Cannot record command'
    printf '\n' >> "$logs/command.txt"
    /usr/bin/time -v -o "$logs/time.txt" timeout 60s "${cmd[@]}"
    rc=$?
fi
printf '%s\n' "$rc" > "$logs/command-exit.txt" || fail 'Cannot record exit'
post=0
gate > "$logs/gate-after.json" || post=20
cat "$dir/memory.events" > "$logs/memory-events-after.txt" || post=20
if [[ -r "$dir/memory.peak" ]]; then
    cat "$dir/memory.peak" > "$logs/memory-peak.txt" || post=20
fi
# No subsequent phase on increased high/max/oom counters, or missing evidence.
python3 -B -c 'import sys
from pathlib import Path
def events(p):
    rows=[line.split() for line in Path(p).read_text().splitlines()]
    result={k:int(v) for k,v in rows}
    if len(result)!=len(rows) or any(v<0 for v in result.values()):
        raise ValueError("Invalid memory.events")
    return result
a,b=map(events,sys.argv[1:])
required={"high","max","oom","oom_kill"}
if not required<=a.keys() or a.keys()!=b.keys() or any(b[k]<a[k] for k in a):
    sys.exit(20)
sys.exit(20 if any(b[k]>a[k] for k in a if k!="low") else 0)' "$logs/memory-events-before.txt" "$logs/memory-events-after.txt" || post=20
[[ "$rc" -eq 0 ]] || exit "$rc"
exit "$post"
