# Electric-field dependence, 2026-12-11

Seven fields from 7 to 8.5 kV/cm, fixed Ar+TEA cylindrical model, 1200 and 2400 cells. The 8.25 and 8.5 kV/cm cases are held out of the fit. The original solver is unchanged; the FFT backend applies the same discrete matrices. Dense/FFT comparisons through 80 ns agree to <5e-15 relative max norm for the 7, 7.25 and 7.5 kV/cm reference cases. Five local regression tests passed.

For electron centroid <= 2.8 mm, common population support 2.014e4–1.963e5 and fields 7–8 kV/cm, the shared M3 fit gives Ns_ref=8.0182358e7, B=0.9991698, p=-2.1096865, RMSE=3.83734e-6; held-out-field RMSE=5.38288e-6. At 2400 cells B=0.9991978, p=-2.1090099. Fixed p=-2 gives RMSE=7.00752e-6 versus 1.15796e-4 for p=0. The training range reaches only 0.2814% suppression, so Ns_ref is extrapolated. The weak-field theoretical variable is N*dln(alpha0)/dE, proportional to N/E^2 for this gas law if charge geometry is fixed. p depends on position cutoff: -2.191 at 2.4 mm, -2.110 at 2.8, -2.024 at 3.0, -1.553 with no centroid cutoff.

Held-out fields at 8.25 and 8.5 kV/cm: fixed p=-2 RMSE on training population support 4.80e-6 and 1.97e-5 (six and three snapshots); free-p predictions across all central snapshots RMSE 0.00335 and 0.01480. Strong suppression and recovery are not universal. Min F at 8.25 and 8.5 kV/cm is 0.5950 and 0.5745 at 1200 cells, 0.5838 and 0.5597 at 2400 cells. At 8.5 the minimum occurs near centroid 2.73 mm, so a centroid cutoff is not proof of negligible boundary effects. At 8 kV/cm and 76 ns, F=0.9810 despite weighted mean E/E0=0.8083; alpha at that mean gives F=0.4109, and weighted field std/E0=0.4581. Heterogeneity is important; electrode causation is not isolated. The high fields at 8, 8.25 and 8.5 kV/cm stop early at 117.975, 104.364 and 83.118 ns on 1200 cells. Refinement horizons 85 or 70 ns only. The late recovery is mesh-sensitive; no streamer or experimental validation. Dense and first refinement runs externally interrupted; original interrupted manifests retained and state corrected explicitly. No time-step convergence claim.

## Reproduction
From fonte1996/, use requirements.txt, Python 3.11+, OPENBLAS_NUM_THREADS=1. New runs via `python software/run_proposal_fft.py configs/proposals/field_dependence.json --run-id NEW_ID`. Re-analysis consumes persisted results only:

```
python software/field_patterns.py results/field_dependence/field_fft_1200 --refined results/field_dependence_mesh_check/field_fft_2400 results/field_dependence_mesh_check/field_fft_2400_high --output results/field_dependence/field_fft_1200/analysis/patterns_recheck
python software/field_extrapolation.py results/field_dependence/field_fft_1200 results/field_dependence_extrapolation/field_fft_1200 results/field_dependence_extrapolation_mesh/field_fft_2400 --output results/field_dependence/field_fft_1200/analysis/extrapolation_recheck
```

The companion ZIP (`fonte1996_field_sweep.zip`) includes raw arrays, configurations, scripts, manifests, diagnostics and figures. The two dedicated comparative analysis scripts and numerical outputs still require companion archive import; they are not yet in Git. Verify `sha256sum -c FIELD_SWEEP_SHA256SUMS` after extracting at repository root and changing into fonte1996/. Do not overwrite any locally modified files without reviewing them.
