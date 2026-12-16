# Online literature benchmark workflow

Branch: `research/literature-benchmarks`. Owner: ChatGPT, online only. Read the branch README, catalogue, data contract and branch-local worklog; do not execute the inherited root CONTINUATION.md. The latter is authoritative only on develop for the separate simulator work. Work within `experimental_data/` only, using expected-parent non-forced GitHub commits and remote verification. No Codex tasks, no simulator changes, no promotion or merge without explicit user coordination.

When a publication is provided, recover exact source identity, retain the original PDF locally and store raw numerical data and calibration in its repository publication directory, inspect panels, extract and validate numerical data, update metadata/catalogue and append the worklog. Report actual upload/extraction limits. User authorization covers redistribution of PDFs and raw data; record source-specific attribution and license where known. No invented datasets or unverified figure assignments treated as facts.

Current execution record: [Phase 01](PHASE01.md). Read [digitized panel manifest](phase01_manifest.json) and [additional extracted figure queue](phase01_additional_figures.json). Continue with independent review and additional extraction; no fitting until acceptance.

Latest phase: [Phase 02](PHASE02.md). Use both manifests and SVG reconstructions for browsing; verify against exact PDFs and source overlays before accepting data.

Visual inspection: [complete visual review index](VISUAL_REVIEW.md).

Latest phase: [Phase 03](PHASE03.md). Review trace intervals, SST measurements and tables before fitting; do not assume one displayed horizontal run is one bin or that log-floor values are exact counts.

Latest phase: [Phase 04](PHASE04.md). Review Fan signal-charge interpretation and Stocco rate sign/units before fitting.

Latest phase: [Phase 05](PHASE05.md). Inspect partial/duplicate observations and charge units before acceptance. Continue remaining spectra and numerical benchmarks.

Latest phase: [Phase 06](PHASE06.md). Original PNG and overlay PNG required for visual acceptance; see [native PNG review index](VISUAL_REVIEW.md). Close missing source-image gaps and review numerical trajectory duplication before fitting.

Online visual evidence is required before dataset acceptance. [Side-by-side original PNG gallery](PNG_GALLERY.md); [coverage and pending source uploads](VISUAL_REVIEW.md).

Latest phase: [Phase 07](PHASE07.md). Continue remaining PNG publication and scientifically defensible new extraction.

Latest phase: [Phase 08](PHASE08.md). Fixed-length single-avalanche spectrum tests negative feedback; use separate experimental and analytical series, no fit until acceptance.

Latest phase: [Phase 09](PHASE09.md). Cross-gap total and induced numerical charges; related journal simulations and correlated observables must not be double counted. Continue remaining visual gaps.

Latest phase: [Phase 10](PHASE10.md). Electron histories and local peak fields; retain arbitrary time units and distinguish local maximum from applied field. No streamer-model validation from this numerical source.

Latest phase: [Phase 11](PHASE11.md). Aligned stochastic histories and threshold-dependent growth rates; do not identify finite-threshold rate with unsuppressed transport coefficient. Measurements in Fig. 6.4 are secondary evidence from reference [102].

Latest phase: [Phase 12](PHASE12.md). Cross-gap spectra; primary/secondary path crosswalk prevents double-counting Fonte/Peskov data, and separates pedestal traces. Preserve floor ambiguity; nine printed numerical means retained.

**Public index rule:** update `figure_index.json` and regenerate `VISUAL_REVIEW.md` and `PNG_GALLERY.md` with `scripts/build_figure_index.py` when adding records. Organize by publication and figure, not extraction batch. Internal worklog retains batch history.

Latest phase: [Phase 13](PHASE13.md). Timing and trigger RPC space-charge on/off comparison; distinguish average-signal crossing from mean event crossing; printed timing statistics retained separately.

Latest phase: [Phase 14](PHASE14.md). Trigger RPC charge spectra; 9.5 kV induced trace assignment tentative; preserve different averaging selections and unresolved bin-scale discrepancy.

Latest phase: [Phase 15](PHASE15.md). Unsuppressed baseline (visible mean differs from printed) and fourfold-convolution quad-gap spectra, dependent on single-gap Fig. 6.7. Keep derived evidence separate.

Latest phase: [Phase 16](PHASE16.md). Spatial profiles and induced current in one trigger-RPC event; all 5398 vector vertices archived, compact overlay sample separate, current abscissa unit ambiguous.
