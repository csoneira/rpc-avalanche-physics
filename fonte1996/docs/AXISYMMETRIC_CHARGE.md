# Axisymmetric planar-weighting signal and collection controls

Independent extension motivated by Paulo Fonte's 1996 hydrodynamic model (DOI 10.1109/23.502307). See [initial backend](AXISYMMETRIC_INITIAL.md) and [limited transport](AXISYMMETRIC_TRANSPORT.md). Historical AXISYM-002 source and checksums are recoverable at `b183899f5811dc12aefdf3d5d0563b8d736fa2e4`; no changes to the earlier physical algorithms or results.

## Signal convention and discrete identities

For ideal parallel-plate weighting w=z/g, choose positive electronic signal for electron motion toward the anode. Let Γz denote the signed electron number flux (drift plus diffusion). Qe/e = integral(dt dV Γz/g). In the finite-volume discretization, the rate is the sum of Γz times axial face area times the change in w between adjacent cell centres; use half-cell distances at both electrode boundaries. Integrate this rate with the same accepted SSPRK2 stage weights as the electron losses. Track radial weighted electron escape W_r = integral(dt dA w Γr) at the outer radial wall; there is no direct radial gradient of ideal w. Rejected stages contribute nothing. `advance(..., track_charge=True)` returns two increments, `electron_signal_e` and `radial_weighted_loss_e`, in electron-charge units; sum across segments. Disabled by default; the original states, time steps and losses are preserved (tested exact equality).

Define S(t)=integral(w*(n_positive-n_negative-n_e)*dV), I0=integral(initial signed density in electron units), and Cc,Ca,Cr as cumulative electron escape counts at cathode, anode, outer radial wall. Independently of flux quadrature, the discrete continuity equations imply

    Qe/e = S(0)-S(t)+Ca+W_r.

Ionization and attachment cancel in signed density because positive and negative ions are stationary. This identity includes both axial and radial boundary escape and is exact up to floating-point roundoff for the discrete fluxes. Omitting W_r is wrong when there is radial escape. A non-neutral initial control retains S(0) and I0.

Conditional eventual-charge equivalent: assume all remaining electrons and negative ions reach the anode, all positive ions reach the cathode, with no additional reactions or side losses. Then

    Qtot_eventual/e = Qe/e + integral(w*n_positive+(1-w)*(n_e+n_negative))*dV
                    = S(0)+Npositive-I0-Cc-Cr+W_r.

For neutral initial seed and negligible side escape this reduces to Npositive-Cc. These formulas are not a computed ion waveform, a gas multiplication stopping rule, or actual signal for the dielectric RPC. The artificial radial wall terminates electron trajectories at their actual weighting coordinate. The real dielectric/finite-electrode weighting problem remains pending. Signed Qe is not clipped; ratio is undefined if projected total is nonpositive. Persist cumulative accepted-stage integrals and densities; independent analysis reads them and verifies payload SHA-256, planned cases, shape, coordinate and time consistency, and cumulative escape ordering. No fitting or plotting in the simulation. `analyze_axisymmetric_charge.py` never advances physics and refuses overwrite. A truncated case inventory or stopped case returns nonzero. An uninterrupted finite horizon is not automatically complete electron collection.

## Online checks (Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, single thread)

15 tests passed (5.29 s): nine retained transport tests; six additional cases counting the two analytic-growth schemes separately. Tests cover no-space-charge analytic temporal growth and attachment, flux-to-moment and count identities, complete collection of a finite neutral seed, exact enabled/disabled trajectory equality, cumulative segments and substantial radial escape, symmetric pure diffusion (zero net signal), persisted history and plan/hash/overwrite checks. The time-step pair tests only a weak synthetic case, not general temporal convergence.

Three coupled MUSCL synthetic cases, gap=2.5 mm, outer wall=1 mm, neutral100 seed at z=.2 mm, sigma_r=sigma_z=50 um, truncated at 3 sigma, isotropic D_T=D_L, same original archived synthetic table. Exact input/source/payload hashes, environments, final metrics and analysis identity in [online reference](../results/axisymmetric_charge/online_reference.json); chronological [summary trajectories](../results/axisymmetric_charge/online_trajectories.csv). Raw NPZ and full analysis JSON retained separately. The PCHIP tiny-rate warning is inherited; no extrapolation occurred. All three reached requested horizons. Driver wall 12.59 s. Integration times 2.053/3.658/4.276 s, steps 355/715/1377.

| E (kV/cm) | nr x nz | CFL | t (ns) | N | Qe (fC) | Qtot eventual (fC) | ratio (%) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 7.5 | 32 x 200 | .4 | 10 | 668.654878 | .009588861 | .129908938 | 7.381217 |
| 7.5 | 32 x 200 | .2 | 10 | 668.659551 | .009588889 | .129909873 | 7.381186 |
| 6.0 | 24 x 125 | .4 | 85 | 1.03756e-11 | .042531818 | .201961446 | 21.059375 |

Relative endpoint changes under CFL halving: N .000699%, R_rms .000161%, centroid .000429%, Qe .000296%, Qtot .000720%, ratio -.000424%. This compares the same coarse grid, and cannot establish spatial convergence. At 6 kV/cm sampled peak N=510.585508, first saved N/peak<=1e-6 and Ca>0 at 72.5 ns, final N/peak=2.03209e-14. Anode collection 629.601997 electrons, cathode 2.45157e-5, radial 6.49044e-16; residual negative-ion population 630.942203, positive-ion population 1260.544224. No ion motion was simulated. At all saved states across cases, maximum normalized signed-charge residual 7.22e-16, moment residual 2.26e-16, eventual-count residual 6.30e-16 (normalize by max(Npositive,1)). Values at negligible electron populations are not useful shape diagnostics. Coarse grid, synthetic rates, no spatial or radial-domain convergence claim. No physical charge-spectrum prediction or comparison to realistic RPC measurements.

## Reproduction

Use existing environment and one thread, from repository root:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
python -B -m pytest -q -p no:cacheprovider fonte1996/tests/test_axisymmetric.py fonte1996/tests/test_axisymmetric_charge.py
python -B fonte1996/software/run_axisymmetric_charge_check.py --output /absolute/new/external/path
python -B fonte1996/software/analyze_axisymmetric_charge.py --input /absolute/new/external/path --output /absolute/new/external/analysis.json
```

Next: independently reproduce the charge and temporal controls on manzanita. Then establish mesh and radial-domain sensitivity of complete collected trajectories before using this solver for higher gains or reduced Townsend closure fitting. Realistic anisotropic transport, dielectric/weighting physics, strongly saturated trajectories and comparison with the preserved 1.5D model remain outstanding.
