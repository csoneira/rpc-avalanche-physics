# Phase 36: Figure 21 net ionic density wireframe inversion

Source: [archived Lippmann & Riegler (2004) PDF](../CONVERSATION/files/249-2004_article_space_charge_effects_in_resistive_plate_chambers.pdf), Git blob 3a32b466335bd698dd766f990eee4a40e5eab0aa, printed p.71, page object 101, decoded content object 103. Numerical simulation. Caption defines ion density as number of positive ions minus number of negative ions, timing RPC at 2.8 kV, one starting electron at r=z=0. Six printed time/population labels retained as metadata, not new independent observations.

| Panel | Time ns | Population | Axis multiplier | Raw segments | Retained nodes | Unresolved | Plotted density range a.u. | Density coordinate allowance a.u. | Positive/negative beyond allowance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| a | 0.71 | 1137675 | 1000 | 1588 | 788 | 112 | -9.578 to 10566.886 | 83.917 | 54/0 |
| b | 0.81 | 4350748 | 1000 | 1511 | 750 | 150 | -22.113 to 20619.601 | 163.516 | 70/0 |
| c | 1.05 | 47999684 | 10000 | 1745 | 875 | 25 | -277.882 to 304912.270 | 2409.680 | 181/0 |
| d | 1.14 | 44775867 | 10000 | 1567 | 738 | 162 | -85.799 to 82021.310 | 653.439 | 158/0 |
| e | 1.24 | 16629278 | 1000 | 1479 | 685 | 215 | -34.175 to 42029.090 | 335.160 | 131/0 |
| f | 1.95 | 1 | 10000 | 1346 | 658 | 242 | -338.069 to 42230.457 | 345.368 | 99/0 |

## Calibration and checks

Adapt Phase 35 graph inversion using per-panel axes. Signed r major ticks -0.01 to +0.01 cm are interior to the plot box. Fitted box approximately -0.120 to +0.120 mm; z spans 0 to 0.3 mm. Inferred 30x30 cell-centred plotting lattice; not native solver nodes. Source vertical axis ion density [a.U.]. Multipliers explicitly printed: 10^3 for a,b,e; 10^4 for c,d,f. Both unscaled tick coordinates and multiplied arbitrary density units preserved. Panel b contains a duplicate printed 10 at y=175.832 pt; the 5 label is drawn later in the source text near y=209.300. Fit ticks 0,5,10,20; excluded tick is consistent with 15 under affine geometry, not an asserted correction to the original. Infer density from vertical displacement relative to calibrated zero plane. Retain stable assignments across edge tolerances 0.08/0.09/0.10 pt and at least two distinct solid neighbors; require cycle consistency and unique component placement; reject conflicting grid indices. Dashed segments preserved separately, not used to assign full mesh edges.

Maximum retained x residual 0.05760 pt; maximum radial calibration residual 0.00015 mm; maximum vertical tick-fit residual 0.03214 pt; maximum axis anchor residual 0.06590 pt. Coordinate allowance 0.5 pt scaled per vertical axis, not statistical uncertainty. Signed net ion density may legitimately be negative, unlike electron density. Retain all signed coordinates; report counts beyond allowance. No clipping, no missing-node fill.

## Mirror-pair check

For recovered mirrored lattice indices (i,j) and (29-i,j), compute difference q(i,j)-q(29-i,j) in unscaled tick units. A pair is nonbaseline if either absolute density coordinate exceeds one allowance; summed allowance is twice the panel allowance. Check performed after inversion, without symmetry constraint or missing-side imputation.

| Panel | Mirror pairs | Nonbaseline pairs | All pairs within allowance | Maximum absolute difference (tick units) |
|---|---:|---:|---:|---:|
| a | 340 | 14 | 340 | 0.01496 |
| b | 304 | 17 | 304 | 0.02848 |
| c | 425 | 82 | 425 | 0.04190 |
| d | 288 | 37 | 288 | 0.01077 |
| e | 260 | 25 | 260 | 0.05845 |
| f | 254 | 18 | 254 | 0.00568 |

1871/1871 recovered pairs within allowance, 193 nonbaseline. This is a geometric reflection check, not independent validation of physical density. Recovered extrema are not necessarily full-grid extrema. Density values in arbitrary units: no physical number density, no evidence of common panel normalization, no volume integral, no normalization to total population, no use as electron weights for Fig.23.

The final panel (1.95 ns, 1 electron) still contains nonzero plotted net ionic density. This supplies direct qualitative evidence of an ionic state variable that persists beyond electron multiplication; not a quantitative fit or rejection of any population-only law. Do not equate signed-r mirrored cross-section with two independent cylindrical radii. Time/population differences across figures preclude matching by time alone. No fit.

## Artifacts

- [21a nodes](lippmann_riegler_2004/digitized/figure_21a_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_21a_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_21a_provisional_grid.svg)
- [21b nodes](lippmann_riegler_2004/digitized/figure_21b_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_21b_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_21b_provisional_grid.svg)
- [21c nodes](lippmann_riegler_2004/digitized/figure_21c_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_21c_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_21c_provisional_grid.svg)
- [21d nodes](lippmann_riegler_2004/digitized/figure_21d_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_21d_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_21d_provisional_grid.svg)
- [21e nodes](lippmann_riegler_2004/digitized/figure_21e_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_21e_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_21e_provisional_grid.svg)
- [21f nodes](lippmann_riegler_2004/digitized/figure_21f_provisional_nodes.csv), [raw projected segments](lippmann_riegler_2004/raw/figure_21f_projected_segments.csv), [vector reconstruction and inferred grid](lippmann_riegler_2004/validation/figure_21f_provisional_grid.svg)

[Manifest](phase36_manifest.json) · [Reproduction script](scripts/reproduce_phase36.mjs). Original PDF verified via blob identity; online extraction executed, standalone Node wrapper not separately run. SVG is not a source PNG or independent review. Previous experimental source-image blockers remain; not retried in this phase.

4494 new primary representation rows and 9236 raw projected segments excluded from primary count. Cumulative 53819 primary, 210 alternate and 113 derived rows; 119 graphical records, 56 existing PNG comparisons; zero accepted datasets. All five spatial wireframe figures 19,21–24 now partially inverted; Fig.20 contour levels unknown. Next: experimental sources when accessible; review extraction corpus and calibration before acceptance. No change outside experimental_data.
