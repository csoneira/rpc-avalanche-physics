# Phase 03: charge spectra and independent transport

- Fonte & Peskov Fig. 3: 18 separately recoverable vector histogram traces, 1634 horizontal intervals, plus 18 published voltage/efficiency labels. Runs can span several equal-height bins; log-floor values are ambiguous. Path-to-voltage mapping not assigned. No probability normalization or avalanche-only selection inferred.
- Stocco Fig. 5: 13 measured SST effective Townsend coefficients divided by gas number density, including visible uncertainty bars; PT, simulations and repeated inset points excluded. Prefer original numerical swarm data when recovered.
- Proto Tables 1, 2, 4, 5: 29 directly transcribed rows (one duplicate reference). Tables 1–2 summarize earlier work; Tables 4–5 have efficiencies but no absolute voltages. Streamer and transition contributions retained.
- Lopes Fig. 1: source raster and overlaps inspected, not digitized; original histograms preferred.

[Manifest](phase03_manifest.json). Source crops/overlays in local evidence archive; SVG reconstructions on GitHub are not source overlays. All datasets remain provisional, no fitting. Phase 01–02 had 512 plotted rows. Phase 03 adds 1634 trace intervals, 13 transport markers and 29 table rows; they are not independent events.

## Reproduction

[PDF-vector verification and overlay script](scripts/reproduce_phase03.py). Run with the directory of exact source PDFs, and an external evidence output directory. Original byte hashes and raw coordinates are checked before rendering. All spectra remain plotted intervals, not a histogram reconstructed on an assumed grid. The directly transcribed tables can be reviewed using the generated source crops.
