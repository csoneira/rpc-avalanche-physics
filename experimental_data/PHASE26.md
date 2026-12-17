# Phase 26: convergence and alternate charge representations

Source: [archived re-rendered 2004 PDF](../CONVERSATION/files/249-2004_article_space_charge_effects_in_resistive_plate_chambers.pdf), Git blob 3a32b466335bd698dd766f990eee4a40e5eab0aa; pages 5,6,9, contents 45,51,65. Extraction-first policy. Figure 6: 20 original polyline vertices (10 per series) at matching graphical marker positions, 0.3 mm gap at 2.7 kV. Nominal 100–1000 steps in increments of 100; raw calibrated steps also retained. At 100 vs 1000 steps, total charge differs by +11.06%, induced by +27.82%. This is a graphical reference comparison, not a continuum error estimate. Caption reports RMS fluctuations above 200 steps of 2.2% induced and 0.3% total. [Convergence CSV](lippmann_riegler_2004/digitized/figure_6_convergence.csv).

Figure 8: 120 horizontal graphical intervals across three spectra (11,44,65), same count as thesis Fig.6.13. Candidate voltage mapping 9.5/9.75/10 kV; printed mean charges 0.46/1.17/2.25 pC above 100 fC. Negative-axis special entries and log floor preserved, not treated as physical charge or recovered zero bins. Two series include special negative-axis entries; interpretation pending against caption (unstable events only at 10 kV). [Alternate spectrum CSV](lippmann_riegler_2004/digitized/figure_8_alternate_intervals.csv).

Figures 11a/b: 45 markers each, same counts as thesis Figures 6.15/6.16; circle/square/triangle correspond to 0.1/0.2/0.3mm. Original path bounding-box centres, log calibration, no eye guides. [Total](lippmann_riegler_2004/digitized/figure_11a_alternate_markers.csv) · [Induced](lippmann_riegler_2004/digitized/figure_11b_alternate_markers.csv).

Potential duplicates excluded from cumulative primary count: 210 alternate rows. Figure 10(a,b) has close thesis counterparts 6.8(a,b), already archived, so no additional duplicate extraction this phase. Cross-reference in manifest. No assumption of exact equivalence before validation.

Cumulative primary representation rows 29328 (+20), 210 separate new alternate-source rows, 45 prior derived rows separately. 89 graphical records, 56 existing PNG comparisons. No new overlays, acceptance or fitting. Standalone wrapper not separately executed; extraction function ran against archived bytes.

[Manifest](phase26_manifest.json) · [Script](scripts/reproduce_phase26.mjs).
