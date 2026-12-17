"""Self-consistent longer-gap control of the 9 kV/cm extension."""
from pathlib import Path
from run_axisymmetric_charge_check import main as run_charge

OUTER_RADIUS_M = .001
GAP_M = .0035
CASES = (
    dict(name='growth_9kvcm_gap35', nr=48, nz=700, Eapp_V_m=900000.,
         cfl=.4, duration_ns=35., save_ns=.5),
)


def main():
    return run_charge(cases=CASES, entrypoint=Path(__file__).name,
                      outer_radius_m=OUTER_RADIUS_M, gap_m=GAP_M)


if __name__ == '__main__':
    raise SystemExit(main())
