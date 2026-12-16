"""One fixed-spacing radial-domain control of the 9 kV/cm trajectory."""
from pathlib import Path
from run_axisymmetric_charge_check import main as run_charge

OUTER_RADIUS_M = .002
CASES = (
    dict(name='growth_9kvcm_domain2', nr=96, nz=500, Eapp_V_m=900000.,
         cfl=.4, duration_ns=25., save_ns=.5),
)


def main():
    return run_charge(cases=CASES, entrypoint=Path(__file__).name,
                      outer_radius_m=OUTER_RADIUS_M)


if __name__ == '__main__':
    raise SystemExit(main())
