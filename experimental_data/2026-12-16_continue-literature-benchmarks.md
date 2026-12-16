# Continue literature benchmarks

| **Continue the RPC avalanche physics literature-benchmark investigation on `csoneira/rpc-avalanche-physics`, branch `research/literature-benchmarks`.**<br>**Recover the current state from `experimental_data/README.md`, `WORKLOG.md`, the latest extraction manifests and the archived conversation `experimental_data/2026-12-15_rpc-literature-review.md`.**<br>**Continue with the highest-priority unfinished scientific and digitization tasks. Generate numerical datasets, reproducible scripts and visual validation overlays. Commit and verify all results directly through GitHub.**<br>**Work entirely online through ChatGPT. Do not involve Codex or modify any other branch.** |
| :--- |

## 1. Recovered repository state

The branch [`research/literature-benchmarks`](https://github.com/csoneira/rpc-avalanche-physics/tree/research/literature-benchmarks) was recovered directly through the GitHub integration.

The initial branch HEAD is `8136d357ff616df31c5b4d2581d7219e1a3bdab5`. I located the archived conversation, the branch-specific worklog under `experimental_data/WORKLOG.md`, the data contract, and the Phase 16 extraction manifest.

| Database indicator | Recovered state |
|---|---:|
| Numerical representation rows | 12,016 |
| Graphical records | 67 |
| Records with online visual comparisons | 55 |
| Outstanding graphical comparisons | 12 |
| Online visual-validation coverage | 82.1% |
| Latest completed extraction phase | 16 |
| Scientifically accepted datasets | None yet |

The previous investigation establishes the following continuation priorities:

| Priority | Source | Objective |
|---:|---|---|
| 1 | Lopes, Fonte and Mangiarotti (2012) | Experimental gas-mixture dependence and charge spectra |
| 2 | Lippmann (2003) dissertation | Remaining microscopic avalanche benchmarks |
| 3 | RCC simulation, Figure 17 | Cross-gap charge comparisons and validation overlays |
| 4 | Remaining publications | Complete the outstanding visual comparisons |

I will preserve the distinction between experimental measurements, numerical simulations, analytical predictions and derived quantities. No provisional dataset will be promoted to accepted status solely because its digitization has been completed.

## 2. Phase 17: microscopic avalanche diagnostics

I processed the complete spatial-profile archive from Lippmann's Figure 6.12, validating the vertex ordering, series identities, coordinate transformations and per-panel vertex counts.

The new dataset includes spatial integrals, estimated carrier populations, field extrema and the spatially averaged axial field.

For the electron population, the graphical estimator is

\[
\widehat N_e(t)=
\frac{1}{\Delta z}
\int_{z_{\min}}^{z_{\max}}n_e(z,t)\,\mathrm dz,
\qquad
\Delta z=\frac{2\ \mathrm{mm}}{500}
=4\ \mathrm{\mu m}.
\]

Equivalent estimators were calculated for positive and negative ions.

### Numerical results

| Time (ns) | Estimated electron population | Minimum field (kV/mm) | Maximum field (kV/mm) | Mean field (kV/mm) |
|---:|---:|---:|---:|---:|
| 0.00 | 30.3 | 5.000 | 5.000 | 5.000 |
| 1.42 | 238 | 5.000 | 5.000 | 5.000 |
| 5.60 | \(4.35\times10^5\) | 4.933 | 5.042 | 5.000 |
| 7.34 | \(9.84\times10^6\) | 4.387 | 5.559 | 5.000 |
| 9.09 | \(1.18\times10^8\) | 2.745 | 7.390 | 5.017 |
| 10.48 | \(1.44\times10^8\) | 2.516 | 7.577 | 5.035 |
| 15.48 | 0 | 1.966 | 8.299 | 5.043 |

These are **graphically reconstructed population proxies**, not exact sums of the original simulation's discrete charge-carrier populations.

### Scientific interpretation

At the final snapshot, the plotted electron population has disappeared, but the electric field remains highly distorted:

\[
\frac{E_{\min}}{E_0}\simeq 0.393,
\qquad
\frac{E_{\max}}{E_0}\simeq 1.660.
\]

Thus, the residual field exhibits approximately **61% local suppression and 66% local enhancement**, despite the absence of a visible free-electron population.

This reinforces the distinction between two scientific objectives:

- Modelling electron multiplication through an effective population-dependent Townsend coefficient.
- Modelling the complete spatial and temporal evolution of the space-charge field, including residual ions.

The latter generally requires more state information than the instantaneous electron population alone. This result does not, by itself, invalidate a reduced-order saturation law for predicting avalanche charge.

**Published artifacts:** [Numerical CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/derived/figure_6_12_spatial_diagnostics.csv) · [Source-aligned field-extrema overlay](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_12_field_extrema_overlay.svg)

## 3. RCC cross-gap benchmark

The original RCC publication was recovered in its publisher HTML version. Its description resolves an important uncertainty in the Phase 02 extraction metadata. ([Springer](https://link.springer.com/article/10.1140/epjc/s10052-026-15576-5))

| Simulation parameter | Verified value |
|---|---|
| Gas gaps | 0.5, 1 and 2 mm |
| Electrode thickness | 1.8 mm |
| Gas composition | 95.2% C₂H₂F₄, 4.5% isobutane, 0.3% SF₆ |
| Temperature | 293.15 K |
| Pressure | 1013 mbar |
| Events per configuration and voltage | 5,000 |
| Effective Townsend coefficient rescaling | 1.43 |
| Figure 17 selection | All simulated events |
| Figure 18 charge-ratio selection | Events with induced charge above 20 fC |

### Matched-field charge dataset

I matched the previously digitized total and induced charge measurements from the two numerical panels of Figure 17, obtaining 38 paired field conditions.

| Gas gap | Matched conditions | Minimum ratio | Maximum ratio |
|---|---:|---:|---:|
| 2 mm | 13 | 11.88 | 20.71 |
| 1 mm | 13 | 11.44 | 25.03 |
| 0.5 mm | 12 | 15.32 | 34.55 |
| **Total** | **38** | | |

One additional total-charge point could not be matched to an induced-charge point. It was excluded from the derived ratio dataset without interpolation.

### An important distinction for model validation

The two observables

\[
R_1=\frac{\langle Q_{\mathrm{tot}}\rangle}
{\langle Q_{\mathrm{ind}}\rangle}
\]

and

\[
R_2=\left\langle
\frac{Q_{\mathrm{tot}}}{Q_{\mathrm{ind}}}
\right\rangle
\]

are not generally equivalent. Differences in event selection further prevent direct comparison.

At approximately 50 kV/cm, for the 2 mm gap:

| Quantity | Value |
|---|---:|
| Digitized mean total charge | 16.90 pC |
| Digitized mean induced charge | 1.253 pC |
| Ratio of means | 13.49 |
| Graphical ordinate uncertainty interval | 12.76–14.27 |
| Author-reported mean event-wise ratio | Approximately 15 |

The uncertainty interval accounts only for the existing graphical ordinate uncertainty. It does not represent a statistical confidence interval.

**Published artifacts:** [Matched-field CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/rcc_2026/derived/figure_17_matched_charge_means.csv) · [Derived charge-ratio visualization](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/rcc_2026/validation/figure_17_ratio_of_means.svg)

## 4. Repository publication and verification

All Phase 17 results have been committed directly to GitHub.

**Commit:** [`0b9f7bd`](https://github.com/csoneira/rpc-avalanche-physics/commit/0b9f7bd07e08806b5dc46161bd22056829aee464)

| Verification | Result |
|---|---|
| Files added or updated | 8 |
| Derived numerical rows | 45 |
| New visualizations | 2 SVGs |
| Input Git blob identities verified | 11/11 |
| Regenerated artifacts matching remote content exactly | 4/4 |
| Worklog updated | Yes |
| Changes outside `experimental_data/` | None |
| Other branches modified | None |
| Codex involvement | None |

The committed analysis function was independently retrieved from GitHub and executed again against the pinned input files. All four generated numerical and graphical artifacts matched their published content exactly.

**Documentation:** [Phase 17 report](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE17.md) · [Extraction manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase17_manifest.json) · [Reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase17.mjs)

## 5. Updated database status

| Indicator | Current |
|---|---:|
| Original numerical representation rows | 12,016 |
| Additional Phase 17 derived rows | 45 |
| Original graphical records | 67 |
| Records with original-source PNG comparisons | 55 |
| Online visual-validation coverage | 82.1% |

The derived numerical rows are deliberately counted separately to prevent duplication of scientific evidence.

## 6. Outstanding tasks and limitations

| Priority | Task | Status |
|---:|---|---|
| 1 | Lopes et al. (2012) charge spectra | Blocked by source accessibility and overlapping raster traces |
| 2 | Lippmann Figs. 6.17–6.19 | Source text reviewed; graphical extraction pending |
| 3 | RCC Fig. 17 | Numerical analysis completed; original-source PNG pending |
| 4 | Remaining 12 graphical comparisons | Pending |
| 5 | Independent scientific acceptance | Pending |

The original Lopes PDF from the previous conversation was unavailable in the current environment. Public PDF screenshot retrieval and the RCC original figure retrieval also failed. Consequently, I prioritized reproducible analysis of the existing numerical archive rather than introducing unreliable digitizations.

The standalone Node.js wrapper and browser rendering of the new SVGs have not been independently tested, although the committed numerical analysis function was successfully re-executed and verified.

**No new independent experimental observations were introduced, and no model fitting was performed.**

---

RPC Avalanche Physics | Phase 17 | Verified HEAD `0b9f7bd`

2026-12-16 07:14:54 UTC

| **continue** |
| :--- |

## Phase 18: gas-mixture dependence and charge-distribution benchmarks

The previous Phase 17 commit was verified at `0b9f7bd`. I have continued exclusively on `research/literature-benchmarks`.

### 1. Experimental gas-mixture dependence: Rigoletti et al. (2023)

I recovered additional experimental measurements from Table 2 of *Performance studies of RPC detectors operated with C₂H₂F₄ and CO₂ gas mixtures*, extending the previously archived Table 3 dataset.

| CO₂ concentration | Mean avalanche charge (pC) | Mean streamer charge (pC) | Streamer probability |
|---:|---:|---:|---:|
| Standard mixture | 1.90 ± 0.01 | 70.4 ± 0.4 | 0.8 ± 0.1% |
| 30% | 2.50 ± 0.01 | 72.4 ± 0.5 | 6.1 ± 0.2% |
| 40% | 2.70 ± 0.01 | 86.1 ± 0.7 | 13.5 ± 0.3% |
| 50% | 3.20 ± 0.10 | 119.9 ± 1.3 | 24.9 ± 0.4% |

These measurements concern 2 mm gas-gap RPCs operated at their respective working points. The standard-mixture reference is identical to that already archived from Table 3. ([CERN Document Server](https://cds.cern.ch/record/2849047/files/1-s2.0-S0168900223000785-main.pdf#page=4))

Between the standard mixture and the mixture containing 50% CO₂:

- Mean avalanche charge increases by **68.4%**.
- Mean streamer charge increases by **70.3%**.
- Streamer probability increases by a factor of **31.1**.

These data provide useful constraints on gas-mixture-dependent avalanche models. However, the working voltage changes between mixtures, so the results must not be interpreted as measurements at a fixed electric field.

### 2. Pure-isobutane numerical benchmark

Lippmann's dissertation, Figure 6.21(a), provides three previously unarchived mean total signal charges for simulated 0.3 mm single-gap RPCs filled with pure isobutane.

| Applied voltage (kV) | Nominal field (kV/cm) | Mean total signal charge (pC) |
|---:|---:|---:|
| 2.4 | 80.00 | 0.36 |
| 2.6 | 86.67 | 1.51 |
| 2.8 | 93.33 | 3.54 |

The simulations include inefficient events but exclude unstable numerical events. The author also reports that their means differ from the measured means by approximately a factor of three. ([GSI](https://web-docs.gsi.de/~lippmann/files/Dissertation.pdf))

This dataset is particularly valuable for separating space-charge suppression from electron attachment. Unlike the electronegative standard RPC mixtures, the dissertation's pure-isobutane model has no attachment term.

A 16.7% increase in nominal field produces a **9.83-fold increase in simulated mean charge**.

These are numerical benchmarks, not experimental measurements. The corresponding measured spectra in Figure 6.21(b) remain to be digitized.

### 3. RCC benchmark: exact charge-distribution statistics

I recovered the numerical statistics printed in Figures 15–16 of the original RCC preprint, arXiv:2510.05631v1.

**Configuration:** 2 mm planar RPC, 10 kV, 10,000 simulated events.

| Observable | Mean | Standard deviation |
|---|---:|---:|
| Total charge (pC) | 15.97 | 13.94 |
| Induced charge (pC) | 1.247 | 1.426 |
| Event-wise charge ratio | 15.21 | 3.791 |

The corresponding ratio of mean charges is

\[
\frac{\langle Q_{\mathrm{tot}}\rangle}
{\langle Q_{\mathrm{ind}}\rangle}
=\frac{15.97}{1.247}=12.807.
\]

The mean event-wise ratio is approximately 18.8% higher.

The statistical uncertainties printed by the authors have also been preserved in the numerical dataset. The total-charge histogram contains 87 overflow entries; whether these contribute to its reported statistical moments remains unresolved. ([arXiv](https://arxiv.org/pdf/2510.05631))

[Complete numerical CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/rcc_2026/digitized/preprint_v1_fig15_16_printed_stats.csv)

## 4. Microscopic Townsend coefficient: attachment-dominated evolution

I independently cross-checked Lippmann's dissertation Figure 7.9 against the previously digitized Figure 23 of the 2004 publication.

All six electron population and time labels match exactly.

| Time (ns) | Electron population | Local effective Townsend coefficient |
|---:|---:|---|
| 0.95 | 19,690,147 | Negative in the avalanche centre |
| 1.00 | 30,202,750 | Negative in the avalanche centre |
| 1.10 | 60,820,147 | Below −100 mm⁻¹ near the anode |
| 1.24 | 23,044,640 | Minimum approximately −150 mm⁻¹ |
| 1.31 | 1,858,747 | Minimum approximately −600 mm⁻¹ |
| 1.62 | 15,649 | Minimum approximately −200 mm⁻¹ |

These local coefficients are explicitly discussed in the dissertation. They are not spatially averaged multiplication coefficients. ([GSI](https://web-docs.gsi.de/~lippmann/files/Dissertation.pdf))

### Implication for the Fonte-type model

For the generalized rational suppression law,

\[
\alpha_{\mathrm{eff}}(N)
=\frac{\alpha_0}{1+(N/N_s)^b},
\]

with \(\alpha_0>0\), \(N_s>0\) and \(b>0\), one necessarily obtains

\[
\alpha_{\mathrm{eff}}(N)>0.
\]

Consequently, this formulation cannot reproduce negative local effective Townsend coefficients.

This is a structural limitation when modelling attachment-dominated microscopic evolution. It is not necessarily a limitation when modelling integrated avalanche charge.

A possible extension would distinguish ionization suppression from attachment:

\[
\boxed{
\alpha_{\mathrm{eff}}(N,E)
=
\alpha_{\mathrm{ion},0}(E)
f_{\mathrm{ion}}(N)
-
\eta_0(E)f_{\mathrm{att}}(N)
}
\]

Such an extension would require independent validation. Furthermore, the decline of the electron population cannot be attributed exclusively to attachment because electrons also leave the gas gap through collection at the anode.

[Population and Townsend coefficient cross-reference](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_7_9_cross_reference.csv)

## 5. Published numerical datasets

| Publication | Dataset | Visualization |
|---|---|---|
| Rigoletti (2023) | [Table 2 CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/rigoletti_et_al_2023/digitized/table_2.csv) | [Reconstruction](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/rigoletti_et_al_2023/validation/table_2_avalanche_means_reconstructed.svg) |
| Lippmann (2003) | [Pure-isobutane CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_6_21a_printed_means.csv) | [Reconstruction](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/validation/figure_6_21a_printed_means_reconstructed.svg) |
| Lippmann (2003) | [Figure 7.9 CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/figure_7_9_cross_reference.csv) | Duplicate cross-reference |
| RCC preprint | [Figures 15–16 CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/rcc_2026/digitized/preprint_v1_fig15_16_printed_stats.csv) | Printed statistics |

## 6. Repository verification

**Commit:** [`4d4029c`](https://github.com/csoneira/rpc-avalanche-physics/commit/4d4029c31051d579754d6c991d7425262130affb)

| Verification | Result |
|---|---|
| Files added or updated | 16 |
| New experimental conditions | 3 |
| New numerical summary rows | 6 |
| Duplicate population records identified | 6 |
| Reconstructed SVG figures | 2 |
| Regenerated artifacts matching remote content exactly | 6/6 |
| Publication index and metadata updated | Yes |
| Changes outside `experimental_data/` | None |
| Other branches modified by this investigation | None |
| Codex involvement | None |

[Phase 18 report](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE18.md) · [Manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase18_manifest.json) · [Reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase18.mjs)

## 7. Cumulative database status

| Indicator | Previous | Current |
|---|---:|---:|
| Unique numerical representation rows | 12,016 | **12,025** |
| Additional derived rows | 45 | 45 |
| Graphical records | 67 | 67 |
| Original-source visual comparisons | 55 | 55 |
| Visual-validation coverage | 82.1% | 82.1% |

### Remaining limitations

Original PDF and figure-image retrieval failed again across several public repositories. The new numerical datasets therefore use directly printed values recovered from indexed publication text, rather than graphical digitization.

The two new SVGs are reconstructions, not original-source overlays. The standalone Node.js reproduction wrapper has not been independently executed, although its analysis function was retrieved from GitHub and successfully re-executed.

Lopes et al. (2012) remains the highest-priority unresolved experimental source. All newly extracted data remain provisional.

---

RPC Avalanche Physics | Phase 18 | Verified HEAD `4d4029c`

2026-12-16 07:28:40 UTC

| **lets continue digitizing** |
| :--- |

# Phase 19: Lippmann & Riegler (2003), Figure 7

This phase returns to actual graphical digitization. I recovered the original PDF from the repository and extracted **all 16 plotted markers directly from its embedded vector geometry**, without estimating their positions from raster pixels.

## 1. Original figure and validation overlay

| Original figure | Digitization overlay |
|---|---|
| ![Original figure](sandbox:/mnt/data/phase19/figure_7_source_full.png) | ![Digitized figure](sandbox:/mnt/data/phase19/figure_7_overlay_full.png) |

The plotted observable is

\[
\boxed{
R_{\alpha}(E)=\alpha(E)
\frac{Q_{\mathrm{ind}}}{Q_{\mathrm{tot}}}
}
\]

In the proportional avalanche regime, this quantity approaches the weighting-field magnitude, approximately \(1.25\ \mathrm{mm}^{-1}\). Its departure from this value indicates the onset of space-charge effects. ([GSI](https://web-docs.gsi.de/~lippmann/files/paper/TNS-00029-2002.pdf))

## 2. Complete digitized dataset

| Applied field (kV/cm) | \(\alpha Q_{\mathrm{ind}}/Q_{\mathrm{tot}}\) (mm⁻¹) |
|---:|---:|
| 63.335 | 1.247 |
| 66.671 | 1.085 |
| 70.006 | 1.201 |
| 73.341 | 1.247 |
| 76.677 | 2.333 |
| 79.982 | 4.388 |
| 83.317 | 6.836 |
| 86.653 | 9.515 |
| 89.988 | 12.402 |
| 93.323 | 15.543 |
| 96.659 | 18.776 |
| 99.994 | 21.986 |
| 103.329 | 24.965 |
| 106.665 | 28.822 |
| 110.000 | 32.933 |
| 113.335 | 35.866 |

The digitization uncertainty allowances are:

\[
\delta E=\pm0.1401\ \mathrm{kV/cm},
\qquad
\delta R_\alpha=\pm0.1067\ \mathrm{mm}^{-1}.
\]

These are graphical coordinate sensitivity bounds, not statistical uncertainties.

[Complete numerical CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/digitized/figure_7.csv) · [Raw vector coordinates](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/digitized/figure_7_raw.csv)

## 3. Scientific relevance

This observable is particularly useful for discriminating between avalanche saturation models because it simultaneously constrains the total and induced charges.

At approximately \(100\ \mathrm{kV/cm}\),

\[
\frac{R_\alpha}{|E_w|}
\simeq \frac{21.986}{1.25}
\simeq 17.59.
\]

At the highest digitized field,

\[
\frac{R_\alpha}{|E_w|}
\simeq 28.69.
\]

The substantial departure from the proportional-regime prediction provides a sensitive benchmark for comparing the integrated signal predictions of the Fonte, logistic and hard-saturation models.

The quantity should not, however, be interpreted directly as the effective Townsend coefficient.

## 4. Verification against historical digitization

The repository already contained a historical 13-point extraction of this figure. I compared it against the newly recovered exact vector coordinates.

| Verification | Result |
|---|---:|
| Historical points | 13 |
| Exact source markers recovered | 16 |
| Historical points matched within tolerance | 12 |
| Maximum matched field discrepancy | 0.0863 kV/cm |
| Maximum matched ordinate discrepancy | 0.0372 mm⁻¹ |

The historical extraction is preserved, but it will not be counted as independent evidence.

## 5. GitHub publication

**Commit:** [`3419053`](https://github.com/csoneira/rpc-avalanche-physics/commit/341905374c9315e7ac9c213bb5121f974019d2e8)

All 16 files added or updated were verified remotely. The publication includes the numerical CSV, raw vector coordinates, source PNG, validation overlay, historical comparison, extraction manifest and reproducible Python script.

[Original PDF](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/original_paper.pdf) · [GitHub overlay](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/validation/figure_7_overlay.png) · [Reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/scripts/reproduce_figure_7.py) · [Phase 19 report](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE19.md)

## 6. Cumulative database status

| Indicator | Previous | Current |
|---|---:|---:|
| Numerical representation rows | 12,025 | **12,041** |
| Graphical records | 67 | **68** |
| Original-source PNG crops | 34 | **35** |
| Validation overlays | 35 | **36** |
| Graphical records with visual comparisons | 55 | **56** |
| Visual-validation coverage | 82.1% | **82.4%** |

## 7. Next digitization priorities

| Priority | Figure | Observable |
|---:|---|---|
| 1 | Lippmann & Riegler (2003), Fig. 5b | Maximum electric field during avalanche evolution |
| 2 | Lippmann & Riegler (2003), Fig. 4b | Space-charge-limited charge spectrum |
| 3 | Lippmann & Riegler (2003), Fig. 2 | Spatial charge and field evolution |
| 4 | Lippmann & Riegler (2003), Fig. 3 | Multiple primary clusters and avalanche merging |

The original PDF for all four targets is already accessible within GitHub, making further vector extraction possible without depending on external PDF retrieval.

**Limitations:** The PNG previews use the original PDF vector instructions with a documented Helvetica font substitution. The geometry is unchanged. The standalone reproduction script has not been executed against the complete PDF in the Python environment, although the original form extraction, rendering, marker recovery and remote calibration checks were performed successfully.

No other branch was modified by this investigation, no Codex involvement occurred, and all datasets remain provisional.

---

RPC Avalanche Physics | Phase 19 | Verified HEAD `3419053`

2026-12-16 08:03:10 UTC

| **lets keep going.** |
| :--- |

# Phase 20: complete avalanche trajectories and charge spectra

I have continued digitizing the original vector graphics of Lippmann & Riegler (2003), recovering **3,417 graphical vertices and histogram intervals** across three panels.

## 1. Figures 5(a) and 5(b): avalanche population and maximum electric field

The complete vector trajectories are now archived, replacing the earlier sparse representation of Figure 5(a).

| Observable | Previous extraction | Complete extraction |
|---|---:|---:|
| Electron population, \(N_e(t)\) | 112 | 2,062 |
| Maximum electric field, \(E_{\max}(t)\) | 0 | 1,151 |
| **Total** | **112** | **3,213** |

The simulation considers a 0.3 mm gas gap, an 85/5/10 mixture of R134a/isobutane/SF₆ and avalanches initiated by a single cathode electron. Both panels describe the same four simulated avalanche histories. ([GSI](https://web-docs.gsi.de/~lippmann/files/paper/TNS-00029-2002.pdf))

**Visual evidence:** [Original Figure 5](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/figures/figure_5_source_form.pdf) · [Digitization overlay](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/validation/figure_5_source_overlay.pdf)

### Maximum electron population

| Applied voltage (kV) | Nominal field (kV/cm) | Maximum electron population | Time of maximum (a.u.) |
|---:|---:|---:|---:|
| 2.8 | 93.33 | \(2.379\times10^7\) | 388.50 |
| 3.0 | 100.00 | \(3.982\times10^7\) | 366.48 |
| 3.2 | 106.67 | \(6.053\times10^7\) | 350.41 |
| 3.4 | 113.33 | \(8.980\times10^7\) | 335.38 |

### Maximum electric field

| Applied voltage (kV) | \(E_0\) (kV/mm) | \(E_{\max}\) (kV/mm) | \(E_{\max}/E_0\) |
|---:|---:|---:|---:|
| 2.8 | 9.333 | 24.048 | 2.577 |
| 3.0 | 10.000 | 31.399 | 3.140 |
| 3.2 | 10.667 | 39.425 | 3.696 |
| 3.4 | 11.333 | 48.257 | 4.258 |

[Complete population CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/digitized/figure_5a_full.csv) · [Complete electric-field CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/digitized/figure_5b_full.csv)

## 2. Implications for avalanche saturation models

These trajectories provide a direct benchmark for investigating whether the saturation parameter \(N_s\) should depend on the applied field.

Between 2.8 and 3.4 kV:

\[
\frac{E_{0,2}}{E_{0,1}}=1.2143,
\]

whereas

\[
\frac{N_{\max,2}}{N_{\max,1}}=3.7744.
\]

Thus, a 21.4% increase in nominal field corresponds to a 277.4% increase in the maximum electron population across these four simulated histories.

This motivates testing formulations of the type

\[
\frac{\mathrm dN}{\mathrm dz}
=
\alpha_0(E)N
f\left(\frac{N}{N_s(E)};b\right).
\]

However, \(N_{\max}\) is not necessarily equivalent to \(N_s\). The observed maximum also depends on electron attachment, stochastic multiplication, avalanche position and collection at the anode.

The recovered histories are therefore useful for testing field-dependent saturation models, but four individual realizations are insufficient to establish a universal \(N_s(E)\) relationship.

## 3. Figure 4(b): space-charge-limited charge spectrum

I also extracted the complete visible histogram staircase from the original PDF vector objects.

| Parameter | Value |
|---|---|
| Gap thickness | 0.3 mm |
| Applied voltage | 3 kV |
| Nominal electric field | 100 kV/cm |
| Pressure | 1013 mbar |
| Temperature | 296.15 K |
| Space charge | Enabled |
| Published mean total signal charge | 1.95 pC |
| Extracted graphical intervals | 204 |

The source reports a simulated mean of 1.95 pC with space charge, compared with \(8.7\times10^7\) pC without it. ([GSI](https://web-docs.gsi.de/~lippmann/files/paper/TNS-00029-2002.pdf))

**Visual evidence:** [Original Figure 4(b)](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/figures/figure_4b_source_form.pdf) · [Digitization overlay](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/validation/figure_4b_source_overlay.pdf)

[Complete histogram CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/digitized/figure_4b_intervals.csv)

### Numerical consistency check

| Quantity | Value |
|---|---:|
| Author-reported mean | 1.950 pC |
| Width-weighted graphical mean | 2.266 pC |
| Relative discrepancy | +16.19% |

The discrepancy remains unresolved. Both values have been preserved separately, without forcing a normalization or modifying the extracted distribution.

The 204 graphical intervals should not automatically be interpreted as 204 original histogram bins.

## 4. Repository verification

Two commits were published:

| Commit | Description |
|---|---|
| [`ee24482`](https://github.com/csoneira/rpc-avalanche-physics/commit/ee2448204f84ba63043cac2918df9202953ccad3) | Complete vector extraction and source overlays |
| [`e65dd6b`](https://github.com/csoneira/rpc-avalanche-physics/commit/e65dd6b0aaf4ad7398bc22906e182657044f7140) | Remote verification and histogram consistency analysis |

All 3,213 trajectory vertices passed the remote calibration checks, with a maximum relative numerical residual of \(4.84\times10^{-12}\). The original PDF form and resource objects were verified as identical in all four published source and overlay PDFs.

[Phase 20 report](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE20.md) · [Extraction manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase20_manifest.json) · [Reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase20.mjs)

## 5. Cumulative database status

| Indicator | Previous | Current |
|---|---:|---:|
| Numerical representation rows | 12,041 | **15,346** |
| Additional derived rows | 45 | 45 |
| Graphical records | 68 | **70** |
| Records with original-source PNG comparisons | 56 | 56 |
| PNG visual-validation coverage | 82.4% | 80.0% |

The cumulative numerical archive has increased by approximately **27.4%** in this phase.

The PNG coverage decreases because the new panels currently have original-vector PDF overlays rather than PNG comparisons.

## 6. Next digitization priorities

| Priority | Source | Objective |
|---:|---|---|
| 1 | Lippmann & Riegler (2003), Fig. 3 | Six spatial snapshots of electron, ion and electric-field distributions |
| 2 | Lippmann & Riegler (2003), Fig. 4(a) | Unsuppressed avalanche charge spectrum |
| 3 | Lippmann & Riegler (2003), Fig. 6 | Cross-validation between logarithmic and linear representations |
| 4 | Existing source PDFs | Complete PNG validation overlays |
| 5 | Lopes et al. (2012) | Experimental gas-mixture dependence |

Figure 3 is particularly valuable because its six spatial snapshots can provide another benchmark connecting the avalanche physics and electroquasistatic simulation projects.

**Limitations:** The original-vector PDF overlays retain their embedded fonts and geometry, but raster rendering and independent visual inspection remain pending. The standalone reproduction wrapper has not been separately executed. No fitting or scientific acceptance has been performed.

All changes remain exclusively on `research/literature-benchmarks`, with no Codex involvement.

---

RPC Avalanche Physics | Phase 20 | Verified HEAD `e65dd6b`

| **continue** |
| :--- |

# Phase 21: spatial avalanche evolution and unsuppressed charge spectra

I have continued digitizing Lippmann & Riegler (2003), recovering **5,391 additional numerical representation rows** directly from the original PDF vector objects.

## 1. Figure 3: spatial avalanche evolution

Six snapshots of the simulated avalanche have been extracted, including the spatial distribution of charge carriers and the electric field across the gas gap.

| Simulation parameter | Value |
|---|---:|
| Gas gap | 0.3 mm |
| Applied voltage | 3 kV |
| Nominal electric field | 100 kV/cm |
| Pressure | 1013 mbar |
| Temperature | 296.15 K |
| Spatial discretization | 500 steps |
| Spatial step length | 0.6 µm |
| Recovered vector paths | 19 |
| Electric-field vertices | 2,260 |
| Charge-carrier vertices | 3,051 |
| **Total extracted vertices** | **5,311** |

**Visual comparison:** [Original Figure 3](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/figures/figure_3_source_form.pdf) · [Digitization overlay](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/validation/figure_3_source_overlay.pdf)

### 1.1. Complete spatial datasets

| Time (ns) | Extracted vertices | Numerical dataset |
|---:|---:|---|
| 0.34 | 380 | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/digitized/figure_3a_profiles.csv) |
| 0.61 | 894 | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/digitized/figure_3b_profiles.csv) |
| 0.91 | 1,032 | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/digitized/figure_3c_profiles.csv) |
| 0.98 | 1,052 | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/digitized/figure_3d_profiles.csv) |
| 1.04 | 1,081 | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/digitized/figure_3e_profiles.csv) |
| 1.58 | 872 | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/digitized/figure_3f_profiles.csv) |

Each numerical dataset preserves the original vector coordinates, source-object offsets, calibrated physical coordinates and disconnected subpaths.

### 1.2. Electric-field evolution

| Time (ns) | \(E_{\min}\) (kV/mm) | \(E_{\max}\) (kV/mm) | \(E_{\min}/E_0\) | \(E_{\max}/E_0\) |
|---:|---:|---:|---:|---:|
| 0.34 | 9.975 | 10.019 | 0.997 | 1.002 |
| 0.61 | 7.195 | 11.138 | 0.719 | 1.114 |
| 0.91 | 4.539 | 25.905 | 0.454 | 2.590 |
| 0.98 | 4.700 | 16.342 | 0.470 | 1.634 |
| 1.04 | 2.231 | 17.479 | 0.223 | 1.748 |
| 1.58 | 1.767 | 21.620 | 0.177 | 2.162 |

The strongest local field enhancement among the six snapshots occurs at 0.91 ns, whereas the strongest suppression occurs at the final snapshot.

## 2. Relevance to population-dependent Townsend models

The extracted spatial profiles reinforce the need to distinguish the local effective Townsend coefficient,

\[
\alpha_{\mathrm{eff}}(z,t)
=
\alpha_{\mathrm{ion}}\bigl(E(z,t)\bigr)
-
\eta\bigl(E(z,t)\bigr),
\]

from the effective coefficient used in a reduced-order avalanche evolution equation.

A physically motivated candidate for such a reduced coefficient is the electron-density-weighted average:

\[
\boxed{
\overline{\alpha}_{\mathrm{eff}}(t)
=
\frac{
\displaystyle\int_0^d
n_e(z,t)\alpha_{\mathrm{eff}}(z,t)\,\mathrm dz
}{
\displaystyle\int_0^d n_e(z,t)\,\mathrm dz
}
}
\]

This spatial averaging alone does not generally determine the population growth rate: field-dependent drift velocity and electron collection must also be considered.

The newly digitized profiles provide a basis for evaluating whether the phenomenological relation

\[
\overline{\alpha}_{\mathrm{eff}}
\approx
\frac{\alpha_0}{1+(N/N_s)^b}
\]

can approximate the microscopic evolution.

That comparison has not yet been performed. The carrier-trace identities require further visual verification, and the corresponding gas-transport coefficients must be recovered consistently.

## 3. Figure 4(a): avalanche charge spectrum without space charge

The unsuppressed charge spectrum has also been digitized, completing the comparison with Figure 4(b) from Phase 20.

| Quantity | Without space charge | With space charge |
|---|---:|---:|
| Published mean charge (pC) | \(8.7\times10^7\) | 1.95 |
| Graphically reconstructed mean (pC) | \(8.324\times10^7\) | 2.266 |
| Relative discrepancy | −4.32% | +16.19% |
| Extracted graphical intervals | 80 | 204 |

The ratio of the published mean charges is

\[
\frac{\langle Q\rangle_{\mathrm{unsuppressed}}}
{\langle Q\rangle_{\mathrm{space\,charge}}}
\simeq 4.46\times10^7.
\]

These results illustrate the enormous effect of space-charge saturation in the numerical model. The unsuppressed charge values are hypothetical simulation predictions, not physically measured RPC charges.

The graphical mean discrepancies are retained without normalization or artificial correction.

**Published artifacts:** [Numerical CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/digitized/figure_4a_intervals.csv) · [Original figure](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/figures/figure_4a_source_form.pdf) · [Digitization overlay](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/validation/figure_4a_source_overlay.pdf)

## 4. GitHub publication and verification

**Commit:** [`6d66ab9`](https://github.com/csoneira/rpc-avalanche-physics/commit/6d66ab901e53b10876d307b21f4715addd1528ab)

| Verification | Result |
|---|---|
| Files added or updated | 20 |
| Spatial-profile vertices verified remotely | 5,311/5,311 |
| Histogram intervals verified remotely | 80/80 |
| Maximum relative calibration residual | \(4.88\times10^{-12}\) |
| Original-form PDF comparisons | 2 pairs |
| Original embedded PDF objects preserved | Verified |
| Catalogue and publication index updated | Yes |
| Other branches modified | None |
| Codex involvement | None |

[Phase 21 report](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE21.md) · [Extraction manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase21_manifest.json) · [Reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase21.mjs)

## 5. Cumulative database status

| Indicator | Previous | Current |
|---|---:|---:|
| Numerical representation rows | 15,346 | **20,737** |
| Additional derived rows | 45 | 45 |
| Graphical records | 70 | **77** |
| Graphical records with PNG comparisons | 56 | 56 |
| PNG visual-validation coverage | 80.0% | 72.7% |

The numerical archive has increased by **35.1%** during this phase.

## 6. Next priorities

| Priority | Task |
|---:|---|
| 1 | Complete carrier-species identification for Figure 3 |
| 2 | Digitize the corresponding field-dependent ionization and attachment coefficients |
| 3 | Cross-validate Figures 6(a) and 6(b) |
| 4 | Recover additional original PDFs already archived in the repository |
| 5 | Complete pending PNG validation comparisons |
| 6 | Resume Lopes et al. experimental charge-spectrum extraction |

**Limitations:** Some carrier traces contain graphical baseline displacements or disconnected subpaths. Their original coordinates have been preserved without clipping, extrapolation or interpolation. Species assignments remain provisional, and missing traces have not been interpreted as zero populations. The original-vector PDF overlays were verified structurally, but raster rendering and independent visual inspection remain pending. The standalone reproduction wrapper has not been separately executed.

No model fitting or scientific acceptance has been performed.

---

RPC Avalanche Physics | Phase 21 | Verified HEAD `6d66ab9`

| **continue, please** |
| :--- |

# Phase 22: cross-validation of the total and induced charge digitization

I have recovered the linear representation of Lippmann & Riegler (2003), Figure 6(b), directly from the archived original PDF and compared it with the previously digitized logarithmic representation, Figure 6(a).

This comparison is important because the two panels show the same simulation results using different ordinate scales. Agreement between their independently extracted graphical coordinates provides a useful check of digitization accuracy.

## 1. Numerical extraction results

| Quantity | Result |
|---|---:|
| Total-charge markers recovered from Figure 6(b) | 16 |
| Signal-charge markers recovered from Figure 6(b) | 17 |
| Matched markers between panels | 33 |
| Markers resolved above the linear-axis baseline | 25 |
| Resolved markers consistent within coordinate allowances | **25/25** |
| Markers unresolved near the baseline | 8 |
| Markers outside the displayed linear range | 1 |
| Maximum relative discrepancy among resolved markers | **1.208%** |

The highest total-charge point, approximately 7.706 pC at 116.66 kV/cm, exceeds the displayed 6 pC range of the linear panel. Its absence is therefore consistent with the graphical limits.

The logarithmic representation remains essential for recovering the low-charge regime, where the linear representation cannot resolve small avalanche charges.

## 2. Validation of the previous logarithmic extraction

I also recovered all 34 original markers from Figure 6(a), independently of the earlier coordinate transformation.

The maximum relative discrepancy between the previous and newly recovered logarithmic charge values is only **0.00687%**. The previously archived numerical dataset therefore remains unchanged.

### Comparison at selected electric fields

| Field (kV/cm) | Total charge, log panel (pC) | Total charge, linear panel (pC) | Signal charge, log panel (pC) | Signal charge, linear panel (pC) |
|---:|---:|---:|---:|---:|
| 73.33 | 0.07012 | 0.06927 | 0.00200 | Unresolved |
| 79.98 | 0.60742 | 0.60968 | 0.04486 | 0.04503 |
| 90.00 | 1.77116 | 1.77018 | 0.25563 | 0.25289 |
| 99.99 | 3.06708 | 3.05890 | 0.60178 | 0.59928 |
| 110.01 | 4.57625 | 4.57967 | 1.10192 | 1.09812 |
| 113.32 | 5.16474 | 5.16860 | 1.26704 | 1.26443 |

The declared linear ordinate coordinate allowance is approximately ±0.020 pC. Consequently, the logarithmic dataset is preferable for fitting avalanche models across the complete electric-field range.

## 3. Published numerical and graphical artifacts

| Artifact | Repository link |
|---|---|
| Original linear figure | [Source PDF](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/figures/figure_6b_source_form.pdf) |
| Source-aligned overlay | [Overlay PDF](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/validation/figure_6b_source_overlay.pdf) |
| Combined numerical visualization | [Comparison SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/validation/figure_6ab_crosscheck.svg) |
| Linear marker dataset | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/digitized/figure_6b.csv) |
| Point-by-point comparison | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/validation/figure_6ab_crosscheck.csv) |
| Independent coordinate audit of Figure 6(a) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2003/validation/figure_6a_original_form_audit.csv) |
| Reproducible extraction | [Script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase22.mjs) |

## 4. GitHub verification

**Commit:** [`2d68eec`](https://github.com/csoneira/rpc-avalanche-physics/commit/2d68eec9bc44f2c0e0627a39883081dca957f97e)

| Verification | Result |
|---|---|
| Files added or updated | 14 |
| Linear markers verified remotely | 33/33 |
| Logarithmic markers audited | 34/34 |
| Maximum absolute numerical calibration residual | \(4.96\times10^{-10}\) |
| Original PDF resource objects preserved | Verified |
| Previous logarithmic dataset preserved | Yes |
| Worklog and publication index updated | Yes |
| Changes outside `experimental_data/` | None |
| Codex involvement | None |

All changes were restricted to `research/literature-benchmarks`. The `develop` branch advanced independently during this investigation; I did not modify it.

[Phase 22 report](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE22.md) · [Extraction manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase22_manifest.json)

## 5. Cumulative database status

| Indicator | Previous | Current |
|---|---:|---:|
| Numerical representation rows | 20,737 | **20,770** |
| Additional Phase 17 derived rows | 45 | 45 |
| Graphical records | 77 | **78** |
| Records with PNG comparisons | 56 | 56 |
| PNG validation coverage | 72.7% | 71.8% |

The 33 additional markers are duplicate graphical representations of previously recovered simulation results, not independent scientific observations.

## 6. Remaining priorities

The principal quantitative figures of the Lippmann & Riegler (2003) manuscript have now been substantially digitized. The next priority should shift towards complementary literature rather than further duplication of this publication.

| Priority | Investigation |
|---:|---|
| 1 | Recover field-dependent Townsend and attachment coefficients for the 85/5/10 gas mixture |
| 2 | Resolve carrier-species identification in the spatial profiles |
| 3 | Identify additional experimental charge-versus-field datasets |
| 4 | Complete the 22 outstanding PNG comparisons |
| 5 | Recover the original Lopes et al. (2012) spectra |

**Limitations:** The original-form PDF comparisons have been structurally verified, but raster rendering and independent visual inspection remain pending. The extraction function was executed successfully online; its standalone Node.js wrapper has not been separately tested. I prioritized the cross-scale audit in this phase rather than assigning unverified carrier identities.

No model fitting or scientific acceptance has been performed.

---

RPC Avalanche Physics | Phase 22 | Verified HEAD `2d68eec`

| **we keep going; once we finished all, we will validate** |
| :--- |

# Phase 23: expanded avalanche histories and gas-transport parameters

I have adopted an **extraction-first strategy** for the remaining investigation. Comprehensive graphical validation, scientific acceptance and model fitting will be deferred until the literature collection is complete. Source coordinates, calibration parameters, provenance and reproducibility scripts will continue to be preserved.

This phase adds **1,701 numerical representation rows**, including new experimental transport measurements.

## 1. Lippmann & Riegler (2004): complete Figure 18

I recovered two additional copies of the 2004 publication from the repository's conversation archive. The publisher PDF contains the original vector trajectories, allowing the previous sparse digitization to be substantially expanded.

| Panel | Observable | Previous points | Complete extraction |
|---|---|---:|---:|
| 18(a) | Electron population, logarithmic | 52 | 724 |
| 18(b) | Electron population, linear | 31 | 386 |
| 18(c) | Induced current | 30 | 383 |
| 18(d) | Induced charge | 26 | 329 |
| **Total** | | **139** | **1,822** |

### Simulation configuration

| Parameter | Value |
|---|---:|
| Gas gap | 0.3 mm |
| Applied voltage | 2.8 kV |
| Nominal electric field | 93.33 kV/cm |
| R134a | 85% |
| Isobutane | 5% |
| SF₆ | 10% |
| Temperature | 296.15 K |
| Pressure | 1013 mbar |
| Initial electron population | 1 |

### Extracted avalanche characteristics

| Observable | 1.5D simulation | 2D simulation |
|---|---:|---:|
| Maximum electron population | \(2.215\times10^7\) | \(6.501\times10^7\) |
| Time of maximum population | 1.130 ns | 1.115 ns |
| Maximum induced current | 0.950 mA | 2.034 mA |
| Final induced charge | 0.2724 pC | 0.5149 pC |

The two dimensional models represent different stochastic avalanche realizations. Their differences must therefore not be attributed exclusively to the dimensionality of the simulation.

**Numerical datasets:** [Logarithmic population](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_18a_full.csv) · [Linear population](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_18b_full.csv) · [Induced current](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_18c_full.csv) · [Induced charge](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_18d_full.csv)

## 2. Lippmann (2003): gas-transport coefficients

I recovered Tables 4.1, 4.2 and 4.3 from the dissertation, providing five detector configurations with consistent geometry, gas-transport parameters and analytical predictions.

### Townsend and attachment coefficients

The first two coefficients are directly transcribed. The nominal field and effective Townsend coefficient are calculated as

\[
E_0=\frac{V}{d},
\qquad
\alpha_{\mathrm{eff}}=\alpha-\eta.
\]

| Gas mixture | Gap (mm) | Voltage (kV) | Field (kV/cm) | \(\alpha\) (mm⁻¹) | \(\eta\) (mm⁻¹) | \(\alpha_{\mathrm{eff}}\) (mm⁻¹) |
|---|---:|---:|---:|---:|---:|---:|
| 85/5/10 | 0.3 | 3.0 | 100 | 123 | 10.5 | 112.5 |
| 85/5/10 | 0.1 | 1.6 | 160 | 278 | 5.5 | 272.5 |
| 85/5/10 | 0.2 | 2.1 | 105 | 135 | 10 | 125 |
| Pure isobutane | 0.3 | 2.8 | 93.33 | 87 | 0 | 87 |
| 96.7/3/0.3 | 2.0 | 10.0 | 50 | 13.3 | 3.5 | 9.8 |

These are numerical gas-transport inputs reported by the author, not experimental measurements. ([GSI](https://web-docs.gsi.de/~lippmann/files/Dissertation.pdf))

### Analytical expectations without space charge

| Gas mixture | Gap (mm) | Efficiency (%) | Time resolution (ps) | Mean total charge (pC) | Mean induced charge (pC) |
|---|---:|---:|---:|---:|---:|
| 85/5/10 | 0.3 | 76 | 54 | \(1.8\times10^7\) | \(1.9\times10^5\) |
| 85/5/10 | 0.1 | 31 | 16 | \(1.1\times10^4\) | 64 |
| 85/5/10 | 0.2 | 48 | 47 | \(2.6\times10^3\) | 27 |
| Pure isobutane | 0.3 | 74 | 117 | \(7.6\times10^3\) | 110 |
| 96.7/3/0.3 | 2.0 | 90 | 950 | 200 | 6 |

These provide useful reference predictions for the unsuppressed Townsend model. They are explicitly separated from measured charges and space-charge simulations in the database. ([GSI](https://web-docs.gsi.de/~lippmann/files/Dissertation.pdf))

**Datasets:** [Detector geometry and primary ionization](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/table_4_1.csv) · [Transport coefficients](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/table_4_2.csv) · [Analytical predictions](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_2003_thesis/digitized/table_4_3.csv)

## 3. New experimental benchmark: Naumann et al. (2014)

**Precision measurement of timing RPC gas mixtures with laser-beam induced electrons**, JINST 9 C10009.

This publication is particularly relevant because it experimentally investigates the same 85/5/10 gas mixture used in the Lippmann simulations, at 100 kV/cm in a 0.3 mm gap.

| Observable | Electrode | Experimental result |
|---|---|---:|
| Electron drift velocity | Not specified for the reported example | \(202\pm18\ \mathrm{\mu m/ns}\) |
| Effective Townsend coefficient | Float glass | \(25.4\pm1.1\ \mathrm{mm}^{-1}\) |
| Effective Townsend coefficient | Si₃N₄/SiC ceramics | \(20.7\pm1.1\ \mathrm{mm}^{-1}\) |

The authors report a corresponding MAGBOLTZ prediction of approximately \(110\ \mathrm{mm}^{-1}\). ([inspirehep.net](https://inspirehep.net/files/f12ffc98245079d6b684b9e778532248))

### Relevance to the saturation investigation

| Source | Effective Townsend coefficient (mm⁻¹) |
|---|---:|
| Lippmann transport input | 112.5 |
| MAGBOLTZ comparison reported by Naumann | 110 |
| Naumann, glass electrodes | 25.4 |
| Naumann, ceramic electrodes | 20.7 |

This is a particularly important experimental discrepancy to investigate during the eventual scientific validation.

However, Naumann's effective Townsend coefficients are obtained from induced-charge growth versus drift distance. They should not automatically be identified with the microscopic, unsuppressed gas-transport coefficient \(\alpha-\eta\).

The discrepancy has been documented without attempting to explain or fit it at this stage.

[Experimental CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/timing_rpc_gas_2014/digitized/sections_3_1_3_2_printed_measurements.csv) · [Original publication](https://doi.org/10.1088/1748-0221/9/10/C10009)

## 4. Cumulative extraction status

| Indicator | Phase 22 | Phase 23 |
|---|---:|---:|
| Numerical representation rows | 20,770 | **22,471** |
| Additional derived rows | 45 | 45 |
| Graphical records | 78 | 78 |
| Existing PNG comparisons | 56 | 56 |
| Scientifically accepted datasets | 0 | 0 |

All 19 changed files have been published and the numerical CSVs verified remotely.

**Commit:** [`750d40a`](https://github.com/csoneira/rpc-avalanche-physics/commit/750d40a366452d80519b5f737bad76b9022b95d8)

[Phase 23 report](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE23.md) · [Extraction manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase23_manifest.json) · [Reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase23.mjs)

## 5. Next extraction priorities

| Priority | Source | Target |
|---:|---|---|
| 1 | Lippmann & Riegler (2004) | Remaining quantitative figures in the recovered 23-page PDF |
| 2 | Lippmann dissertation, Fig. 2.8 | Continuous \(\alpha(E)\) and \(\eta(E)\) curves |
| 3 | Lippmann dissertation, Fig. 2.4 | Electron drift velocity versus field |
| 4 | Naumann et al. (2014) | Laser-induced charge growth and timing measurements |
| 5 | Fonte & Peskov (2002) | Fast versus total charge |
| 6 | Lopes et al. (2012) | Experimental charge spectra |
| 7 | Proto, Rigoletti and ECOgas publications | Remaining experimental distributions |

**Limitations:** The dissertation and Naumann figure screenshots remain inaccessible, so their newly archived numerical values are direct text transcriptions. New visual overlays have been deferred in accordance with the extraction-first strategy. The standalone reproduction wrapper has not been separately executed, although the extraction function ran successfully against the archived source bytes.

All changes remain restricted to `research/literature-benchmarks`. No Codex involvement, fitting or comprehensive validation has occurred.

---

RPC Avalanche Physics | Phase 23 | Verified HEAD `750d40a`

| **next step?** |
| :--- |

The next step is **Phase 24: systematic extraction of the remaining quantitative figures from Lippmann & Riegler (2004)**.

The complete 23-page publisher PDF is now accessible through GitHub, so we can proceed without the previous source-access limitations for this publication.

## Proposed extraction sequence

| Phase | Target | Scientific objective |
|---|---|---|
| 24 | Lippmann & Riegler (2004) | Remaining charge spectra, charge-versus-field curves and avalanche evolution |
| 25 | Lippmann dissertation, Chapter 2 | Continuous ionization, attachment, drift velocity and diffusion coefficients |
| 26 | Naumann et al. (2014) | Experimental effective Townsend coefficients and laser-induced charge growth |
| 27 | Fonte & Peskov (2002) | Fast-to-total charge relationship and multigap charge spectra |
| 28 | Lopes et al. (2012) | Experimental gas-mixture dependence and charge spectra |
| 29 | Proto, Rigoletti and ECOgas | Experimental charge distributions and alternative gas mixtures |
| 30 | Remaining literature | Complete outstanding extraction targets and search for missing experimental benchmarks |

The phase numbering is indicative; the actual extraction workload will determine how many phases are necessary.

## Overall workflow

1. **Extraction:** Complete all accessible numerical datasets, retaining source coordinates and provenance.
2. **Consolidation:** Standardize units, gas compositions, operating conditions, charge definitions and dataset classifications.
3. **Validation:** Produce and inspect original-source overlays, verify calibrations, resolve discrepancies and eliminate duplicated scientific evidence.
4. **Model comparison:** Evaluate hard-saturation, logistic, Fonte and generalized saturation models.
5. **Parameter inference:** Determine \(N_s\), \(b\), their uncertainties and their dependence on electric field, gas composition and gap thickness.
6. **Predictive validation:** Test the fitted models against independent experimental datasets excluded from parameter estimation.

We are still in stage 1, with **22,471 numerical representation rows** collected.

I recommend completing the 2004 publication next, then prioritizing experimental data over additional microscopic simulation trajectories. The experimental datasets will ultimately be the most important for establishing whether the saturation models have genuine predictive capability.

| **so please lets go** |
| :--- |

# Phase 24: continuous gas-transport curves

The 2004 Lippmann–Riegler publication contains a particularly valuable set of figures that complements the previously recovered avalanche and charge datasets.

| Figure | Physical quantity | Source method |
|---|---|---|
| 3(a) | Ionization and attachment coefficients for 96.7/3/0.3 gas | IMONTE |
| 3(b) | Ionization and attachment coefficients for 85/5/10 gas; pure isobutane comparison | IMONTE |
| 4(a) | Electron drift velocity for five gas mixtures, with experimental comparisons | MAGBOLTZ and measurements |
| 4(b) | Longitudinal and transverse diffusion for timing-RPC gas and pure isobutane | MAGBOLTZ |

The published curves correspond to \(T=296.15\ \mathrm{K}\) and \(p=1013\ \mathrm{mbar}\). These are important inputs for separating the underlying gas multiplication law from the additional population-dependent suppression due to space charge.

The original graphical paths and printed legends are accessible through the archived PDF. I am retaining the simulation and experimental series as separate evidence classes. ([ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0168900203026421))

## 1. Extraction results

All 16 selected transport curves have been digitized, together with 11 experimental markers reproduced in the publication.

| Figure | Curves | Numerical rows |
|---|---:|---:|
| 3(a): Trigger RPC Townsend coefficients | 3 | 29 |
| 3(b): Timing RPC Townsend coefficients | 4 | 55 |
| 4(a): Electron drift velocity | 5 | 229 |
| 4(a): Experimental drift velocity | — | 11 |
| 4(b): Diffusion coefficients | 4 | 124 |
| **Total** | **16** | **448** |

## 2. Transport parameters now available

For the subsequent implementation of

\[
\frac{\mathrm dN}{\mathrm dz}
=
N\alpha_{\mathrm{eff}}(E,N),
\]

we now have graphical representations of the following field-dependent functions:

\[
\alpha_{\mathrm{ion}}(E),\qquad
\eta(E),\qquad
\alpha_{\mathrm{eff}}(E),
\]

\[
v_d(E),\qquad D_L(E),\qquad D_T(E).
\]

These will allow us to constrain the underlying gas-transport parameters separately from the saturation parameters \(N_s\) and \(b\).

### Extracted gas compositions

| Gas mixture | Ionization | Attachment | Drift | Diffusion |
|---|---|---|---|---|
| 96.7/3/0.3 | Yes | Yes | Yes | — |
| 85/5/10 | Yes | Yes | Yes | Yes |
| Pure isobutane | Yes | — | Yes | Yes |
| 90/10 | — | — | Yes | — |
| 97/3 | — | — | Experimental | — |
| 96.9/3/0.1 | — | — | Experimental | — |

An additional drift-velocity curve with unresolved mixture identification has been preserved separately.

## 3. Published datasets

| Dataset | Repository file |
|---|---|
| Trigger RPC Townsend coefficients | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_3a_transport.csv) |
| Timing RPC Townsend coefficients | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_3b_transport.csv) |
| Simulated drift velocities | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_4a_transport.csv) |
| Experimental drift velocities | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_4a_experimental_markers.csv) |
| Longitudinal and transverse diffusion | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_4b_transport.csv) |
| Reproducible extraction script | [JavaScript](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase24.mjs) |
| Extraction metadata | [JSON](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase24_manifest.json) |

## 4. Cumulative database status

| Indicator | Phase 23 | Phase 24 |
|---|---:|---:|
| Numerical representation rows | 22,471 | **22,919** |
| Additional derived rows | 45 | 45 |
| Graphical records | 78 | **82** |
| Existing PNG comparisons | 56 | 56 |
| Scientifically accepted datasets | 0 | 0 |

**Commit:** [`6b116f9`](https://github.com/csoneira/rpc-avalanche-physics/commit/6b116f9c5658111a73d1abb904f5ad6438dc2b46)

All 14 changed files have been published, and the 448 extracted numerical rows have been verified remotely.

## 5. Next extraction priorities

The subsequent phase will concentrate on the remaining charge spectra, charge correlations and avalanche-size distributions from the 2004 publication, before moving to additional experimental papers.

**Pending validation issues:** The drift and diffusion axis typography requires verification before canonical unit conversion. Some mixture assignments remain provisional. Possible duplication with the dissertation will be resolved during consolidation. The extraction function executed successfully, although the standalone reproduction wrapper has not been separately tested.

As agreed, comprehensive validation and fitting remain deferred until the extraction campaign is complete.

---

RPC Avalanche Physics | Phase 24 | Verified HEAD `6b116f9`

| **go** |
| :--- |

# Phase 25: charge–time and leading-cluster correlations

I have extracted **6,389 additional numerical rows** from Figures 15, 16 and 17 of Lippmann & Riegler (2004), recovering the individual vector markers directly from the archived PDF.

This substantially expands the database beyond mean charges and charge spectra, introducing joint distributions of avalanche observables.

## 1. Extracted datasets

| Figure | Observable | Extracted markers |
|---|---|---:|
| 15 | Charge versus threshold-crossing time | 1,395 |
| 16 | Leading-cluster position versus total signal charge | 2,006 |
| 17 | Charge–time correlation, single electron at random position | 1,228 |
| 17 | Charge–time correlation, single electron at cathode | 1,760 |
| **Total** | | **6,389** |

## 2. Figure 15: intrinsic charge–time correlation

Simulation configuration:

| Parameter | Value |
|---|---:|
| Gas gap | 0.3 mm |
| Applied voltage | 2.8 kV |
| Nominal electric field | 93.33 kV/cm |
| Detection threshold | 10 fC |
| Extracted charge range | 0.391–11.867 pC |
| Extracted threshold-crossing time | 0.519–0.993 ns |

This dataset will be useful for investigating whether the avalanche saturation model can simultaneously reproduce charge distributions and intrinsic timing correlations.

**Source ambiguity:** The horizontal axis identifies total signal charge, whereas the caption and accompanying text describe induced charge. Both descriptions have been preserved. This discrepancy must be resolved during validation.

[Download numerical CSV from GitHub](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_15_scatter.csv)

## 3. Figure 16: leading-cluster position and avalanche charge

The extracted distribution relates

\[
Q_{\mathrm{tot}}
\quad\text{to}\quad
z_{\mathrm{leading}}.
\]

| Quantity | Result |
|---|---:|
| Extracted markers | 2,006 |
| Position range | Approximately 0–100 spatial steps |
| Total signal charge range | 0.024–10.706 pC |

This constitutes an important benchmark for population-dependent Townsend models because the available multiplication distance depends on the initial ionization position.

For a reduced-order model, the relevant evolution can be written as

\[
\frac{\mathrm dN}{\mathrm dz}
=
N\alpha_0(E)
f\left(\frac{N}{N_s};b\right),
\qquad
N(z_0)=N_0.
\]

The final population then depends jointly on the initial position \(z_0\), initial population \(N_0\), multiplication coefficient and saturation law.

The original position coordinates have been retained in spatial-step units, without assuming a conversion to millimetres.

[Numerical CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_16_scatter.csv)

## 4. Figure 17: single-electron avalanche correlations

Two different initial conditions have been recovered.

| Quantity | Random initial position | Cathode initial position |
|---|---:|---:|
| Initial electrons | 1 | 1 |
| Extracted markers | 1,228 | 1,760 |
| Minimum plotted charge (pC) | 0.257 | 0.819 |
| Maximum plotted charge (pC) | 2.377 | 2.213 |
| Minimum plotted time (ns) | 0.635 | 0.786 |
| Maximum plotted time (ns) | 1.272 | 1.330 |

These distributions are particularly relevant for separating stochastic avalanche multiplication from fluctuations associated with primary ionization.

They provide complementary benchmarks for models with

\[
N_0=1,\qquad z_0=0,
\]

and models with

\[
N_0=1,\qquad z_0\sim p(z).
\]

The actual probability distribution \(p(z)\) must be confirmed from the simulation methodology before imposing a particular functional form.

[Numerical CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_17_scatter.csv)

## 5. Cumulative extraction progress

| Indicator | Phase 24 | Phase 25 |
|---|---:|---:|
| Numerical representation rows | 22,919 | **29,308** |
| Additional derived rows | 45 | 45 |
| Graphical records | 82 | **85** |
| Existing PNG comparisons | 56 | 56 |
| Scientifically accepted datasets | 0 | 0 |

The numerical archive has expanded by **27.88%** in this phase.

## 6. Repository publication

**Commit:** [`52925cc`](https://github.com/csoneira/rpc-avalanche-physics/commit/52925cc409c4c1ffeaf6cb01934574e76d1d4db5)

All 12 changed files were committed successfully. The three numerical datasets, containing all 6,389 extracted rows, were verified remotely.

- [Phase 25 report](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE25.md)
- [Extraction manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase25_manifest.json)
- [Reproducible extraction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase25.mjs)

## 7. Next extraction targets

| Priority | Figure | Observable |
|---:|---|---|
| 1 | 6 | Numerical convergence versus spatial discretization |
| 2 | 8 | Trigger RPC induced-charge spectra |
| 3 | 10 | Timing RPC simulated and experimental charge spectra |
| 4 | 11 | Mean total and induced charge versus electric field |
| 5 | 19–24 | Microscopic electron density, ion density and electric-field distributions |

**Limitations:** The extracted scatter plots contain 5,195 distinct within-series coordinate pairs and 1,194 repeated-coordinate rows. Their multiplicity has been preserved, but they cannot yet be identified as independent simulation events. Figure 15 has an unresolved charge-definition discrepancy, Figure 16 requires final calibration review, and some Figure 17 operating conditions remain unconfirmed. The standalone reproduction wrapper has not been separately tested.

Comprehensive graphical validation, duplicate-evidence reconciliation and model fitting remain deferred as agreed.

---

RPC Avalanche Physics | Phase 25 | Verified HEAD `52925cc`

| **lets continue** |
| :--- |

# Phase 26: numerical convergence and charge-spectrum extraction

The catalogue review established that several remaining figures in Lippmann & Riegler (2004) correspond to datasets already digitized from the 2003 dissertation. I have therefore separated new scientific benchmarks from alternate graphical representations of existing evidence.

## 1. Figure 6: convergence with spatial discretization

The original figure contains 20 numerical points describing the dependence of mean total signal charge and induced charge on the number of spatial simulation steps.

The operating conditions are a 0.3 mm timing-RPC gas gap and an applied voltage of 2.7 kV, corresponding to 90 kV/cm.

| Spatial steps | Step length (µm) | Mean total charge (pC) | Mean induced charge (pC) |
|---:|---:|---:|---:|
| 100 | 3.000 | 2.0660 | 0.08041 |
| 200 | 1.500 | 1.9226 | 0.07175 |
| 300 | 1.000 | 1.8603 | 0.06707 |
| 400 | 0.750 | 1.8644 | 0.06603 |
| 500 | 0.600 | 1.8696 | 0.06534 |
| 600 | 0.500 | 1.8530 | 0.06412 |
| 700 | 0.429 | 1.8592 | 0.06378 |
| 800 | 0.375 | 1.8644 | 0.06378 |
| 900 | 0.333 | 1.8551 | 0.06308 |
| 1,000 | 0.300 | 1.8603 | 0.06291 |

Relative to the 1,000-step result, the 100-step simulation produces approximately **11.1% more total charge and 27.8% more induced charge**.

The induced charge is consequently more sensitive to spatial discretization in this particular simulation. This is a useful benchmark for the eventual numerical convergence study of our own avalanche models, although the 1,000-step result is a reference value rather than a demonstrated continuum limit.

## 2. Figure 8: Trigger RPC induced-charge spectra

I recovered all 120 horizontal histogram intervals from the archived publication.

| Applied voltage (kV) | Published mean induced charge (pC) | Extracted intervals |
|---:|---:|---:|
| 9.50 | 0.46 | 11 |
| 9.75 | 1.17 | 44 |
| 10.00 | 2.25 | 65 |
| **Total** | | **120** |

The published mean charges consider events above a threshold of 100 fC.

These spectra have a counterpart in Figure 6.13 of the dissertation. They are therefore archived as alternate-source evidence without increasing the primary dataset count.

[Extracted spectrum CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_8_alternate_intervals.csv)

## 3. Figure 11: charge versus electric field

All 90 graphical markers have been recovered, covering three gas-gap thicknesses.

| Gap thickness (mm) | Total-charge markers | Induced-charge markers |
|---:|---:|---:|
| 0.1 | 13 | 13 |
| 0.2 | 15 | 15 |
| 0.3 | 17 | 17 |
| **Total** | **45** | **45** |

These datasets are central to investigating the possible dependence

\[
N_s=N_s(E,d),
\qquad
b=b(E,d),
\]

where \(E\) is the applied field and \(d\) is the gas-gap thickness.

However, their dissertation counterparts, Figures 6.15 and 6.16, are already archived. The additional 90 markers will serve as alternate-source evidence during validation rather than independent observations during parameter inference.

[Total-charge CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_11a_alternate_markers.csv) · [Induced-charge CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_11b_alternate_markers.csv)

## 4. Potential duplicate evidence identified

| Publication figure | Dissertation counterpart | Treatment |
|---|---|---|
| 8 | 6.13 | Alternate extraction |
| 10(a) | 6.8(a) | Existing dataset retained |
| 10(b) | 6.8(b) | Existing dataset retained |
| 11(a) | 6.15 | Alternate extraction |
| 11(b) | 6.16 | Alternate extraction |

Exact numerical equivalence remains to be established during consolidation.

## 5. Cumulative extraction status

| Indicator | Phase 25 | Phase 26 |
|---|---:|---:|
| Primary numerical representation rows | 29,308 | **29,328** |
| Additional alternate-source rows from this phase | 0 | 210 |
| Additional Phase 17 derived rows | 45 | 45 |
| Graphical records | 85 | **89** |
| Existing PNG comparisons | 56 | 56 |
| Scientifically accepted datasets | 0 | 0 |

## 6. Repository publication

**Commit:** [`41f3d15`](https://github.com/csoneira/rpc-avalanche-physics/commit/41f3d154edb0958da57f8a7345206b987f2e8beb)

All 13 changed files and 230 extracted numerical rows have been verified remotely.

[Convergence dataset](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_6_convergence.csv) · [Phase 26 report](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE26.md) · [Manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase26_manifest.json) · [Reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase26.mjs)

## 7. Next extraction priorities

The principal remaining targets in the 2004 publication are:

| Figure | Physical observable |
|---|---|
| 13 | Complete stochastic avalanche signal trajectories |
| 19–20 | Two-dimensional electron density |
| 21 | Net ion density |
| 22 | Space-charge electric-field magnitude |
| 23 | Local effective Townsend coefficient |
| 24 | Radial space-charge electric-field component |

Figure 23 is particularly relevant to establishing the microscopic limitations of population-dependent Townsend models.

**Pending issues:** The histogram voltage assignments remain provisional, special negative-axis entries require interpretation, and the standalone reproduction wrapper has not been separately tested. Comprehensive validation and model fitting remain deferred.

---

RPC Avalanche Physics | Phase 26 | Verified HEAD `41f3d15`

| **continue, you are doing a marvelous work** |
| :--- |

# Phase 27: complete stochastic avalanche trajectories

I have extracted **3,760 additional numerical representation rows** from Figure 13 of Lippmann & Riegler (2004), together with 62 derived threshold-crossing diagnostics.

This phase is particularly relevant to the investigation of stochastic multiplication and the transition towards space-charge-limited avalanche growth.

## 1. Complete induced-charge evolution

Figure 13 contains ten simulated avalanches initialized by one electron at the same position in the gas gap.

| Panel | Representation | Trajectories | Extracted vertices |
|---|---|---:|---:|
| 13(a) | Original time evolution | 10 | 2,661 |
| 13(b) | Time-shifted evolution, aligned at 20 fC | 10 | 1,099 |
| **Total** | | **20 paths** | **3,760** |

Both panels represent the same ten stochastic avalanches.

The full logarithmic representation covers induced charges from approximately \(10^{-9}\) to \(10^{-1}\) pC, spanning eight orders of magnitude.

**Datasets:** [Original time evolution](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_13a_full.csv) · [Threshold-aligned evolution](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_13b_full.csv)

## 2. Threshold-crossing times

I have additionally extracted crossing times at four charge thresholds:

\[
Q_{\mathrm{th}}\in\{10,20,40,80\}\ \mathrm{fC}.
\]

The crossing times are calculated by interpolation between connected original vector vertices in logarithmic charge coordinates, without extrapolation.

### Results at 20 fC

| Statistic | Original trajectories | Aligned trajectories |
|---|---:|---:|
| Minimum crossing time | 652.44 ps | 597.54 ps |
| Maximum crossing time | 795.31 ps | 599.93 ps |
| Full crossing-time range | 142.88 ps | 2.38 ps |
| Number of crossings | 10 | 10 |

The small residual spread after alignment is a graphical extraction result, not a physical estimate of intrinsic time resolution.

[Original threshold crossings](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/derived/figure_13a_threshold_crossings.csv) · [Aligned threshold crossings](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/derived/figure_13b_threshold_crossings.csv)

## 3. Relevance to our Townsend models

The extracted trajectories will allow us to investigate whether the stochastic avalanche evolution can be decomposed approximately into an early stochastic regime and a subsequent, more reproducible growth regime.

This distinction is important when comparing candidate multiplication laws:

| Model | Effective multiplication coefficient |
|---|---|
| Unsuppressed Townsend | \(\alpha_0\) |
| Hard saturation | \(\alpha_0\mathbf{1}_{N<N_s}\) |
| Logistic saturation | \(\alpha_0(1-N/N_s)\) |
| Rational saturation | \(\displaystyle\frac{\alpha_0}{1+N/N_s}\) |
| Generalized rational saturation | \(\displaystyle\frac{\alpha_0}{1+(N/N_s)^b}\) |

Beyond reproducing the final charge distribution, these models should eventually be assessed against the evolution of induced charge and the local logarithmic signal growth rate,

\[
f_Q(t)=\frac{\mathrm d\ln Q_{\mathrm{ind}}(t)}{\mathrm dt}.
\]

This observable must be distinguished from the electron population growth rate. Their equivalence requires additional physical assumptions.

No model fitting has been performed.

## 4. Microscopic spatial distributions

I have located and indexed the source vector geometry for all remaining spatial-distribution figures in the 2004 publication.

| Figure | Physical observable | Time snapshots |
|---|---|---:|
| 19 | Electron density | 6 |
| 20 | Electron density, planar representation | 2 |
| 21 | Net ion density | 6 |
| 22 | Space-charge electric-field magnitude | 4 |
| 23 | Local effective Townsend coefficient | 6 |
| 24 | Radial space-charge electric-field component | 4 |
| **Total** | | **28** |

Most of these figures are projected three-dimensional wireframes. Recovering physically meaningful numerical values will require inversion of the graphical projection, determination of the spatial grid and calibration of the vertical axes.

It would be scientifically incorrect to interpret the original PDF coordinates directly as physical coordinates or field values.

Furthermore, Figures 22 and 24 explicitly set the displayed field to zero at grid points without electrons. These are **masked values, not necessarily physically vanishing electric fields**.

[Spatial extraction inventory](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/surface_extraction_inventory.json)

## 5. Cumulative extraction progress

| Indicator | Phase 26 | Phase 27 |
|---|---:|---:|
| Primary numerical representation rows | 29,328 | **33,088** |
| Separate alternate-source rows | 210 | 210 |
| Additional derived rows | 45 | 107 |
| Graphical records | 89 | **91** |
| Existing PNG comparisons | 56 | 56 |
| Scientifically accepted datasets | 0 | 0 |

## 6. Repository publication

**Commit:** [`92db86f`](https://github.com/csoneira/rpc-avalanche-physics/commit/92db86ff537b11019de5f14094a323e5c1c9c1c1)

All 14 changed files were published successfully. The four newly generated CSV files, containing 3,822 numerical and derived rows, were verified remotely.

[Phase 27 report](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE27.md) · [Extraction manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase27_manifest.json) · [Reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase27.mjs)

## 7. Next priorities

| Priority | Investigation |
|---:|---|
| 1 | Extract the planar electron-density representation in Figure 20 |
| 2 | Develop a projection-inversion method for the microscopic wireframes |
| 3 | Recover local effective Townsend distributions from Figure 23 |
| 4 | Complete the remaining experimental publications |
| 5 | Consolidate the complete extraction archive |

**Limitations:** The three-dimensional physical grids have not yet been recovered. Correspondence between individual trajectories across Figure 13(a,b) has not been assumed from plotting order. The standalone reproduction wrapper remains untested separately, although the extraction function executed successfully against the archived source.

Comprehensive validation remains deferred as agreed. All changes were restricted to the literature-benchmarks research branch.

---

RPC Avalanche Physics | Phase 27 | Verified HEAD `92db86f`
