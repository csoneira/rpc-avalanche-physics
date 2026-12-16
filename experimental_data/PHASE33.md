# Phase 33: Figure 22 space-charge field wireframe inversion

Source: [archived Lippmann & Riegler (2004) PDF](../CONVERSATION/files/249-2004_article_space_charge_effects_in_resistive_plate_chambers.pdf), Git blob 3a32b466335bd698dd766f990eee4a40e5eab0aa, printed p.72, page object 105, decoded content object 107. Source numerical simulation. Four published time/population labels retained as metadata, not new independent observations.

| Panel | Time ns | Population | Raw segments | Retained nodes | Secondary nodes | Unresolved | Plotted field range kV/cm | Field coordinate allowance kV/cm |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| a | 0.81 | 2889257 | 1632 | 775 | 0 | 125 | -6.021 to 11.733 | 0.285 |
| b | 1 | 21542574 | 1518 | 736 | 22 | 164 | -35.687 to 52.759 | 0.724 |
| c | 1.14 | 51029179 | 1480 | 722 | 93 | 178 | -58.853 to 32.668 | 0.727 |
| d | 1.48 | 252213 | 1662 | 740 | 6 | 160 | -68.536 to 0.414 | 0.557 |

## Calibration and checks

Adapt Phase 29 graph inversion using per-panel axes. The signed r tick labels -0.01 to +0.01 cm occur at interior tick endpoints. Fit radial values against the projected r box direction by least squares. The fitted full box spans approximately -0.120 to +0.120 mm, not -0.100 to +0.100 mm. z spans 0 to 0.3 mm. Inferred 30x30 cell-centred plotting lattice; not native solver nodes. Source major field ticks are signed and units kV/cm; conversion to MV/m divides by ten. Infer field from projected vertical displacement relative to the zero plane. Retain only stable assignments across edge tolerances 0.08/0.09/0.10 pt and at least two distinct solid neighbors; require cycle consistency and unique component placement; reject conflicting grid indices. Dashed segments kept separately, never used to assign full mesh edges.

Maximum retained x residual 0.05392 pt; maximum radial calibration residual 0.00014 mm; maximum field tick-fit residual 0.03543 pt; maximum axis anchor residual 0.06457 pt. Coordinate allowance 0.5 pt scaled per field axis, not statistical uncertainty. No hidden node fill. Geometric checks only.

## Source ambiguities

Figure 22 caption describes absolute value of space-charge field, but printed axes explicitly show negative ticks and inversion recovers negative values. Preserve signed plotted values and avoid assigning a physical magnitude/component/subtraction definition without source clarification. The caption explicitly states a zero plotting mask at points without electrons. A near-zero exterior is not a measured physical zero, and no occupancy is known. Recovered extrema are not necessarily full-grid extrema. No matching Fig.23 density weights or trajectories by time alone; time/population labels differ, no new population rows counted. Fig.22 radial domain also differs from the Phase 29 plotting box. No fitting.

## Artifacts

- [22a nodes](lippmann_riegler_2004/digitized/figure_22a_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_22a_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_22a_provisional_grid.svg)
- [22b nodes](lippmann_riegler_2004/digitized/figure_22b_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_22b_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_22b_provisional_grid.svg)
- [22c nodes](lippmann_riegler_2004/digitized/figure_22c_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_22c_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_22c_provisional_grid.svg)
- [22d nodes](lippmann_riegler_2004/digitized/figure_22d_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_22d_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_22d_provisional_grid.svg)

[Manifest](phase33_manifest.json) · [Reproduction script](scripts/reproduce_phase33.mjs). Original PDF verified via blob identity; online extraction executed, standalone Node wrapper not separately run. SVG is not a source PNG or independent review. Public experimental image retries unsuccessful (Aielli and Naumann screenshot failure; Chiodini PDF unavailable).

2973 new primary representation rows and 6292 raw projected segments excluded from primary count. Cumulative 41394 primary, 210 alternate and 113 derived rows; 103 graphical records, 56 existing PNG comparisons; zero accepted datasets. Next: experimental sources when accessible; Fig.24 radial component, Fig.19 density, Fig.21 ions. No change outside experimental_data.
