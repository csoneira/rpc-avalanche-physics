# Generalized Townsend-sensitivity scaling

Record created: 2026-12-11_10-51-23 (Europe/Bucharest, UTC+02:00). First research log entry under the user's new instruction to preserve one concise, timestamped summary per substantive prompt and answer.

## Objective
Test the previous field-sweep hypothesis that the reduced avalanche population is proportional to N times the derivative of log nominal Townsend coefficient with respect to applied field. Establish a chronological, persistent research record in the repository.

## Work and decisions
- Four controlled analytical multiplication laws, calibrated to the original 4 mm Ar+TEA model at 7.5 kV/cm, with three matched nominal gains (reference inverse-field law evaluated at 7.0, 7.75 and 8.5 kV/cm). Actual nominal fields vary by law; gas law and gain are the controlled axes. Geometry, initial distribution, drift model, photoionization and numerical settings fixed.
- 12 simulations at 1200 cells (70 ns requested), 10 completed and 2 stopped under numerical density/step-size rules. Nine recorded 2400-cell cases (8 completed, 1 numerically stopped); the external execution limit interrupted the remaining 3 exponential-law cases. The original interrupted manifest is retained alongside the explicitly incomplete manifest.
- Independent stored-result analysis: drift-path-weighted impact Townsend coefficient; positive driving field; after injection; boundary collection less than 1% of impact production; contiguous valid interval; centroid no greater than 2.8 mm. Fit on common log-population support, with leave-one-entire-law-out validation. No transport execution in analysis.
- New gas-law option leaves the default FFT transport law unchanged. Seven local regression tests passed; the opt-in original inverse-field law agrees with the original default to relative max-norm below 3.5e-15 in the 120-cell, 70 ns test.

## Conclusions
- The generalized variable X=(N/Ns_ref)*(S/S_ref), S=d log(alpha0)/dE, S_ref=4/(750000 V/m), is strongly supported in the weak-suppression region of these controlled laws. Joint M3 fit: Ns_ref=8.1552643e7, B=0.9954141, RMSE=2.105744e-5, held-out-law RMSE=2.134600e-5.
- Population-only RMSE=6.571188e-4; inverse-square-field RMSE=6.492418e-4. Approximately 31-fold reduction in in-sample error and 40-fold in held-out-law error. Common support N=97279–196079; max suppression only 0.3841%. Ns_ref remains extrapolated.
- On the nine-point matched refinement subset, 1200/2400 cells give respectively B=0.995313/0.995254, Ns_ref=8.160217e7/8.159495e7 and RMSE=2.095313e-5/2.129564e-5. This supports spatial stability of weak scaling, not late evolution or time-step convergence.
- At the high matched gain, the relative spread (max−min)/mean across the four laws of (1−F)/(N*S) is 0.167% at N=1e5, 1.66% at 1e6, 8.22% at 5e6, 16.18% at 1e7, and 80.08% at 5e7. This identifies failure of a constant geometry factor outside weak suppression. The exponential and high-power laws are deliberately synthetic; late recovery/runaway is not validated.
- First-order interpretation: for a weak perturbation E−E0 and normalized drift weights, 1−F ≈ S(E0)*(E0−mean_E). If the weighted field deficit is approximately kN, X≈kNS. Across all four laws at high matched gain and N=1e5, k inferred from the suppression is approximately 2.38e-3 V/m per electron. At larger N, geometry and nonlinear field averaging matter.

## Limitations and next question
Published RPC swarm data were identified: https://rodare.hzdr.de/record/1377 (R134a and eco-gas measurements, associated article DOI 10.1016/j.nima.2021.166124), and DOI 10.1016/j.nima.2024.169441 (trigger-RPC mixture, LXCat ETHZ). Numerical tables could not be retrieved from this environment; the four laws are synthetic controlled sensitivity tests, not real gas validation. A realistic electronegative mixture requires separate impact-ionization and attachment coefficients, negative-ion charge accounting, and measured or simulated drift data. For net multiplication use S=d log(alpha_ion−eta)/dE only where nominal net growth is positive, at fixed gas density/composition. Test real gas coefficients and geometry-dependent corrections, check time-step convergence and finish the incomplete refinement if required.

## Evidence
- Proposal definitions: `fonte1996/configs/proposals/gas_sensitivity_1200.json`, `gas_sensitivity_2400.json`.
- Simulation: `fonte1996/software/run_gas_sensitivity.py`; analysis: `fonte1996/software/analyze_gas_sensitivity.py`; controlled law: `fonte1996/software/gas_law.py`.
- Raw and derived records: `fonte1996/results/gas_sensitivity_1200/matched_gain/` and `fonte1996/results/gas_sensitivity_2400/matched_gain/`. Binary payloads are provided in the companion `fonte1996_gas_sensitivity.zip`; Git contains source and selected textual summary data.
- Numerical evidence: `analysis/scaling/collapse_fits.csv`, `experiment_summary.csv`, `diagnostics_1200.csv`, `diagnostics_2400.csv` and `gas_sensitivity_collapse.png` under the 1200-cell run.
