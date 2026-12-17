# Phase 17: source recovery and derived microscopic/cross-gap diagnostics

## Results

No new independent graphical observations. The unique original representation count remains 12016, with 55/67 original graphical records having published PNG comparisons. Two new provisional derived datasets (7 and 38 rows) are deliberately excluded from that count.

- Lippmann thesis Fig. 6.12: validate full profile vertex order, source-path identity, per-panel counts and coordinate transformations against Phase 16 manifest; integrate the visible curves using the trapezoidal rule without extrapolation. Population proxies divide the area under charges/step vs z by nominal step 2 mm / 500 = 0.004 mm. They are **not exact original per-step sums**: PDF simplification, discrete plotting convention, finite precision, missing final ~0.0044 mm, and especially unresolved low-level species at large ordinate ranges limit them. A zero plotted trace is not proof of no particles. The field integral is only over the visible interval, not a full electrode-to-electrode potential difference or independent voltage check. Use visible-span mean and field extrema for descriptive diagnostics, not a fit. The field ordinate ±0.5 PDF point sensitivity is reported separately, not a confidence interval. Extrema overlay is an annotated SVG on the existing compact original PNG; the previously published original/overlay PNG pair remains authoritative. No new native source PNG.
- RCC Fig. 17: 39 total-charge and 38 induced/prompt-charge markers from Phase 02. Match by gap identity and calibrated field within 0.002 kV/cm, yielding 38 pairs; the 0.5 mm total-charge point near 64 kV/cm is unmatched, not interpolated. The ratio of all-event means is NOT the mean event-wise ratio in Fig. 18 (conditioned on induced charge above 20 fC). Bounds propagate only the existing ordinate coordinate bounds with conservative interval division; x error, covariance, statistical and systematic errors not included. Plot is a derived reconstruction, not original-source validation.

## Source recovery and metadata

Lopes, Fonte & Mangiarotti (2012), DOI 10.1016/j.nima.2010.08.073: prior source-confirmed grayscale raster spectra overlap. Public abstract and 2010 conference listing found, but original publisher PDF and conference contribution could not be retrieved in this session. No histogram counts, curve assignments or gas fractions inferred. Retain the earlier source SHA and blocked status. Seek original numerical histograms or a legible alternate conference version.

Lippmann (2003), public PDF https://web-docs.gsi.de/~lippmann/files/Dissertation.pdf: text available, screenshot access failed. Figs. 6.17–6.19 describe correlated charge and timing/leading-cluster distributions. They are candidate targets only; no scatter point extraction or independent graphical review without original figure. Existing archived vectors remain the input for this phase.

RCC publisher HTML https://link.springer.com/article/10.1140/epjc/s10052-026-15576-5, Sections 3 and 7–9.1: Fig. 17 means include all events; 5000 generated events per configuration/voltage, 2/1/0.5 mm gaps, 1.8 mm electrodes, perpendicular tracks, 95.2/4.5/0.3% C2H2F4/isobutane/SF6, 293.15 K, 1013 mbar. Effective Townsend coefficient scaled by 1.43. Independent microscopic avalanches summed per event. Text reports approximate 16 pC total mean, 1.25 pC induced mean, event-wise mean ratio about 15 and simulated efficiency >98% at 2 mm / 10 kV. These contextual values are not new independent samples; event-wise ratio and ratio of means are different observables. Original Fig. 17 image retrieval failed, so the existing visual-evidence gap remains. Do not equate this simulation with measured data.

## Reproduction and limits

Run `node experimental_data/scripts/reproduce_phase17.mjs /tmp/phase17` with Node.js. The script verifies input Git blob hashes, includes trapezoidal quadrature self-tests, and generates the two CSVs and two SVGs. In this online execution, the same analysis function ran against GitHub-fetched inputs; the standalone Node wrapper was not independently executed. SVG browser rendering not verified. All results remain provisional, no fits or accepted datasets. No changes outside experimental_data/.

- [Manifest](phase17_manifest.json)
- [Spatial diagnostic CSV](lippmann_2003_thesis/derived/figure_6_12_spatial_diagnostics.csv)
- [Source-aligned extrema overlay](lippmann_2003_thesis/validation/figure_6_12_field_extrema_overlay.svg)
- [Matched cross-gap charge CSV](rcc_2026/derived/figure_17_matched_charge_means.csv)
- [Derived ratio plot](rcc_2026/validation/figure_17_ratio_of_means.svg)
- [Reproduction script](scripts/reproduce_phase17.mjs)
