"""Checks for the optional controlled gas-law backend."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'software'))
import fonte_sim_fft as solver
import gas_law


def test_law_inverse_and_slope():
    for r,q in [(-1,4),(0,2),(0,6),(1,4)]:
        for E in [7e5,7.75e5,8.5e5]:
            y=gas_law.log_ratio(E,solver.E0,q,r)
            np.testing.assert_allclose(gas_law.field_for_log_ratio(y,solver.E0,q,r),E,rtol=1e-14)
            d=(gas_law.log_ratio(E+1.,solver.E0,q,r)-gas_law.log_ratio(E-1.,solver.E0,q,r))/2
            np.testing.assert_allclose(gas_law.slope(E,solver.E0,q,r),d,rtol=1e-8)


def test_original_reference_law():
    a=solver.simulate(n=120,duration=70)
    b=solver.simulate(n=120,duration=70,law={'q':4,'r':-1})
    assert a['status']==b['status']=='completed'
    for k in ('ne','ni','E','history'):
        assert np.max(abs(a[k]-b[k]))/max(1,np.max(abs(a[k])))<1e-12,k
