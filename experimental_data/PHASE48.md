# Phase 48: Proto et al. Figure 10(a), partial charge-ratio distributions

Source: exact supplied arXiv:2112.02659v2 PDF, printed page 14 (index 14), xref 242. PDF SHA-256 `ef0549aa0e1dfb230d652fd5667e60115eedd049a17e44d9b124e04e5579161a`; native JPEG SHA-256 `12cdeb13b62f5d9deb9d40141f52ca3ca08dcc4372251362899069d056e1fa5c`. The full native 995 x 675 colour JPEG is archived unchanged, including axes, legend and printed statistics. It is embedded losslessly in the comparison SVG. No resizing, thresholding or recompression applied to archived source. Source transfer achieved by reading a line-chunked base64 package and checking Git blob hashes.

## Scientific scope

Figure 10 shows ionic-to-prompt ratio histograms by signal class, not paired charge scatter plots. Section 4.1 lists 15% F-HFO, 7% isobutane and CO2/Cl-HFO 77/0 for the selected mixture. The listed percentages sum to 99%, preserved as printed without renormalization. 2 mm gap, 1.8 mm HPL electrodes, cosmic-ray trigger. Ionic window 100 microseconds, total prompt 170 ns, single-avalanche prompt 10 ns. The exact Figure 10 operating voltage, event selection and denominator-window convention for all classes remain unresolved. The printed 0.5 pC threshold pertains to efficiency measurements.

## Extraction

Manual raster picks from the 0% Cl-HFO panel: 18 red avalanche horizontal spans on a nominal regular grid, x approximately 2.094 to 20.840, and one prominent blue streamer span (approximately 1.019 to 2.094). Internal boundaries across flat red plateaus are analyst-assigned nominal grid edges, not separately resolved bin boundaries. Remaining portions and all other panels masked by omission, not treated as zeros. Heights preserved as graphical Entries, not rounded to event counts. No inferred statistical errors or normalization; printed statistics not assigned to a specific series without proof. Green and orange strokes in comparison represent final CSV values, not model predictions. No fits.

The Python reproduction script was executed against the exact supplied PDF, generated raw coordinates, CSV, calibration, checks and SVG, and the final SVG rendered and visually inspected. All transferred hashes are checked against local bytes. Visual review is by extraction session, not independent review.

Checks: {
  "avalanche_spans": 18,
  "streamer_spans": 1,
  "max_roundtrip_px": 1.8000037016463466e-08,
  "max_intermediate_tick_residual_px": 0.6000000000000227,
  "coordinate_allowance_px": 3,
  "independent_review": false
}.

[Dataset](proto_et_al_2022/digitized/figure_10a_partial.csv), [full original JPEG](proto_et_al_2022/figures/figure_10a_source.jpg), [comparison SVG](proto_et_al_2022/figures/figure_10a_comparison.svg), [raw picks](proto_et_al_2022/raw/figure_10a_partial_pixels.csv), [calibration](proto_et_al_2022/figure_10a_calibration.json), [metadata](proto_et_al_2022/figure_10a_metadata.json), [reproduction script](scripts/reproduce_proto_fig10a.py).

Proto et al. Figure 10(a), 0% Cl-HFO: 19 partial graphical spans (18 avalanche, one streamer), native full-colour JPEG and exact CSV-based three-panel comparison committed. Observable corrected from charge correlation to charge-ratio distributions. Cumulative 56489 primary representations, 210 alternate, 125 derived, 132 graphical records, 56 PNG and 13 additional SVG comparisons, zero scientifically accepted.

Next: remaining resolvable ratio-distribution portions and panels b–d, or independent vector spectra from Rigoletti 2023 when overlapping raster regions cannot be resolved.
