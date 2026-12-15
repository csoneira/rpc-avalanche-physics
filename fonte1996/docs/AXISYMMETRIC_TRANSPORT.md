# Axisymmetric transport refinement: donor-cell versus limited MUSCL

Independent axisymmetric extension of Paulo Fonte's hydrodynamic model (1996), DOI 10.1109/23.502307. See [initial backend](AXISYMMETRIC_INITIAL.md) for electrostatics, physical conventions, initial verification and limitations. The earlier baseline is preserved at commit `505e9a18f2fd0ab282ec80b57abb0e2b1e5cbb64`; its manifest describes that exact historical source, not the current changed source.

## Method

Use `Avalanche(..., advection="muscl")` for dimension-by-dimension minmod linear reconstruction of the advective donor density at interior radial and axial faces. The default `upwind` is retained as a control. Diffusive flux continues to use the centred two-point gradient. Each shared face has one signed flux, with the original cylindrical face areas and cell volumes. End-cell slopes are zero, axis flux remains zero, and absorbing boundary conditions are unchanged. Reconstructed donor density is nonnegative and at most 1.5 times its cell density, so the outgoing coefficient bound multiplies the advective contribution by 1.5 only; diffusion and attachment contributions are unaltered. SSPRK2, stage rejection and boundary-loss integration remain conservative. This is limited reconstruction, not a proof of globally second-order accuracy near extrema, boundaries or the axis. The annular geometry and first-order boundary closure still need convergence studies.

A separate defect was exposed by the exact-duration advection test: floating-point accumulation sometimes left a final remainder of order 1e-23 s, below the ordinary 1e-18 s retry floor. The old code returned a spurious stability-stop status. Permit the exact final remainder if representable and accepted by the same stage checks; retain the floor for stability retries. This is not permission to clip density, ignore rejected stages or claim unadvanced physical time.

## Independent controls

Nine tests pass under Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, single thread (final 2.96 s). Three new tests cover Gaussian axial translation, manufactured radial expansion and coupled collection with MUSCL. The previous six remain. For axial translation, use exact Gaussian cell averages, 80 um width, uniform drift 50 km/s, 8 ns, zero physical diffusion/reactions/space charge, boundaries far from the packet. Error is volume-integrated absolute density difference divided by initial population. Effective artificial spreading is (variance_final - variance_initial)/(2t); it is a case-specific diagnostic, not a transport coefficient for the nonlinear limiter.

| dz (um) | upwind L1/N | MUSCL L1/N | upwind D_eff (m2/s) | MUSCL D_eff (m2/s) |
| ---: | ---: | ---: | ---: | ---: |
| 20 | 0.387064 | 0.0971565 | 0.500000 | 0.0817506 |
| 10 | 0.233838 | 0.0326757 | 0.250000 | 0.0198303 |
| 5 | 0.131390 | 0.0108631 | 0.125000 | 0.00462117 |

MUSCL L1 ratios 2.97 and 3.01 under refinement; no claim of formal second-order global convergence from this limited test. Effective spreading reductions 83.65%, 92.07%, 96.30%. Upwind effective diffusion agrees with semi-discrete v*dz/2 in this control. Initial testing exposed false endpoint stops (fixed), and an overstrong centroid-exactness assertion for MUSCL: its conservative flux does not enforce exact first moment for an asymmetric reconstructed profile. Final tests require centroid error <=1% of axial cell width for MUSCL; observed signed errors -0.1213, +0.00594, +0.000903 um at the three meshes. Upwind retains 1e-10 m centroid criterion. Both require exact requested time, nonnegative state, mass and signed-charge balance. The radial expansion test uses analytic annular averages for v_r=a*r and Gaussian width sigma*exp(a*t); axis flux vanishes, and mass and shape are checked. Coupled collection verifies escaped charge and positivity.

## Four paired coupled cases

Identical 7.5 kV/cm, 2.5 mm gap, 1 mm outer radius, neutral 100 electrons, Gaussian sigma_r=sigma_z=50 um, centre z=0.2 mm, 3-sigma truncation, synthetic isotropic D_T=D_L, CFL .4, 2 ns. Refine both coordinates by two. Exact input hashes are in the [online manifest](../results/axisymmetric_muscl/online_manifest.json). All four complete; final repeat reproduced all four NPZ byte hashes. Original 50x375 upwind smoke case repeated with the same NPZ SHA-256 `1fd78def95bae16d1a70b8ed041188a7b4bbdf38d019f4aa7993dee217ce4f33` as the original online baseline.

| nr x nz | scheme | steps | runtime (s), final repeat | N | RMS radius (um) | sigma_z (um) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
|40 x 250|upwind|67|0.490|146.232999|71.46229|60.27572|
|40 x 250|muscl|92|0.818|146.233005|71.46228|52.47228|
|80 x 500|upwind|170|4.281|146.233192|71.67645|55.97698|
|80 x 500|muscl|220|6.352|146.233132|71.67643|51.59831|

Absolute normalized charge residuals below 2e-16. Longitudinal width refinement change relative to coarse is 7.13% upwind and 1.67% MUSCL. This is a weak-charge short-time check, not full trajectory or strong-charge convergence. Runtime cost increases because reconstruction adds work and tighter step bound. Existing PCHIP tiny-rate warning persists without extrapolation. Use the same common simulation driver for both smoke and transport-check entry points; do not duplicate integration/persistence logic. Raw NPZ evidence remains outside Git.

## Reproduction

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
python -B -m pytest -q -p no:cacheprovider fonte1996/tests/test_axisymmetric.py
python -B fonte1996/software/run_axisymmetric_transport_check.py --output /absolute/new/external/path
```

Simulation only; the manifest records scheme, sigma_z, source/input hashes, case status and payload identity, with no fitting/plotting. Historical results are immutable. Next: independent local verification; then controlled longer trajectories with time/domain/grid sensitivity, signal weighting/charge accounting, realistic anisotropic transport and eventually synchronized confined/free predictions. Do not equate synthetic isotropic diffusion with a measured RPC gas law. The older Python 3.10 legacy workflow test and missing historical ZIPs remain separate unresolved prerequisites for broader historical reproduction.
