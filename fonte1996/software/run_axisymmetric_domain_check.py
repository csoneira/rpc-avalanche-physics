"""One fixed-spacing radial-domain control; no new solver physics."""
from pathlib import Path
from run_axisymmetric_charge_check import main as run_charge

OUTER_RADIUS_M = .002
CASES = (
    dict(name='collection_domain2', nr=96, nz=250, Eapp_V_m=600000.,
         cfl=.4, duration_ns=85., save_ns=2.5),
)


def main():
    return run_charge(cases=CASES, entrypoint=Path(__file__).name,
                      outer_radius_m=OUTER_RADIUS_M)


if __name__ == '__main__':
    raise SystemExit(main())
