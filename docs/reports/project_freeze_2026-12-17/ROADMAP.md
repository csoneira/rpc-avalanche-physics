# Future research roadmap (advisory; frozen 2026-12-17)

Long-term goal: a computationally efficient, physically justified avalanche model that predicts compatible integrated electronic/ionic signals and measured charge distributions, not merely an instantaneous coefficient. The user may alter priorities. No task below is READY; only a new explicit user objective may reopen development. Start from the [freeze report](README.md) and current [handover](../../../CONTINUATION.md).

## Maximum priority on resumption

**Restore photoionization to the current axisymmetric hydrodynamic model.** Photoionization was included in Fonte's 1996 model but is absent from the present axisymmetric backend. Give this physical extension highest priority when the numerical research resumes. The project remains frozen; this priority is advisory and does not authorize implementation or execution.

| Stage | Objective | Dependency and exit evidence |
| --- | --- | --- |
| A1 | Recover existing scalar frozen geometry, exact fit evaluations and charge history through 43 ns | Optional, lowest-cost. Use historical AXISYM-046 as specification only; reauthorize new packet if desired. Verify exact source hashes, publish CSV/JSON and SVG; no new solver. |
| A2 | Complete literature scientific acceptance | Both displayed graphical and numerical-axis galleries have user approval. Complete independent source identity, unit/calibration, charge definition, uncertainty, gap/field/gas, selection and source-class checks; resolve missing overlay/source issues as appropriate. Accept series independently; graphical approval is not enough. |
| A3 | Define compatible benchmark subsets | Predeclare calibration, validation and holdout sets, avoid duplicate data, match weighting, electronics, geometry and charge observables. |
| B1 (C2) | Finish reference electron collection | Optional after resources and explicit authorization. Preserve 43 ns checkpoint, require measured host gates. Collection N/peak<=1e-6 and Qe_rem/abs(Qe)<=1e-5 with losses/residuals; do not equate projection stability with final charge. |
| B2 (C3) | Quantify numerical convergence of integrated charges | Complete B1; targeted axial/radial/time/domain controls and exact final-charge comparison; quantify uncertainty. |
| C1 (C4) | Design and implement dynamic reduced model | Explicit separate ionization/attachment, drift, geometry, weighting and loss closures. Freeze candidate fit parameters; analytic and software tests; no fitting on holdout. |
| C2 (C5) | Paired reference/reduced integrated-charge comparison | B2 and C1. Compare same field/gap/seed by signed absolute/relative electronic, positive/negative ionic and total errors, collection time/loss; provisional 5% screening target, not physical acceptance. |
| D1 | Realistic transport and detector weighting | Independently sourced gas data, field support/units, anisotropic diffusion, ion dynamics and finite electrode/dielectric weighting; track uncertainties. Can proceed independently of B if user chooses. |
| D2 (C6) | Independent field/gap/seed validation | Scientifically accepted benchmarks, frozen model, verified simulation convergence, appropriate observables; report failures and holdout performance. |
| D3 | Stochastic primary and avalanche fluctuations | Validate spectra, selection, electronics and thresholds; distinguish avalanche/streamer populations. |

Keep both experimental and numerical branches of evidence identifiable. Use existing results before new solves. Reuse exact-source tests where applicable; run focused new tests and complete release gates for new versions. Do not assign arbitrary physical acceptance tolerances without experimental uncertainty. No automatic progression or dependency installation, host modification, checkpoint continuation or agent handoff. The next step is a user decision, not a scheduled task.
