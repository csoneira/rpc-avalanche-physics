# Phase 34: Figure 24 radial space-charge field wireframe inversion

Source: [archived Lippmann & Riegler (2004) PDF](../CONVERSATION/files/249-2004_article_space_charge_effects_in_resistive_plate_chambers.pdf), Git blob 3a32b466335bd698dd766f990eee4a40e5eab0aa, printed p.74, page object 115, decoded content object 117. Numerical simulation. Source caption and axis Er [kV/cm] identify the radial component. Four printed time/population labels retained as metadata, not new independent observations.

| Panel | Time ns | Population | Raw segments | Retained nodes | Secondary nodes | Unresolved | Plotted Er range kV/cm | Field coordinate allowance kV/cm |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| a | 0.81 | 3045683 | 1539 | 758 | 1 | 142 | -10.585 to 14.760 | 0.232 |
| b | 1 | 22731823 | 1466 | 714 | 5 | 186 | -27.153 to 43.567 | 0.685 |
| c | 1.1 | 46929166 | 1412 | 702 | 0 | 198 | -12.839 to 57.846 | 0.917 |
| d | 1.57 | 12128 | 1691 | 854 | 0 | 46 | -3.762 to 12.998 | 0.206 |

## Calibration and checks

Adapt Phase 33 graph inversion using per-panel axes. The signed r tick labels -0.01 to +0.01 cm occur at interior tick endpoints. Fit radial values against the projected r box direction by least squares. The fitted full box spans approximately -0.120 to +0.120 mm. z spans 0 to 0.3 mm. Inferred 30x30 cell-centred plotting lattice; not native solver nodes. Source major field ticks signed, units kV/cm; conversion to MV/m divides by ten. Infer field from projected vertical displacement relative to the zero plane. Retain only stable assignments across edge tolerances 0.08/0.09/0.10 pt and at least two distinct solid neighbors; require cycle consistency and unique component placement; reject conflicting grid indices. Dashed segments preserved separately, never used to assign full mesh edges. Initialize dash state from the preceding source graphics instructions.

Maximum retained x residual 0.05765 pt; maximum radial calibration residual 0.00015 mm; maximum field tick-fit residual 0.03576 pt; maximum axis anchor residual 0.06425 pt. Coordinate allowance 0.5 pt scaled per field axis, not statistical uncertainty. No hidden node fill.

## Mirror-pair check

For recovered mirrored lattice indices (i,j) and (29-i,j), compute signed sum Er(i,j)+Er(29-i,j). The axes are nearly centered; this is a plotting-index symmetry diagnostic, not independent evidence of exact physical symmetry. The allowance for the sum is twice the panel coordinate allowance. A pair is nonbaseline if either absolute field value exceeds one allowance. This test is performed after inversion; no symmetry constraint or missing-side imputation used.

| Panel | Mirror pairs | Nonbaseline pairs | All pairs within allowance | Maximum absolute sum kV/cm | Nonbaseline RMS sum kV/cm |
|---|---:|---:|---:|---:|---:|
| a | 339 | 15 | 339 | 0.0571 | 0.0180 |
| b | 307 | 27 | 307 | 0.1544 | 0.0751 |
| c | 305 | 9 | 305 | 0.1954 | 0.0741 |
| d | 419 | 15 | 419 | 0.0543 | 0.0294 |

All recovered pairs agree within the coordinate allowance, but only 66 of 1370 pairs are nonbaseline by the declared criterion. Asymmetric recovered extrema reflect incomplete sampling and must not be interpreted as a symmetry violation. The caption sets the plotted field to zero at electron-empty locations. No physical occupancy mask is recovered; near-zero field not a physical field measurement at empty nodes. Signed r is a mirrored cross-section, not negative cylindrical radius.

The 0.81 and 1.0 ns panels of Fig.22 have populations 2889257 and 21542574, whereas Fig.24 has 3045683 and 22731823. Therefore even matching time labels do not establish matched avalanche histories. Do not combine these fields into a vector magnitude or match to Fig.23 as if identical snapshots. No new population rows or fit.

## Artifacts

- [24a nodes](lippmann_riegler_2004/digitized/figure_24a_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_24a_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_24a_provisional_grid.svg)
- [24b nodes](lippmann_riegler_2004/digitized/figure_24b_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_24b_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_24b_provisional_grid.svg)
- [24c nodes](lippmann_riegler_2004/digitized/figure_24c_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_24c_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_24c_provisional_grid.svg)
- [24d nodes](lippmann_riegler_2004/digitized/figure_24d_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_24d_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_24d_provisional_grid.svg)

[Manifest](phase34_manifest.json) · [Reproduction script](scripts/reproduce_phase34.mjs). Original PDF verified via blob identity; online extraction executed, standalone Node wrapper not separately run. SVG is not a source PNG or independent review. Previous experimental source-image blockers remain; not retried in this phase.

3028 new primary representation rows and 6108 raw projected segments excluded from primary count. Cumulative 44422 primary, 210 alternate and 113 derived rows; 107 graphical records, 56 existing PNG comparisons; zero accepted datasets. Next: Fig.19 electron density, Fig.21 net ionic density, experimental sources when accessible. No change outside experimental_data.
