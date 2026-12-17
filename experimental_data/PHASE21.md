# Phase 21: spatial charge/field profiles and unsuppressed charge spectrum

Recovered from exact archived Lippmann & Riegler (2003) PDF. Figure 3 form 46, PDF p.2, six snapshots of one simulated avalanche configuration, 0.3 mm gap divided into 500 steps, applied 3 kV, 1013 mbar, 296.15 K. Charge axis is charges per step, not total population. Field axis kV/mm; nominal 10 kV/mm. Six times 0.34, 0.61, 0.91, 0.98, 1.04, 1.58 ns.

19 selected source paths, 5311 vertices (2260 field and 3051 charge-trace candidates). All vertices of selected strokes retained, including move-to operators, source byte offsets and panel-specific affine calibrations. Carrier roles are provisional candidates from the original styles and labels; not all three species recovered in each panel. Do not equate missing traces with zero. Some charge traces have small negative levels due to graphical baseline displacement, some x coordinates lie slightly outside the nominal gap, and disconnected strokes must not be joined. No integration into total populations or clipping was performed. The field extrema are local along the displayed profile, not population-weighted fields; original plotted profiles not independent samples. No claim that these snapshots are independent of earlier publications or the thesis.

| time (ns) | min field (kV/mm) | max field (kV/mm) | peak z (mm) |
|---:|---:|---:|---:|
| 0.34 | 9.975 | 10.019 | 0.0815 |
| 0.61 | 7.195 | 11.138 | 0.1518 |
| 0.91 | 4.539 | 25.905 | 0.2772 |
| 0.98 | 4.700 | 16.342 | 0.1158 |
| 1.04 | 2.231 | 17.479 | 0.1182 |
| 1.58 | 1.767 | 21.620 | 0.1626 |

Figure 4a form 63, p.3, same nominal operating point as 4b but space charge disabled. 80 visible horizontal runs (11 baseline, 69 nonbaseline); no inference of original event bins. Source mean 8.7e7 pC; visible width-weighted diagnostic 83243419.42 pC, -4.32% difference. Do not use the graphical diagnostic as a corrected event mean. The unrealistically large unsuppressed values are model predictions, not physical measurements. Figure 4a and b are correlated simulation comparisons, not independent experimental evidence.

Source and annotated original-form PDFs with embedded source fonts; 539 crosses in Fig.3 (selected vertices and extrema, not all), 80 in Fig.4a. Original form geometry preserved. No raster rendering or visual review this session; PNG gate still pending. Standalone Node wrapper supplied; online extraction function executed against archived original bytes. All datasets provisional.

Cumulative 20737 representation rows (+5391), 45 separate derived rows; 77 graphical records, 56 PNG-covered. No fitting/acceptance.

[Manifest](phase21_manifest.json) · [Script](scripts/reproduce_phase21.mjs) · [Figure 3 original](lippmann_riegler_2003/figures/figure_3_source_form.pdf) · [Figure 3 overlay](lippmann_riegler_2003/validation/figure_3_source_overlay.pdf) · [Figure 4a CSV](lippmann_riegler_2003/digitized/figure_4a_intervals.csv) · [Figure 4a original](lippmann_riegler_2003/figures/figure_4a_source_form.pdf) · [Figure 4a overlay](lippmann_riegler_2003/validation/figure_4a_source_overlay.pdf).
