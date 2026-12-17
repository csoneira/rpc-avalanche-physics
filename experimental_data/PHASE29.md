# Phase 29: partial inversion of Figure 23 effective Townsend wireframes

Source: [archived Lippmann & Riegler (2004) PDF](../CONVERSATION/files/249-2004_article_space_charge_effects_in_resistive_plate_chambers.pdf), Git blob 3a32b466335bd698dd766f990eee4a40e5eab0aa, printed p.73, object 111. Figure 23 is a numerical effective Townsend coefficient representation at six time/population labels already archived in Phase 06. No new population observations counted. Signed radial and longitudinal axes are both in cm in source, converted to mm; coefficient axis in cm^-1, converted to mm^-1.

| Panel | Time ns | Population | Raw projected segments | Recovered plotting nodes | Disconnected nodes retained | Unresolved of 900 | Recovered coefficient range cm^-1 | Negative nodes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| a | 0.95 | 19690147 | 1501 | 710 | 31 | 190 | -30.3 to 2241.6 | 3 |
| b | 1 | 30202750 | 1522 | 716 | 22 | 184 | 12.6 to 2843.8 | 0 |
| c | 1.1 | 60820147 | 1521 | 706 | 107 | 194 | -1287.5 to 1768.8 | 22 |
| d | 1.24 | 23044640 | 1539 | 687 | 0 | 213 | -1504.7 to 2448.9 | 47 |
| e | 1.31 | 1858747 | 1595 | 762 | 0 | 138 | -5956.8 to 1317.3 | 56 |
| f | 1.62 | 15649 | 1686 | 825 | 43 | 75 | -1862.7 to 947.8 | 39 |

## Method and essential integrity checks

Use affine projection with per-panel calibrated r,z,q axes, q vertical. The two recurrent full-edge horizontal displacements agree with 30 cell-centred steps spanning r=-0.01 to +0.01 cm and z=0 to 0.03 cm. Build a graph from solid segments whose horizontal displacement matches one mesh direction. Relative lattice indices follow from signed edge direction; check cycles. Main connected component spans 30 by 30 lattice indices for each panel and tolerance (0.08, 0.09, 0.10 pt), fixing absolute translation. Disconnected components must have exactly one translation compatible with all of their projected points, axis limits, and 0.10 pt horizontal allowance; components spanning only one direction or fewer than three nodes are not assigned. Retain only assignments identical across all three edge tolerances, at least two distinct solid neighbors, and coordinate/axis checks. Exclude all duplicate-grid-cell conflicts. Infer q from vertical residual relative to calibrated zero plane, not directly from page y. All axis ticks crosschecked against raw axis vertices, q major ticks least-squares fitted. Source coordinates and stream offsets retained. Raw dashed/solid segments archived separately and excluded from cumulative primary count. The 30x30 lattice is inferred plotting geometry, not original simulation grid.

Maximum retained x residual 0.0523 pt, maximum coefficient tick-fit residual 0.0354 pt. These are geometric checks, not independent validation. All main graph cycles consistent. Coefficient allowance 0.5 pt scaled per panel, not statistical uncertainty. Disconnected placement and missing node selections remain provisional. No interpolation or extrapolation.

## Physical limitations

Recovered exterior plateau approximately 944.3–947.1 cm^-1. Mark baseline-like nodes using panel exterior median and coefficient coordinate allowance. This is not a physical occupancy mask; electron occupancy unknown for every node. The publication describes coefficient at positions with electrons, so baseline-like/unknown occupancy cannot be used to calculate electron-weighted multiplication. Negative extrema described in original text (also dissertation Fig.7.9) may be missing in occluded portions. Recovered min/max refer only to retained graphical nodes. Figure 23 does not establish a population-only law for local coefficient; no fitting or acceptance.

## Artifacts

- [23a plotting nodes](lippmann_riegler_2004/digitized/figure_23a_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_23a_projected_segments.csv), [vector reconstruction and recovered grid](lippmann_riegler_2004/validation/figure_23a_provisional_grid.svg)
- [23b plotting nodes](lippmann_riegler_2004/digitized/figure_23b_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_23b_projected_segments.csv), [vector reconstruction and recovered grid](lippmann_riegler_2004/validation/figure_23b_provisional_grid.svg)
- [23c plotting nodes](lippmann_riegler_2004/digitized/figure_23c_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_23c_projected_segments.csv), [vector reconstruction and recovered grid](lippmann_riegler_2004/validation/figure_23c_provisional_grid.svg)
- [23d plotting nodes](lippmann_riegler_2004/digitized/figure_23d_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_23d_projected_segments.csv), [vector reconstruction and recovered grid](lippmann_riegler_2004/validation/figure_23d_provisional_grid.svg)
- [23e plotting nodes](lippmann_riegler_2004/digitized/figure_23e_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_23e_projected_segments.csv), [vector reconstruction and recovered grid](lippmann_riegler_2004/validation/figure_23e_provisional_grid.svg)
- [23f plotting nodes](lippmann_riegler_2004/digitized/figure_23f_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_23f_projected_segments.csv), [vector reconstruction and recovered grid](lippmann_riegler_2004/validation/figure_23f_provisional_grid.svg)

[Manifest](phase29_manifest.json) · [Reproduction script](scripts/reproduce_phase29.mjs). Run extraction from archived source with Node.js. Online extraction function executed; standalone wrapper not separately executed. New primary rows 4406, raw projected segments 9364 (separate, not double counted), cumulative 38399 primary representations, 210 alternate and 107 derived rows. 99 graphical records, 56 existing PNG comparisons; no new source PNG comparisons or scientific acceptance. Next: experimental publications first, then extend lattice inversion to Figures 19, 21, 22 and 24.
