# Phase 27: complete stochastic avalanche signal trajectories

Source: [archived re-rendered 2004 PDF](../CONVERSATION/files/249-2004_article_space_charge_effects_in_resistive_plate_chambers.pdf), Git blob 3a32b466335bd698dd766f990eee4a40e5eab0aa; page 10 (printed 63), content object 69. Figure 13: ten individual simulated timing RPC avalanches started from one electron at the same position; (a) unshifted, (b) shifted to match at 20 fC per caption. Exact operating voltage, gas and initial position value not inferred from caption alone.

| Panel | Paths | Native vertices | Threshold crossing diagnostics |
|---|---:|---:|---:|
| 13a | 10 | 2661 | 28 |
| 13b | 10 | 1099 | 34 |
| Total | 20 | 3760 | 62 |

Full original polyline vertices, path offsets, subpaths, calibration and graphical coordinate allowances retained. Adjacent repeated coordinates (9 and 10) retained. No extrapolation. Diagnostics interpolate only connected segments in plotted log10(charge) at 10,20,40,80 fC; absent threshold crossings remain absent. At 20 fC all ten paths in 13a cross from 0.652435 to 0.795313 ns; in 13b from 0.597542 to 0.599925 ns. Shifted residual spread is graphical, not a physical time-resolution estimate. Both panels show the same ten events; no event matching by path order imposed. Existing thesis Fig.6.3a/b derived crossings are correlated evidence; full trajectories are new representation rows, not independent events.

[13a CSV](lippmann_riegler_2004/digitized/figure_13a_full.csv) · [13b CSV](lippmann_riegler_2004/digitized/figure_13b_full.csv) · [13a threshold diagnostics](lippmann_riegler_2004/derived/figure_13a_threshold_crossings.csv) · [13b threshold diagnostics](lippmann_riegler_2004/derived/figure_13b_threshold_crossings.csv).

## Spatial extraction inventory

Figures 19–24 source pages and captions located. 28 panels in total. Figure 20 appears planar and is the next candidate. Other surfaces are projected wireframes; recover projection, axis scales, grid topology and hidden-line conventions before assigning physical values. Electron/ion density axes use arbitrary units in figures 19/21. Figures 22/24 explicitly mask the field where electrons are absent; Fig.23 similarly restricts the coefficient to positions with electrons. Do not equate masked zeros with physical zero field. Prior Fig.23 population labels not counted again. [Inventory](lippmann_riegler_2004/surface_extraction_inventory.json).

Cumulative primary representation rows 33088 (+3760); 210 Phase26 alternate rows and 45 prior Phase17 derived rows remain separate, 62 new threshold diagnostic rows excluded from primary count. 91 graphical records, 56 existing PNG comparisons. No raster comparison, independent review or fitting; standalone reproduction wrapper not separately executed. Extraction function ran online from archived source bytes. Next: Fig.20 planar density contours; assess projected spatial meshes, then prioritize new experimental publications.

[Manifest](phase27_manifest.json) · [Script](scripts/reproduce_phase27.mjs).
