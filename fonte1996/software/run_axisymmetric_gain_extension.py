"""Extend the original 9 kV/cm trajectory to 35 ns, with no physics change."""
from pathlib import Path
from run_axisymmetric_charge_check import main as run_charge

OUTER_RADIUS_M = .001
CASES = (
    dict(name='growth_9kvcm_extended', nr=48, nz=500, Eapp_V_m=900000.,
         cfl=.4, duration_ns=35., save_ns=.5),
)


def main():
    return run_charge(cases=CASES, entrypoint=Path(__file__).name,
                      outer_radius_m=OUTER_RADIUS_M)


if __name__ == '__main__':
    raise SystemExit(main())
