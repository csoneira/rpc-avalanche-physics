# Physical model and evidence limits

## Reconstruction

Fonte's one-dimensional transport representation retains a three-dimensional radially uniform charge cylinder. Linear densities ne, ni (m^-1) give volumetric densities ne/(pi R^2), ni/(pi R^2). The SI driving field E is the negative of the physical axial field. Its nominal applied contribution is always included. Finite-radius Coulomb integration and nearest opposite-sign image charges account for conducting boundaries.

The electron continuity equation includes conservative advection and local impact ionization plus nonlocal photoionization. Ions are stationary. The original source paper does not tabulate gas-law coefficients A, B and k. The prototype anchors alpha(E_ref) to ln(G_ref)/d with E_ref=750 kV/m and G_ref=4e6, and approximates alpha(E)=alpha(E_ref) exp[C(1/E_ref-1/|E|)], C=3e6 V/m. This is a fixed-gas approximation, not measured transport data. Drift, cylinder radius, initial truncated Gaussian and photoionization are documented in [the original model notes](../legacy/README_original.md). They remain frozen in the preserved solver; do not claim they are configurable axes yet.

The printed signed solid-angle kernel is the default; the symmetric alternative is a sensitivity test. The fixed radius, stationary ions, absence of diffusion, attachment and recombination, approximate gas law and nearest-image truncation limit validity. In particular, the voltage defect is logged, not forcibly corrected. The numerical method is the independent MUSCL/SSP-RK2 reconstruction, not the author's characteristic integration.

## Raw result contract

NPZ arrays: x (m); t (ns); ne, ni (m^-1); E (V/m, electron driving field); history (total electrons, total ions, induced current in microampere, minimum/maximum field in kV/cm, voltage defect in V, signed cathode inflow and anode outflow in electrons, particle-balance residual); scalar solver metadata. M and gas-law parameters are in the manifest, not all in the old NPZ. Historical library versions are unknown.

## Effective multiplication

The primary diagnostic is the drift-path-weighted impact coefficient:
alpha_eff = integral(alpha(E)*|v|*ne dx)/integral(|v|*ne dx).
It is not the time derivative of electron number. Photoionization-inclusive pair production, net population growth with boundary fluxes, and centroid estimates are stored separately. Fit eligibility requires the injection interval to have ended, positive electron population and field, and instantaneous collection/inflow below 1% of total production. Stop the qualifying window at its first invalid sample. This is a declared diagnostic policy, not a universal definition of avalanche determinism.

M3 fits F=alpha_eff/alpha0=1/[1+(N/Ns)^B] in normalized coefficient space. Both parameters are free. The normalized RMSE is descriptive; time snapshots are correlated, and no statistical confidence intervals are implied. The fit reports whether F ever reaches 0.5, Nmax/Ns and parameter-bound flags. Changing the fitting window is a sensitivity study.

## Archived evidence

The 1200-cell reference re-analysis returns B=0.8550608277, Ns=1.402060316e8, RMSE=0.002233425609, 44 qualifying samples (36–79 ns), and min F=0.876165. Nmax/Ns=0.1122. Thus the characteristic half-gain population is extrapolated. The original fit through 65 ns gives B approximately 0.996; through 75 ns, 0.957. The fit-window dependence matters.

The early precursor current is approximately 69.9 microampere and is reasonably mesh-converged in the studied grids. Late streamer-like propagation is qualitative and mesh-sensitive; the extended runs stopped numerically near the cathode. A near-anode multiplication recovery is observed, but its cause is not isolated.

Three local regression tests passed (field-only plan, Townsend control, synthetic M3 fit). A two-ns smoke run and post-processing including GIF completed; re-analysis of the original 1200-cell raw array reproduced the historical fit. These are software checks, not experimental validation. No new full field sweep or quantitative streamer validation was completed during migration.

## Next validation gates

1. Recover or digitize the original Ar+TEA transport data and resolve the photoionization convention.
2. Check charge balance, voltage defect, spatial and temporal convergence across the relevant parameter range.
3. Extend the pre-collection population support without silently changing multiple variables.
4. Distinguish electrode, geometry and collection effects; compare to the original paper and subsequently RPC data.
