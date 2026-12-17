# Axisymmetric RPC avalanche investigation: consolidated findings through 43 ns

**Date:** 2026-12-16. **Status:** closed at the user's request; partial scientific reference, not a completed collection trajectory. **Reviewed repository snapshot:** `7895c2a4f4e3c7b7cab6386c093b8790ade3f4ce`. No new simulation, numerical fitting, regression execution or raw-data regeneration was performed in preparing this report.

## 1. Scope and attribution

This campaign independently extends Paulo Fonte's hydrodynamic avalanche model (1996, DOI [10.1109/23.502307](https://doi.org/10.1109/23.502307)); preserve the [NOTICE](../../fonte1996/NOTICE.md) and [citation](../../fonte1996/CITATION.bib). The immediate objective evolved from axisymmetric transport verification, to testing population-dependent space-charge suppression and electrode proximity, to understanding integrated electronic and ionic signal. Results concern deterministic synthetic transport, not a gas-specific or experimentally validated detector prediction.

The numerical model uses axisymmetric finite-volume drift-diffusion, self-consistent Poisson field and temporal ionization/attachment, with stationary ions, isotropic synthetic transport, ideal parallel-plate weighting, and an artificial outer radial wall. The main higher-gain reference uses 9 kV/cm, 2.5 mm gap, 1 mm radial extent, 48×500 cells (dr=20.8333 um, dz=5 um), MUSCL, CFL 0.4, and a neutral 100-electron Gaussian seed at z=0.2 mm (sigma_r=sigma_z=50 um, truncated at 3 sigma). Saved cadence 0.5 ns. The earlier 6 kV/cm low-gain case and 3.5 mm geometry control are distinct cases. See [low-gain verification](AXISYMMETRIC_LOW_GAIN_VERIFICATION.md), [higher-gain verification](AXISYMMETRIC_HIGHER_GAIN_VERIFICATION.md), and [charge programme](AXISYMMETRIC_CHARGE_VALIDATION_PLAN.md) for precise contracts and detailed controls.

## 2. Numerical verification and the growth observable

Separate net reaction from electrode escape: I=integral(n_e nu_i dV), A=integral(n_e nu_a dV), P=integral(n_e |v_flux| dV), L=outward electron loss rate. dN/dt=I-A-L. The normalized intrinsic net-reaction coefficient is F=(I-A)/(P alpha_nominal) (when defined); it is not the population derivative or historical impact-only Townsend coefficient. Fits and recovery comparisons use the initial increasing branch with positive net reaction, L/(I-A)<0.01 and N/sampled_peak>1e-6.

The low-gain 6 kV/cm reference reached sampled collection at 64 ns; sampled peak N=532.759632173 at 49 ns, Qe=0.0423974215821 fC, conditional projected total 0.201166765742 fC. Mesh, radius, CFL and cadence comparisons support the provisional low-gain configuration, not a general error bound. At 9 kV/cm through 25 ns, N=6.574243M and F=0.767472. The 48×1000 axial control changed endpoint N by -0.58335%, F by -0.24311%; maximum matched-population |delta F| at the selected populations was 0.00236633. Other separate radial, CFL and radius changes were smaller in these early comparisons. These do not establish combined convergence at later high charge.

## 3. Population-only closure and electrode proximity

The historical M3-shaped law F=1/[1+(N/N_half)^B] is descriptive when applied to this net-reaction observable. At 25 ns, the free-B M3 fit had RMSE 0.0026464, N_half=2.9152e7, B=0.767481; half suppression was outside the observed support. Fitting only through 20 ns instead gave N_half=1.73756e7 and B=0.899299. Window dependence is larger than the tested early numerical sensitivities.

The extended 35 ns trajectory changes the interpretation:

| Quantity | Coarse 48×500 | Fine 48×1000 |
| --- | ---: | ---: |
| Minimum qualifying F at 30 ns | 0.655395 | 0.652613 |
| Last qualifying F at 32.5 ns | 0.856229 | 0.826962 |
| Rebound in F | 0.200834 | 0.174350 |
| First excluded saved state | 33 ns | 33 ns |

The coarse population increases from 29.5161M at the minimum to 61.3135M at 32.5 ns. The sampled peak of 94.4441M at 34.5 ns occurs after the reaction-dominated branch ends; the first F<=0.5 is also outside that branch. Neither is evidence of an intrinsic saturation equilibrium. The free-M3 fit frozen at 25 ns has RMSE 0.200660 on the 15 new qualifying samples; all four tested monotone laws miss the rebound. Axial refinement preserves the rebound but reduces its amplitude by 13.19%; convergence is not established.

