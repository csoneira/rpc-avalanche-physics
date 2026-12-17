# Phase 35: Figure 19 electron-density wireframe inversion

Source: [archived Lippmann & Riegler (2004) PDF](../CONVERSATION/files/249-2004_article_space_charge_effects_in_resistive_plate_chambers.pdf), Git blob 3a32b466335bd698dd766f990eee4a40e5eab0aa, printed p.69, page object 93, decoded content object 95. Numerical simulation. Caption: 0.3 mm timing gap, standard gas, 2.8 kV, one starting electron at r=z=0. Six printed time/population labels retained as metadata, not new independent observations.

| Panel | Time ns | Population | Axis multiplier | Raw segments | Retained nodes | Unresolved | Plotted density range a.u. | Density coordinate allowance a.u. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| a | 1 | 22083969 | 10000 | 1586 | 773 | 127 | -57.659 to 60591.402 | 464.105 |
| b | 1.05 | 38260973 | 10000 | 1782 | 874 | 26 | -191.771 to 209229.617 | 1599.832 |
| c | 1.19 | 32774968 | 10000 | 1627 | 796 | 104 | -56.589 to 52132.944 | 394.979 |
| d | 1.29 | 8736025 | 10000 | 1669 | 797 | 103 | -214.758 to 185661.586 | 1435.053 |
| e | 1.38 | 1134153 | 100 | 1729 | 808 | 92 | -1.203 to 1487.069 | 11.301 |
| f | 1.52 | 50399 | 1 | 1722 | 855 | 45 | -0.088 to 102.584 | 0.788 |

## Calibration and checks

Adapt Phase 34 graph inversion using per-panel axes. Signed r major ticks -0.01 to +0.01 cm are interior to the plot box. Fitted box approximately -0.120 to +0.120 mm; z spans 0 to 0.3 mm. Inferred 30x30 cell-centred plotting lattice; not native solver nodes. Source vertical axis electron density [a.U.]. Multipliers explicitly printed: 10^4 for a–d, 10^2 for e, unity for f (no multiplier). Both unscaled tick coordinates and multiplied arbitrary density units preserved. Infer density from vertical displacement relative to calibrated zero plane. Retain stable assignments across edge tolerances 0.08/0.09/0.10 pt and at least two distinct solid neighbors; require cycle consistency and unique component placement; reject conflicting grid indices. Dashed segments preserved separately, not used to assign full mesh edges.

Maximum retained x residual 0.05595 pt; maximum radial calibration residual 0.00015 mm; maximum vertical tick-fit residual 0.03256 pt; maximum axis anchor residual 0.06310 pt. Coordinate allowance 0.5 pt scaled per vertical axis, not statistical uncertainty. All negative coordinates are smaller in magnitude than their allowance; preserve as graphical residuals, not physical negative densities. No clipping, no missing-node fill.

## Mirror-pair check

For recovered mirrored lattice indices (i,j) and (29-i,j), compute difference q(i,j)-q(29-i,j) in unscaled tick units, not sum as for radial field. A pair is nonbaseline if either absolute density coordinate exceeds one allowance; summed allowance is twice the panel allowance. Check performed after inversion, without symmetry constraint or missing-side imputation.

| Panel | Mirror pairs | Nonbaseline pairs | All pairs within allowance | Maximum absolute difference (tick units) |
|---|---:|---:|---:|---:|
| a | 330 | 24 | 330 | 0.00760 |
| b | 424 | 63 | 424 | 0.02580 |
| c | 346 | 18 | 346 | 0.00711 |
| d | 352 | 19 | 352 | 0.02619 |
| e | 368 | 24 | 368 | 0.02035 |
| f | 408 | 29 | 408 | 0.13514 |

2228/2228 recovered pairs within allowance, 177 nonbaseline. This is a geometric reflection check dominated by near-zero regions, not independent validation of physical density. Recovered extrema are not necessarily full-grid extrema. Density values in arbitrary units: no physical number density, no evidence of common panel normalization, no volume integral, no normalization to total population, no use as electron weights for Fig.23. Do not equate signed-r mirrored cross-section with two independent cylindrical radii. Time/population differences across figures preclude matching by time alone. No fit.

## Artifacts

- [19a nodes](lippmann_riegler_2004/digitized/figure_19a_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_19a_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_19a_provisional_grid.svg)
- [19b nodes](lippmann_riegler_2004/digitized/figure_19b_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_19b_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_19b_provisional_grid.svg)
- [19c nodes](lippmann_riegler_2004/digitized/figure_19c_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_19c_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_19c_provisional_grid.svg)
- [19d nodes](lippmann_riegler_2004/digitized/figure_19d_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_19d_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_19d_provisional_grid.svg)
- [19e nodes](lippmann_riegler_2004/digitized/figure_19e_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_19e_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_19e_provisional_grid.svg)
- [19f nodes](lippmann_riegler_2004/digitized/figure_19f_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_19f_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_19f_provisional_grid.svg)

[Manifest](phase35_manifest.json) · [Reproduction script](scripts/reproduce_phase35.mjs). Original PDF verified via blob identity; online extraction executed, standalone Node wrapper not separately run. SVG is not a source PNG or independent review. Previous experimental source-image blockers remain; not retried in this phase.

4903 new primary representation rows and 10115 raw projected segments excluded from primary count. Cumulative 49325 primary, 210 alternate and 113 derived rows; 113 graphical records, 56 existing PNG comparisons; zero accepted datasets. Next: Fig.21 net ionic density, experimental sources when accessible. No change outside experimental_data.
