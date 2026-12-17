# Proposal: generalized gas-sensitivity scaling

Controlled analytical laws, not measured RPC swarm data. All laws use the same coefficient a_ref=ln(4e6)/(4 mm) at Eref=750 kV/m. Define u=E/Eref and the positive local coefficient by log(alpha/a_ref)=q*(u^r−1)/r for r nonzero, or q*log(u) for r=0. Nominal slope S=q*u^(r−1)/Eref. The four settings are inverse-field (q=4,r=−1), power (q=2,r=0), power (q=6,r=0), and exponential in field (q=4,r=1). The latter three are synthetic tests of slope and curvature. The old inverse-field law remains the default when no optional law is supplied. The low-field floor and exponent clip are numerical safeguards; high-field extrapolation of synthetic laws is not physical validation.

Use the reference inverse law at 7, 7.75 and 8.5 kV/cm to define three nominal coefficients; invert each law to select the applied field giving the same nominal coefficient. This matches nominal gain within each group without recalibrating laws. Fixed cylinder radius, gap, seed distribution, drift, photoionization, CFL and requested duration; meshes 1200 and 2400. No attachment. Results and restrictions recorded in the timestamped research log.

## Execution

From `fonte1996/` with existing requirements installed:

```bash
export OPENBLAS_NUM_THREADS=1
python software/run_gas_sensitivity.py configs/proposals/gas_sensitivity_1200.json --run-id new_run --workers 2
python software/run_gas_sensitivity.py configs/proposals/gas_sensitivity_2400.json --run-id new_run --workers 2
python software/analyze_gas_sensitivity.py results/gas_sensitivity_1200/new_run --refined results/gas_sensitivity_2400/new_run --output results/gas_sensitivity_1200/new_run/analysis/scaling
```

The simulation CLI exits 2 for incomplete runs; analysis deliberately consumes only recorded raw datasets from the specified manifests, independently selecting valid snapshots and preserving statuses. The original study used `matched_gain` as run ID. The 2400-cell run was externally interrupted: do not confuse its nine recorded cases with the twelve planned. Reproducing the nine-point refinement comparison requires selecting those same cases or filtering the completed campaign. A plot or comparison is not evidence that late numerical evolution converged.

The generalized variable X=(N/Ns_ref)*(S/Sref) reduces the common weak-support normalized-coefficient RMSE by approximately 31× relative to N and N/E². The same relation does not capture strong suppression across all synthetic laws. For an electronegative real gas, the relevant net coefficient is alpha_ion−eta, and the model must preserve negative-ion charge produced by attachment; substituting the net coefficient as a pair-production rate is not justified.