### Geometry controls

Frozen-density Poisson counterfactuals (136 solves, normalized Gauss residual <=6.32e-14) change anode location while preserving the original charges and nominal applied field; the extended radial boundary is part of the geometry change. At 32.5 ns:

| Anode shift | Coarse F | Fine F |
| --- | ---: | ---: |
| 0 mm | 0.856229 | 0.826962 |
| 0.5 mm | 0.609269 | 0.604692 |
| 1 mm | 0.599622 | 0.595541 |
| 2 mm | 0.598706 | 0.594671 |

The 1 and 2 mm shifts remove the sampled rebound on the tested 25–32.5 ns segment. A separate self-consistent 3.5 mm-gap trajectory (48×700, same field and seed overlap) remains qualifying through 35 ns, reaching N=97.448485M and F=0.586172. At matched N=60M, long-gap minus reference F=-0.249158, much larger than the tested axial discrepancy of 0.014037. These are geometry-specific counterfactuals and an independent geometry trajectory, not a decomposition into unique image-charge causes or a universal law.

**Finding:** for these synthetic conditions, F(N) alone cannot describe both observed geometries exactly. An observed-state coefficient closure including centroid distance d=g-z_c improves the descriptive transfer. The fixed-k and free-k positive boundary corrections trained on coarse early and frozen states are frozen candidates, not validated predictive transport laws.

| Coefficient model | Weighted training RMSE | Fine actual late RMSE | Long-gap actual late RMSE |
| --- | ---: | ---: | ---: |
| M3 | 0.028686 | 0.083001 | 0.037513 |
| Floor M3-like | 0.017859 | 0.058677 | 0.021074 |
| Fixed-k geometry term | 0.003422 | 0.013128 | 0.002435 |
| Free-k geometry term | 0.001367 | 0.005303 | 0.002937 |

Fixed k transfers slightly better to the longer gap and is better conditioned (local Jacobian condition 27.68 vs 511.53); free k better fits the training and fine cases. These scores use observed N,d rather than predicted trajectories. No selection by final charge has been performed. See [AXISYM-015–020](AXISYMMETRIC_HIGHER_GAIN_VERIFICATION.md) for training support, weighting and model-form limitations.

## 4. Signal definitions and 35 ns charge-budget result

Use ideal planar weighting w=z/g. Qe(t) is the accumulated signed electron signal from accepted-stage flux quadrature. With elementary charge magnitude e, remaining electronic projection Qe_rem=e*integral(n_e*(1-w)dV), positive ion projection Qplus=e*integral(nplus*w dV), negative ion projection Qminus=e*integral(nminus*(1-w)dV). Qe_proj=Qe+Qe_rem, Qi_proj=Qplus+Qminus, Qtot_proj=Qe_proj+Qi_proj. These are conditional projections assuming the specified electrode collection without further reactions or side loss; no ionic drift waveform was computed. Charge/moment identities include weighted radial escape. A neutral initial seed already has nonzero projected charge. See [signal identities](../../fonte1996/docs/AXISYMMETRIC_CHARGE.md).

C1/AXISYM-021 completed 213 saved-state budgets across coarse, fine and long-gap histories (71 states each), with charge/moment/eventual and rate identities at roundoff scale. At 35 ns in the coarse case, the 30–35 ns window accounts for 76.35% of accumulated electronic, 46.56% of projected electronic, 80.07% of projected ionic, and 76.54% of projected total change since the initial seed. The 32.5–35 ns window accounts for 50.77%, 23.09%, 54.56% and 51.25% respectively. These are temporal increments normalized to the common 35 ns endpoint, not isolated causal effects of the coefficient rebound. Disjoint interval fractions in the original C1 result use their own interval endpoints and must not be added as common-endpoint shares. At 35 ns the fine-vs-coarse differences were -1.109% accumulated Qe, -1.296% projected Qe, -0.373% projected Qi and -0.471% projected total. These are partial-endpoint differences, not final-charge convergence. [C1 execution and exact input identities](../research_log/2026-12-16_12-12-14_axisym_021.md).

## 5. C2 partial collection continuation: final accepted 43 ns

