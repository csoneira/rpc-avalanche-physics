# Phase 18: printed gas-mixture and distribution benchmarks

Nine new unique representation rows (3 experimental conditions, 3 numerical isobutane means, 3 numerical preprint summary rows); one repeated standard reference and six duplicate snapshot cross-references excluded. Cumulative original representation rows 12025, plus 45 Phase 17 derived rows. These are not independent events. No new graphical records or original/overlay PNGs; coverage 55/67.

## Experimental: Rigoletti et al. (2023), Table 2

Source https://cds.cern.ch/record/2849047/files/1-s2.0-S0168900223000785-main.pdf, PDF p.4; context p.2–3. Four conditions, 0/30/40/50% CO2 as labelled, distinct working points. All ten numerical values of the standard row match Table 3. Retained but excluded from unique row count. No exact individual working voltage or remaining gas fractions reconstructed. Prompt avalanche and streamer charges remain separate. Streamer probability denominator is detected events, not all triggers. The avalanche/streamer division is 10^8 electrons; detector signal threshold is 2 mV. Do not compare at fixed field or use conditional prompt charge as transported charge. [CSV](rigoletti_et_al_2023/digitized/table_2.csv) · [reconstructed points](rigoletti_et_al_2023/validation/table_2_avalanche_means_reconstructed.svg).

## Numerical: Lippmann (2003), Fig. 6.21(a)

Source https://web-docs.gsi.de/~lippmann/files/Dissertation.pdf, printed p.119–120. Pure isobutane, 0.3 mm, conducting anode; mean total signal charges 0.36, 1.51, 3.54 pC at 2.4, 2.6, 2.8 kV. Includes inefficient events and excludes unstable events (<0.1% as reported); 100 fC noise added to spectra. No pressure or temperature inferred for this figure. The text reports an approximately factor-three discrepancy with measured spectra; measured means not inferred. Nominal E=V/d, not a local field. [CSV](lippmann_2003_thesis/digitized/figure_6_21a_printed_means.csv) · [reconstructed points](lippmann_2003_thesis/validation/figure_6_21a_printed_means_reconstructed.svg).

## Numerical: Lippmann Fig. 7.9 and duplicate control

Six exact time/population labels match all six rows of existing 2004 Fig. 23. Do not count as new avalanche events. Added textual local effective Townsend bounds/extrema, including negative values in electron-occupied regions; these are neither spatial averages nor population growth rates. A scalar nonnegative suppression function cannot reproduce these local coefficients but might approximate a net growth observable; population decline alone also includes electrode collection. No fit. [Cross-reference](lippmann_2003_thesis/digitized/figure_7_9_cross_reference.csv).

## Numerical: RCC preprint v1 Figs. 15–16

Source https://arxiv.org/pdf/2510.05631v1 (accessed unversioned PDF identifies v1, 7 Oct 2025); PDF p.13–14. 2 mm planar RPC, 10 kV, 10000 entries in each statistics box. Mean total charge 15.97 pC, induced 1.247 pC, mean event-wise ratio 15.21. Standard deviations and printed plus/minus terms preserved; total charge overflow 87, induced overflow zero. No assumptions about ROOT statistics overflow treatment or zero denominator handling. Ratio of means 12.80674 differs from mean event-wise ratio; these are correlated summaries, not three independent data ensembles. Do not assume identical event population to Fig.17 or identical figures in publisher version. Publisher HTML corroborates rounded means. [CSV](rcc_2026/digitized/preprint_v1_fig15_16_printed_stats.csv).

## Reproducibility / blockers

[Manifest](phase18_manifest.json) records typed transcriptions, pages, sources, exact prior Git input hashes, selection and limitations. Run `node experimental_data/scripts/reproduce_phase18.mjs /tmp/phase18` to recreate CSVs and SVGs and check duplicate rows. Online JS analysis executed; standalone Node wrapper not separately executed. New visualizations are reconstructions, not overlays. Original PDF/image retrieval failed (GSI, CERN, Springer, arXiv); current source byte hashes not established; archived hashes explicitly labelled as such. Lopes remains blocked; no invented histograms. Figure 17 source PNG remains pending. All new data provisional, no fitting or acceptance.
