# Phase 45: completion of Fonte–Peskov Figure 6

The previously locally extracted four panels have now been published together with their source crops, raw geometry, calibrated CSVs, graphical comparisons and reproduction scripts. Source: LIP/00-04, arXiv:physics/0103057v1, printed p.12, exact PDF SHA-256 `5bfdf1c874ad36f14ea69f9ff60d313e1b32fd3647c55b16c83ef70e840f3f13`. No repeated counts for Phase 44 panels.

| Panel | Gap mm | Distinct positions | Vector paths | Phase |
|---|---:|---:|---:|---:|
| Methane | 0.1 | 183 | 887 | 44 |
| Isobutane | 0.1 | 449 | 956 | 45 |
| Standard RPC mixture | 0.1 | 387 | 973 | 44 |
| Methane | 0.3 | 243 | 935 | 45 |
| Isobutane | 0.3 | 439 | 958 | 45 |
| Standard RPC mixture | 0.3 | 572 | 972 | 45 |
| Total | | 2273 | 5681 | |

## Verification

The four numerical CSVs and four unthresholded 72 dpi grayscale source crops match their original local Git blob hashes exactly. The standalone Node.js comparison and CSV-regeneration implementation was run locally with Node 22.16.0 and all four CSVs matched byte for byte. All four SVGs were rendered using CairoSVG 2.8.2 and visually inspected. Their committed Git blob hashes match the locally rendered SVGs exactly. The repository reproduction wrapper uses the tested function and assertions; the final wrapper prints results rather than replacing the historical verification JSON. The Python PDF extraction script is the locally executed version with input/output paths parameterized; the parameterized wrapper was not separately executed. Visual inspection is by the same extraction session, not independent review. Source crops may include clipped titles or fragments of neighboring labels; no graphical points are outside the crop. Original full PDF not committed. 

The original source PNG is embedded losslessly in each three-panel SVG; separate PNG crops are also published. The middle panel and overlay are generated from the final CSV rather than the raw coordinates; marker multiplicities remain in CSV, not encoded as independent event counts. Observed axis-tick residuals are covered by panel-specific allowances. No zero clipping or negative-coordinate reinterpretation, no inferred primary-ionization populations, no absolute fast-charge calibration, no fitting.

| Panel | x tick residual pt | y tick residual pt | Graphical allowance pt | Maximum round-trip pt |
|---|---:|---:|---:|---:|
| isobutane01 | 0.180 | 0.312 | 0.43 | 4.680e-8 |
| isobutane03 | 0.240 | 0.160 | 0.40 | 9.200e-9 |
| standard03 | 0.400 | 0.330 | 0.52 | 2.730e-8 |
| methane03 | 0.280 | 0.060 | 0.40 | 1.780e-8 |

## Artifacts

- Isobutane, 0.1 mm: [CSV](fonte_peskov_2002/digitized/figure_6_isobutane01.csv), [source PNG](fonte_peskov_2002/figures/figure_6_isobutane01_source.png), [comparison SVG](fonte_peskov_2002/figures/figure_6_isobutane01_comparison.svg).
- Methane, 0.3 mm: [CSV](fonte_peskov_2002/digitized/figure_6_methane03.csv), [source PNG](fonte_peskov_2002/figures/figure_6_methane03_source.png), [comparison SVG](fonte_peskov_2002/figures/figure_6_methane03_comparison.svg).
- Isobutane, 0.3 mm: [CSV](fonte_peskov_2002/digitized/figure_6_isobutane03.csv), [source PNG](fonte_peskov_2002/figures/figure_6_isobutane03_source.png), [comparison SVG](fonte_peskov_2002/figures/figure_6_isobutane03_comparison.svg).
- Standard RPC mixture, 0.3 mm: [CSV](fonte_peskov_2002/digitized/figure_6_standard03.csv), [source PNG](fonte_peskov_2002/figures/figure_6_standard03_source.png), [comparison SVG](fonte_peskov_2002/figures/figure_6_standard03_comparison.svg).

[Consolidated six-panel inventory](fonte_peskov_2002/figure_6_inventory.json), [packed geometry](fonte_peskov_2002/raw/figure_6_phase45_packed_geometry.json), [calibration](fonte_peskov_2002/figure_6_phase45_calibration.json), [checks](fonte_peskov_2002/figure_6_phase45_checks.json), [PDF extraction script](scripts/extract_fonte_peskov_fig6_phase45.py), [CSV regeneration and comparison script](scripts/reproduce_fonte_peskov_fig6_phase45.mjs).

Phase 45 publishes the four remaining Fonte–Peskov Figure 6 panels: 1703 distinct coordinate rows representing 3821 vector marker paths. All four original PNG crops and final-CSV three-panel SVGs match locally verified Git hashes. All six panels now extracted (2273 distinct positions, 5681 paths). Cumulative 56146 primary, 210 alternate, 125 derived, 129 graphical records, 56 PNG comparisons, ten additional SVG comparisons, zero scientifically accepted.

Next: retrospective independent graphical validation, Fonte–Peskov Figure 2 and independent experimental prompt/total charge spectra and correlations (Lopes 2012, Proto 2022). Preserve distinction between unique plotted coordinates, vector marker multiplicities and independent events.
