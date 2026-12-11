# Continuation: cylindrical avalanche research

The active working module is fonte1996/. Preserve archived raw arrays and their checksums. Do not edit the legacy outputs to make them match a later implementation.

Next bounded experiment: import the binary archive, verify SHA256SUMS, run the field_dependence plan and execute its five points, record actual completion and eligibility, then fit independent M3 parameters and the reduced-variable candidate. Compare p=0 and free p on common support. Repeat representative points at refined n and CFL if needed. No claim of universal scaling until convergence, gas-law limitations and identifiability are assessed.

Keep scientific proposals separate from software regression tests. Simulation must not invoke fitting or plotting. Analysis must not start a transport solve. Do not silently modify the reference solver: any physics or numerical change needs a separate diff, documented rationale and validation.

## Field-dependence sweep completed (2026-12-11)

See [FIELD_SWEEP_RESULTS.md](FIELD_SWEEP_RESULTS.md). The weak-space-charge scaling is consistent with p≈-2 and B≈1; stronger suppression, spatial heterogeneity and recovery remain under investigation. Seven fields have been run at two resolutions. Import the original numerical arrays and dedicated comparison scripts from the checksum-verified field-sweep ZIP; do not silently regenerate or overwrite them. Next: isolate electrode response versus charge-shape evolution and nonlinear field averaging, perform time-step convergence and investigate gas-law-independent scaling. The original solver is preserved; FFT is a separate numerical backend, not a change to the transport model.

## Generalized gas-law sensitivity test (2026-12-11)

See [GAS_SENSITIVITY.md](GAS_SENSITIVITY.md) and the [timestamped research record](../../docs/research_log/2026-12-11_10-51-23_generalized_gas_sensitivity.md). The controlled 4-law, 3-matched-gain campaign confirms the first-order variable N*dln(alpha0)/dE, but not a universal strong-suppression law. Nine of twelve refinement cases were recorded; three exponential-law cases are absent after an external timeout. Binary results and detailed diagnostics are in the checksum-verified companion ZIP. The source and execution manifests are committed. The optional gas-law parameter in the FFT solver preserves its default branch; the original dense solver remains unchanged.

Next: obtain tabulated RPC swarm data (see log), add a charge-conservative attachment and negative-ion transport model before using net multiplication as a source, and test the generalized variable with realistic gas transport and convergence. For every substantive research interaction, preserve a timestamped conclusion note according to the root AGENTS.md and docs/research_log/README.md. Do not silently overwrite prior notes or raw results.

## Transport modernization (2026-12-11)

See [MODERN_TRANSPORT.md](MODERN_TRANSPORT.md). A separate SI flux/temporal drift–diffusion–reaction backend implements attachment, stationary negative ions, conservative transport and finite neutral seeds. Six synthetic regressions and an independent persisted-result smoke analysis passed. Real RPC tables, Magboltz exporter, full proposal integration, time-step and geometry/field validation remain outstanding. Historical solvers and results are unchanged. Next acquire a versioned complete table with separate ionization/attachment temporal rates, flux speed and physical longitudinal diffusivity; validate against independent PT/SST measurements with proper definitions before repeating the scaling study.

## Modernized synthetic HV sweep (2026-12-11)

See [MODERN_HV_RESULTS.md](MODERN_HV_RESULTS.md) and [timestamped record](../../docs/research_log/2026-12-11_11-36-37_modern_hv_scaling.md). All 14 experiments completed. Synthetic rather than real gas data. Gas sensitivity alone does not collapse the curves when electrostatic geometry changes; directly evaluated k_field*S*N verifies the weak-field expansion at matched N. Fitted empirical p≈−1.45 is not universal; fixed −2 predicts held-out fields better on common weak support. Exact new scripts, run manifests and complete raw/derived results are in the checksum-verified companion archive; import them before reproducing. Next obtain complete actual swarm data and isolate changes in attachment, diffusion, seed and boundaries independently. Preserve original solver and attribution.

## Growth and charge closure validation (2026-12-11)

See [GROWTH_CHARGE_RESULTS.md](GROWTH_CHARGE_RESULTS.md) and [timestamped record](../../docs/research_log/2026-12-11_11-57-49_growth_closure_and_charge.md). The target is now the simple population-growth Townsend closure, with independent prediction of Qe, Qtot and ratio. Twenty-eight synthetic runs compare free propagation with actual finite-gap collection; ten completed coarse collecting cases scored. Weak-growth M3 and shared B=1 perform well; microscopic coefficient and full-growth fit not automatically better for observable prediction. Separate attachment closure required; distinguish centroid termination from actual collection. Linear finite-width/diffusion first-passage correction improves aggregate absolute charge errors but is not universal. Six uncollected cases not final. All code and raw results in verified companion archive, summary tables committed; import before reproducing. Next realistic narrow-gap transport benchmark and controlled initial-position/population sweep, with held-out charge tests and time-step refinement. Preserve original Fonte attribution and historical solver files.

## Radius and strong-space-charge field scan (2026-12-11)

See [RADIUS_FIELD_RESULTS.md](RADIUS_FIELD_RESULTS.md) and [timestamped record](../../docs/research_log/2026-12-11_12-46-58_radius_and_strong_space_charge.md). 33 synthetic cases; smaller radius and higher E reach eligible F~0.17–0.29, but high fields hit table support and actual collecting cases in strong regime do not complete. Weak M3 extrapolation fails badly for strong free N(z); simple radius scaling collapses curves approximately but not onto weak M3. Six fully collected cases remain weak; do not claim strong final-charge validation. Exact code and raw results in verified companion archive, summary evidence committed. Next resolve actual transport tables and collection/boundary physics, then test simple closures against strongly saturated, completed independent charge outcomes. No silent extrapolation, preserve attribution and original sources.