The intended reference horizon was 65 ns; execution stops at 43 ns by user decision. The original 0–35 ns AXISYM-016 history was preserved, verified and imported as an absolute-time anchor, with 71 historical states and 4,115 cumulative steps. The anchored continuation added 16 save intervals, 1,058 integration steps, and no fabricated historical per-frame step counts. The 35 ns seam occurs exactly once in the 87-row merged scalar history. The 17 suffix frames cover 35–43 ns, including the anchor. No terminal record exists. No fresh growth/Poisson reconstruction was performed during the final charge-only analysis.

### Accepted scalar observations

All charges are pC. N is in millions of electrons. Asterisks indicate conditional projected rather than fully collected charge. Values are rounded from the published accepted reviews; they are not a replacement for the external full-precision report.

| t (ns) | N (million) | Qe accumulated | Qe remaining* | Qe projected* | Qi projected* | Qtot projected* |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 35.0 | 93.564539 | 1.340425 | 1.122589 | 2.463014 | 20.922376 | 23.385389 |
| 35.5 | 91.408283 | 1.463514 | 1.071735 | 2.535249 | 21.760668 | 24.295917 |
| 38.0 | 73.564569 | 1.911260 | 0.745992 | 2.657251 | 23.275879 | 25.933131 |
| 43.0 | 55.936352 | 2.189270 | 0.445133 | 2.634403 | 23.476946 | 26.111350 |
| 35–43 ns change (%) | -40.22 | 63.33 | -60.35 | 6.96 | 12.21 | 11.66 |

35–43 ns absolute changes: accumulated Qe +0.8488451716 pC; remaining Qe -0.6774554746 pC; projected Qe +0.1713896970 pC; projected Qi +2.5545707136 pC; projected total +2.7259604106 pC. The ionic projection represents about 93.71% of that projected-total increment, a temporal accounting fraction only.

38–43 ns: N -23.96%; accumulated Qe +14.55%; remaining Qe -40.33%; projected Qe -0.86%; projected Qi +0.86%; projected total +0.69%. The projected electron and total charges change slowly over these observed endpoints relative to the remaining population. This suggests partial stabilization of the projections, not full collection, final charge convergence, or a mechanism attribution. The projections are conditional and may still change.

### Why 43 ns is not a collected reference

At the last accepted endpoint N/sampled prefix peak is approximately 0.592270, and Qe_rem/Qe=0.203325. Both are far above the provisional collection conditions of 1e-6 and 1e-5. Projected electron charge is 2.6344033289 pC while the accumulated value is 2.1892699606 pC; projected total is 26.1113498047 pC, not a measured final detector signal. The reported collection status is unstable/unverified, no qualifying time or persistent suffix, horizon incomplete. No final charge, charge-spectrum, or converged late-time trajectory is claimed. No extrapolation beyond 43 ns is made.

## 6. Checkpointing, software and execution evidence

The numerical candidate `51a5be9f1367e2630f169100c7e47a221b17c68b` passed 93 hosted tests on runs 49786869031 and 49786881966; the later revised resource guard passed 20 focused tests. These refer to specific tested source and environments, not a fresh full-suite result at closure. The later development CI policy intentionally skips draft promotion checks. Incremental checkpointing, original-seed absolute-time restart, streaming analysis, and scalar seam verification were implemented and exercised; actual import at 35 ns was successful. The observed resumed trajectory does not by itself prove uninterrupted 65 ns equivalence.

The 35–35.5 ns interval ran in 3.54 s, 35.5–38 ns in 13.58 s, 38–40.5 ns in 9.95 s, and 40.5–43 ns in 9.89 s. The last analysis ran in 1.67 s. The last two advance RSS values were 88,736 and 88,648 KiB; the corresponding reported cgroup peaks were 101,744,640 and 56,606,720 bytes, respectively. All reported memory.events counters were zero. Kernel cgroup accounting and process RSS are distinct; these measurements are not a universal bound. Protected launches used a 512 MiB memory cap, zero cgroup swap, one numerical thread, low priority, and 60 s per invocation. The known unsuppressed SciPy 1.14.1 PCHIP reciprocal-slope overflow warning occurred during advances; finite states and verified balances do not prove interpolation accuracy. No warning was reported in the charge-only analysis.

All 17 suffix record/payload hashes and the plan were verified in the final analysis; seven charge terms finite, losses monotone, suffix charge/moment/eventual residuals below 1e-10. Frame indices 0–16 cumulative steps: 4115,4177,4240,4303,4367,4431,4496,4561,4627,4694,4761,4829,4897,4966,5035,5104,5173.

