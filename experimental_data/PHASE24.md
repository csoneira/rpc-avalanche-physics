# Phase 24: field-dependent transport curves from Lippmann & Riegler (2004)

Extraction-first campaign. Source: [archived re-rendered 23-page PDF](../CONVERSATION/files/249-2004_article_space_charge_effects_in_resistive_plate_chambers.pdf), Git blob 3a32b466335bd698dd766f990eee4a40e5eab0aa; page 3 (printed 56), content stream 29. This is a distinct source copy from Phase 23. The embedded vector geometry of this archived copy is extracted without interpolation. T=296.15 K, p=1013 mbar. Gas fractions in C2F4H2/i-C4H10/SF6 order; binary mixtures omit SF6.

| Panel | Observable | Curve paths | Vertices |
|---|---|---:|---:|
| 3a | coefficient_mm_inv | 3 | 29 |
| 3b | coefficient_mm_inv | 4 | 55 |
| 4a | drift_velocity_axis_value | 5 | 229 |
| 4b | diffusion_axis_value | 4 | 124 |
| Total | | 16 | 437 |

Figure 3: separate ionization, attachment and effective Townsend curves for trigger and timing mixtures, plus pure isobutane ionization comparison. IMONTE. Figure 4: drift velocity (five paths, one unresolved mixture) and diffusion (longitudinal/transverse for timing mixture and isobutane). MAGBOLTZ. Fig.4a additionally has 11 secondary experimental markers: five filled circles, five open circles from Ref.26 and one filled square from Ref.27. Filled-circle gas assignment is provisional; open circle 97/3 from legend, square 96.9/3/0.1 from caption. Primary references remain pending. No new independent experiment performed.

All rows retain native path/vertex offsets, coordinates, move-to operators, subpath indices, coordinate allowances and plot-box flags. Do not connect disconnected strokes, infer off-plot values as visible data, or treat vertices as independent observations. Fig.4b x-axis is logarithmic. Literal drift label 'mm/ns' and ordinate scale 0–300 retained without conversion; unit typography needs source verification. Diffusion label has font glyph 0001 followed by 'm/cm'; mapping archived in manifest, unit interpretation pending. Do not use either as canonical physical units before review.

[3a](lippmann_riegler_2004/digitized/figure_3a_transport.csv) · [3b](lippmann_riegler_2004/digitized/figure_3b_transport.csv) · [4a simulated](lippmann_riegler_2004/digitized/figure_4a_transport.csv) · [4a experimental markers](lippmann_riegler_2004/digitized/figure_4a_experimental_markers.csv) · [4b](lippmann_riegler_2004/digitized/figure_4b_transport.csv).

448 additional representation rows (437 simulation-curve vertices, 11 secondary experimental markers). Cumulative 22919, plus 45 prior derived rows separately. 82 graphical records, 56 existing PNG comparisons. Overlaps with thesis/earlier printed transport estimates will be resolved during consolidation. No new overlays, raster render, or comprehensive scientific validation. Standalone Node wrapper supplied; extraction function executed against archived bytes. Next: charge spectra and charge correlations in the same paper, and primary experimental publications.

[Manifest](phase24_manifest.json) · [Script](scripts/reproduce_phase24.mjs).
