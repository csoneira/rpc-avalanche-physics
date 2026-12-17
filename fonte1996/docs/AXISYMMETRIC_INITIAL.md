# Initial axisymmetric avalanche backend

Independent extension motivated by Paulo Fonte's 1996 hydrodynamic model (DOI 10.1109/23.502307) and his suggestion of a rotationally symmetric 2D model. This is not his original software, a FEM implementation, or a validated real-gas RPC solver. Preserve the existing 1.5D reconstruction and all historical evidence.

## Equations and design

Use cell-centred uniform r,z finite volumes, annular volume V=pi*(r_outer^2-r_inner^2)*dz. The physical applied field is -Eapp along z; electrons drift opposite E. Charge density is e*(n_positive-n_negative-n_e). Solve -laplacian(u)=rho/epsilon_0 in a uniform gas, with u=0 at z=0,g and at outer radial wall, symmetry at r=0. Total potential is Eapp*z+u. The finite radial wall is an artificial perturbation Dirichlet condition: domain convergence is required, not assumed. Axial DST-II diagonalizes the cell-centred homogeneous Dirichlet operator; its eigenvalues are 4*sin^2(pi*k/(2*nz))/dz^2, k=1..nz. Each mode uses a prefactored cylindrical radial tridiagonal, including the half-cell outer Dirichlet face. Face fields satisfy the discrete Gauss law. There is no mesh assembly per solve.

Electron flux uses donor-cell advection, centred two-point scalar diffusion and local flux speed directed opposite physical E. In this initial synthetic control, D_T is explicitly set equal to the existing tabulated D_L. Temporal ionization and attachment are evaluated at |E| with no table extrapolation. Positive/negative ions are stationary; reaction sources exactly cancel in signed charge. Axis flux is zero; cathode, anode and outer radial electron boundaries are absorbing with zero exterior concentration. Boundary electron losses are integrated using the same SSPRK2 stage weights. The charge residual is integral(n_positive-n_negative-n_e) minus initial net population charge minus cumulative electron escape. All units SI. CFL based on outgoing donor-cell/diffusion/attachment coefficients, with a separate ionization bound; reject invalid stages, halve dt, no clipping. Accepted states outside table support stop at the next evaluation (including final check), not silently extrapolated. Step-budget stops are explicit.

This simple structured method deliberately precedes FEM/dielectric extension: no separate numerical framework/dependency required. The initial first-order donor-cell scheme can introduce substantial numerical diffusion and must not be used for quantitative strong-space-charge conclusions without higher-order and convergence work. No anisotropic diffusion tensor, realistic gas coefficients, dielectric layers, ion transport, photoionization, microscopic fluctuations, signal weighting or Qe/Qtot implementation yet. No physical streamer/breakdown claim. Radius is now measured as sqrt(integral(r^2*n_e*dV)/N), not imposed. Seed transverse sigma is an initial Gaussian width, not the former fixed-cylinder radius.

## Verified first milestone

Online Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, single-thread environment. Six tests in test_axisymmetric.py passed (0.56 s on final source). Manufactured solution J0(j01*r/R)*sin(pi*z/g) has weighted relative L2 potential errors 0.0012608850, 0.0003153586, 0.0000788483 for nr=16,32,64 with nz=2*nr. Independent continuum convergence and discrete Gauss-law assertions, exact neutral field, radial diffusion moment growth 4Dt, temporal multiplication/attachment, coupled collection/charge, positivity, invalid seed and step budget checks. No full regression-suite claim for the new commit before CI.

Three 2 ns synthetic coupled benchmarks, Eapp=750 kV/m, gap=2.5 mm, outer radius=1 mm, neutral 100-electron seed centred at z=0.2 mm, sigma_r=sigma_z=50 um, truncated at 3 sigma. Exact original paired-electrode transport CSV/JSON reused from the committed historical archive. See [manifest](../results/axisymmetric_initial/online_smoke_manifest.json) for exact source/input/payload hashes and numerical results. At 50x375, 100x375, 200x750: 112,124,345 steps; 0.969,2.033,23.972 s integration, 8.65,16.39,69.49 ms/step. N=146.23317,146.23318,146.23320; final RMS radii 72.2393,71.7011,71.7337 um; normalized signed-charge residuals below 2e-16. These are short weak-charge performance checks, not demonstrated strong-space-charge convergence. Three cases repeated with identical NPZ payload hashes. An earlier four-case launcher was interrupted during a 40 ns case by the online execution limit; no completed fourth case was recorded. Retain its manifest and original driver outside Git, do not claim long-trajectory completion. A SciPy PCHIP warning at tiny rates is inherited from the synthetic transport table; no extrapolation occurred in completed cases.

## Reproduce

From repository root, use supported environment, external fresh result directory, and one thread:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
python -m pytest -q -p no:cacheprovider fonte1996/tests/test_axisymmetric.py
python -B fonte1996/software/run_axisymmetric_smoke.py --output /absolute/new/external/path
```

Simulation only; manifest and compressed NPZ store initial/final densities, coordinates, times and escaped populations. Output never overwrites existing data. The manifest is updated after each completed/explicitly stopped case; a process interruption may leave an incomplete case list, which must be reported. Preserve originals outside Git. Separate later analysis reads these saved arrays rather than advancing physics.

Next: validate exact-source runtime on manzanita; then establish higher-order positive conservative transport, complete axial/radial/time/domain convergence, traceable D_T and anisotropic diffusion, charge-signal diagnostics with correct weighting, and independent strong-space-charge trajectories. Compare controlled fixed-radius vs evolving-radius and synchronized confined/free avalanches only after numerical verification. No wholesale sweep or real-gas claim in this milestone.
