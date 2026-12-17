"""Two bounded synthetic collection mesh controls; no new solver physics."""
from pathlib import Path
from run_axisymmetric_charge_check import main as run_charge

# Same physical setup and horizon as the accepted 24 x 125 reference.
# First halve dz, then halve dr at that axial resolution.
CASES = (
    dict(name='collection_axial2', nr=24, nz=250, Eapp_V_m=600000.,
         cfl=.4, duration_ns=85., save_ns=2.5),
    dict(name='collection_both2', nr=48, nz=250, Eapp_V_m=600000.,
         cfl=.4, duration_ns=85., save_ns=2.5),
)


def main():
    return run_charge(cases=CASES, entrypoint=Path(__file__).name)


if __name__ == '__main__':
    raise SystemExit(main())
