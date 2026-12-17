"""Matched donor-cell/MUSCL synthetic coupled checks using the common driver."""
from pathlib import Path
from run_axisymmetric_smoke import main

CASES = tuple((nr, nz, scheme, 2e-9, 2e-9)
              for nr, nz in ((40, 250), (80, 500))
              for scheme in ('upwind', 'muscl'))

if __name__ == '__main__':
    raise SystemExit(main(CASES, Path(__file__).name))
