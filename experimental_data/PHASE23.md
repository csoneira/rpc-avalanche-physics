# Phase 23: full 2004 avalanche histories and timing-RPC transport benchmarks

Extraction-first policy: comprehensive visual and scientific validation deferred until collection campaign complete. Maintain provenance and basic extraction guards; no acceptance or fitting.

## Lippmann & Riegler (2004), Figure 18

Recovered publisher PDF from [conversation archive](../CONVERSATION/files/172-1-s2.0-S0168900203026421-main.pdf), Git blob ff64e430a66546e10912e0fba8e80cb8eb6dde5d. Archived PDF differs in bytes from Phase 06 source; all 139 sampled raw coordinates correspond within 4.000000e-5 pt. Page 14, content object 113. Full 1.5D and 2D paths with original vector coordinates and decoded stream offsets. Same population histories in 18a/b, correlated current and charge in 18c/d; distinct random avalanche histories between dimensional models. 0.3 mm timing gap, 2.8 kV, 85/5/10 gas, 296.15 K, 1013 mbar. One cathode electron initially. Log-floor clipping and graphical offsets retained, not new independent observations.

| Panel | Observable | Full vertices | Prior selected rows |
|---|---|---:|---:|
| 18a | electron_population | 724 | 52 |
| 18b | electron_population | 386 | 31 |
| 18c | induced_current_mA | 383 | 30 |
| 18d | induced_charge_pC | 329 | 26 |
| Total | | 1822 | 139 |

[18a](lippmann_riegler_2004/digitized/figure_18a_full.csv) · [18b](lippmann_riegler_2004/digitized/figure_18b_full.csv) · [18c](lippmann_riegler_2004/digitized/figure_18c_full.csv) · [18d](lippmann_riegler_2004/digitized/figure_18d_full.csv). Prior sampled datasets preserved but excluded from cumulative representation count; net addition 1683 vertices. No new overlay produced in extraction-first phase; prior sampled visual evidence does not establish full-path review.

## Lippmann dissertation (2003), Tables 4.1–4.3

Source https://web-docs.gsi.de/~lippmann/files/Dissertation.pdf, printed pages 89–90. Five matched detector configurations, 15 printed rows. Table 4.1 geometry, weighting field and primary-ionization parameters; Table 4.2 separate ionization/attachment coefficients and diffusion inputs; Table 4.3 unsuppressed analytical expectations. No source-image capture available; transcribed printed table text. Table 4.3 not experimental and not a space-charge simulation. Cross-reference configuration IDs added.

[Table 4.1](lippmann_2003_thesis/digitized/table_4_1.csv) · [Table 4.2](lippmann_2003_thesis/digitized/table_4_2.csv) · [Table 4.3](lippmann_2003_thesis/digitized/table_4_3.csv).

## Naumann et al. (2014), laser transport measurements

Source https://inspirehep.net/files/f12ffc98245079d6b684b9e778532248, sections 3.1–3.2, printed pp.5–6 (PDF pp.7–8); DOI 10.1088/1748-0221/9/10/C10009. Timing RPC mixture C2F4H2/i-C4H10/SF6 85/5/10; 0.3 mm gap at 100 kV/cm. Three explicitly printed experimental estimates: electron drift velocity 202 ± 18 um/ns, effective Townsend coefficient 25.4 ± 1.1 mm^-1 (glass), 20.7 ± 1.1 mm^-1 (ceramics). Authors compare to 110 mm^-1 from cited transport simulation; keep separate and exclude reference from new count. Experimental effective coefficients fitted from induced-charge growth, not direct separate ionization/attachment coefficients. Do not equate this observable with microscopic unsuppressed alpha-eta or ascribe discrepancy to a single cause without further study. Figures 6–9 remain pending; original screenshots failed.

[Measurements](timing_rpc_gas_2014/digitized/sections_3_1_3_2_printed_measurements.csv) · [Cited simulation reference](timing_rpc_gas_2014/digitized/section_3_2_cited_simulation_reference.csv).

## Counts and next extraction

Cumulative 22471 representation rows (+1701), plus 45 prior derived rows separately. 78 graphical records, 56 existing PNG comparisons; no new full-path visual acceptance. No scientific acceptance or model fitting. Source archive also contains second 23-page copy of 2004 paper, Git blob 3a32b466335bd698dd766f990eee4a40e5eab0aa; prioritize remaining quantitative figures of publisher version, then other experimental publications. Source PDF screenshots for dissertation and Naumann failed. Reproduction wrapper not separately executed; extraction function ran online against archived bytes and manifest transcriptions.

[Manifest](phase23_manifest.json) · [Script](scripts/reproduce_phase23.mjs).
