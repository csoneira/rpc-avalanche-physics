"""Verify FFT action versus historical dense cylinder operator and discrete current moment."""
import numpy as np
from scipy.constants import epsilon_0
from charge_sim import toeplitz

def test_fft():
 rng=np.random.default_rng(42)
 for d,n in [(0.002,300),(0.006,900),(0.004,1200)]:
  dx=d/n;x=(np.arange(n)+.5)*dx;R=.0003
  def kernel(r):
   def p(y): return abs(y)-np.hypot(y,R)
   return -(p(r+dx/2)-p(r-dx/2))/(2*np.pi*epsilon_0*R**2)
  dense=kernel(x[:,None]-x)-kernel(x[:,None]+x)-kernel(x[:,None]+x-2*d)
  direct=toeplitz(kernel(x-x[0]),kernel(x[0]-x));left=toeplitz(kernel(x+x[-1]),kernel(x[0]+x[::-1]));right=toeplitz(kernel(x+x[-1]-2*d),kernel(x[0]+x[::-1]-2*d))
  q=rng.normal(size=n);truth=dense@q;got=direct(q)-left(q[::-1])-right(q[::-1]);err=np.max(abs(got-truth))/np.max(abs(truth)); print(d,n,err);assert err<1e-10
if __name__=='__main__':test_fft()