### Evidence inventory

Raw numerical data and complete JSON stay outside Git on manzanita under `$HOME/.local/state/rpc-avalanche-physics/axisym-evidence/`. The following identities are reported by Codex and accepted in prior independent review; ChatGPT has not independently accessed or rehashed the private payloads. Do not regenerate or replace missing evidence.

| Artifact | SHA-256 |
| --- | --- |
| C1 AXISYM-021 result.json | f34d93bb34b82a81b13ac0c47fee0cef35b2c3be2680863ffababc8e91a0313b |
| Anchor receipt | c7a92ce2af44d935566b4f23491a7c64c3a8c52f6f968c41777b9fb9e854e3cd |
| Plan | faddef0826bb23248ea4e934900c32c51ff3b2d58a8a8f7b09908f7df4dac6af |
| 35.5 ns charge report | 811702deb5b9253e9c6efe2f2db29da98e66e491bebd8da75108051517f4c697 |
| 38 ns charge report | 9bfb727f347e0b0388ead7740896c0cad1135596327ba3de2d3ad568364b0097 |
| 43 ns charge report | 70a01df60c9ec0390bbe77a519ec675d39a75831bc17de29a6a24d70f3d19d80 |
| Protected phase helper | 4b253fc0cf555a7ecb40130630507dfac4260d9c3db1caf8a373af5c5888a4da |
| Resource guard | daa50632be720fe52ebf035071958b6c27c9c975cabd98700f0f091deecd0ceb |

Final analysis and advance reports reside in `AXISYM-041-20261216T181927/` (see paths.txt for the exact external store and inputs). The 43 ns report is the authoritative suffix hash inventory and full scalar record. Original receipt and plan were pinned in AXISYM-042. See [import review](../research_log/2026-12-16_16-22-10_axisym_033_review.md), [first advance](../research_log/2026-12-16_17-32-43_axisym_037_review.md), [35.5 ns review](../research_log/2026-12-16_17-43-16_axisym_038_review.md), [38 ns review](../research_log/2026-12-16_18-15-05_axisym_040_review.md), [43 ns execution](../research_log/2026-12-16_18-25-28_codex_axisym_041_executed.md) and [43 ns review](../research_log/2026-12-16_18-28-09_axisym_041_review.md).

## 7. Operational stop and outstanding scientific questions

AXISYM-042/043/044 were blocked before scientific execution. Available memory at their failing gates was 1399.89, 1523.93 and 1314.95 MiB, respectively. The first also failed the PSI full threshold; the latter two stopped at the first stricter 1792 MiB outer admission. The 512 MiB protected cap did not fail during these attempts because the scientific driver was not launched. AXISYM-042 reverified the 43 ns inventory; AXISYM-043/044 skipped the expensive rehash and report no store modifications. These are host resource admission failures, not demonstrated numerical failures. The earlier AXISYM-022 interruption has no established cause. Preserve all failed attempts. See [042](../research_log/2026-12-16_19-00-44_codex_axisym_042_blocked.md), [043](../research_log/2026-12-16_19-10-13_codex_axisym_043_blocked.md), [044](../research_log/2026-12-16_19-20-28_codex_axisym_044_blocked.md).

**Closed without further execution by explicit user instruction.** C1 completed; C2 remains partial at 43 ns. C3 (final-charge convergence), C4 (dynamic reduced model), C5 (same-geometry paired charge prediction), and C6 (independent prediction/physical validation) remain unexecuted. In particular, conditional coefficient-fit accuracy does not establish accuracy of integrated signals. Realistic provenance-verified gas transport, anisotropic diffusion, ion dynamics, dielectric/finite-electrode weighting, independent high-gain numerical convergence, stochastic primary/avalanche fluctuations and experimental benchmarks are outstanding. They are limitations and possible future objectives, not active authorizations.

The established findings are numerical accounting consistency, geometry-sensitive net reaction in the tested synthetic cases, the inadequacy of tested monotone population-only closures for the observed rebound, and partial stabilization of projected charges before demonstrated electron collection. No claim of a universal space-charge saturation law, causal decomposition of the late charge, final integrated detector charge, or experimental validation is warranted.

This report is a Markdown-only consolidation of published evidence and arithmetic derived from it, not a replacement for the detailed reports or raw arrays. No source, dependency, numerical parameter, historical report, raw data, test branch or main branch is changed. No future execution packet is authorized.
