"""Dense/FFT agreement for identical transport equations."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'software'))
import fonte_sim as dense
import fonte_sim_fft as fft
from scipy.linalg import toeplitz

def test_toeplitz_operator():
    rng=np.random.default_rng(42)
    for n in (4,17,60):
        c=rng.normal(size=n);r=rng.normal(size=n);r[0]=c[0]
        a=toeplitz(c,r);x=rng.normal(size=n)
        np.testing.assert_allclose(fft.toeplitz_operator(a)(x),a@x,rtol=1e-12,atol=1e-12)

def test_transport_equivalence():
    for photo in ('signed','symmetric'):
        a=dense.simulate(n=120,duration=70,photo=photo);b=fft.simulate(n=120,duration=70,photo=photo)
        assert a['status']==b['status']=='completed';assert a['steps']==b['steps']
        for k in ('ne','ni','E','history'):
            err=np.max(abs(a[k]-b[k]))/max(1,np.max(abs(a[k])))
            assert err<1e-10,(k,err)
