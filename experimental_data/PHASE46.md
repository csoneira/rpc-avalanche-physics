# Phase 46: Fonte–Peskov four-gap spectrum and published convolution

Exact supplied PDF: LIP/00-04, arXiv:physics/0103057v1, printed p.8 (index 7), SHA-256 `5bfdf1c874ad36f14ea69f9ff60d313e1b32fd3647c55b16c83ef70e840f3f13`. Figure 2 compares a four-gap timing RPC signal-charge distribution with the published fourfold self-convolution of a single-gap distribution in similar operating conditions. Section 2 specifies four gaps of 0.3 mm; Section 3.2 identifies the standard mixture used for timing RPCs. Exact Fig.2 voltage, event selection and original normalization are not established.

## Extraction

PDF paths 49 (observed histogram) and 50 (published convolution) contain 135 and 471 line segments respectively. Retained all 68 and 236 horizontal intervals, with the intervening vertical segments recoverable from the ordered raw vertices. Raw vertices reconstructed on observed 0.24 pt coordinate lattice with y offset 0.08 pt; maximum local grid residual <0.000030 pt. Both numerical CSV Git blob hashes match the locally extracted bytes exactly. The source crop is unthresholded 72 dpi grayscale, 390 x 243 px, with exact local/remote Git blob hash match. No independent review.

Printed ordinate is Events/20 fC. Observed graphical spans range from 0.04435 to 0.14782 pC; convolution spans from 0.00296 to 0.80414 pC. These are rendered horizontal intervals, not verified original bins. No rebinning, counts reconstruction, normalization, new convolution or fitting. Two slight negative baseline intervals of the convolution remain as plotted, within graphical allowance; not interpreted as physical negative counts. The two series are distinct in physical status; the published prediction is correlated with the single-gap measurements, not independent experimental evidence.

Checks: {
  "series": {
    "observed": {
      "intervals": 68,
      "ordinate_min": 0,
      "ordinate_max": 665.087281796,
      "negative_ordinate_intervals": 0
    },
    "convolution": {
      "intervals": 236,
      "ordinate_min": -0.872817955,
      "ordinate_max": 647.630922693,
      "negative_ordinate_intervals": 2
    }
  },
  "roundtrip_pt": 4.055999625052209e-8,
  "x_tick_residual_pt": 0.3599999999999568,
  "y_tick_residual_pt": 0.2742857142857247,
  "coordinate_allowance_pt": 0.5,
  "independent_review": false,
  "local_grid_residual_pt": 0.00002929687501136702,
  "csv_git_blobs": {
    "observed": "9b6d710691ef292f804bc55ff4a0f2975da6507d",
    "convolution": "6f05f05cc0d2f44d6310fa462a7b33aec0ccc797"
  },
  "source_blob_verified": true
}.

The local Python extraction ran successfully; the archived Python wrapper is a parameterized reproduction of that implementation with additional hash assertions, not separately executed. The SVG comparison generation function ran online from the same calibrated CSV values with verified hashes. Standalone Node wrapper execution and independent inspection of the final SVG are pending. The source figure was visually inspected locally. Figure archival authorized by user; independent redistribution license not established.

[Observed CSV](fonte_peskov_2002/digitized/figure_2_observed.csv), [published convolution CSV](fonte_peskov_2002/digitized/figure_2_convolution.csv), [original source crop](fonte_peskov_2002/figures/figure_2_source.png), [three-panel comparison](fonte_peskov_2002/figures/figure_2_comparison.svg), [raw paths](fonte_peskov_2002/raw/figure_2_vector_paths.json), [calibration](fonte_peskov_2002/figure_2_calibration.json), [metadata](fonte_peskov_2002/figure_2_metadata.json), [checks](fonte_peskov_2002/figure_2_checks.json), [PDF extraction script](scripts/extract_fonte_peskov_fig2.py), [CSV regeneration and comparison](scripts/reproduce_fonte_peskov_fig2.mjs).

Fonte–Peskov Figure 2: 68 observed four-gap spectrum intervals and 236 published fourfold convolution intervals. Exact CSV hashes, original unthresholded PNG crop and CSV-based comparison SVG published. Primary numerical representation total 56450 (includes published prediction representations, not independent observations), alternate 210, derived 125, graphical records 130, 56 PNG and 11 additional SVG comparisons, zero scientifically accepted.

Next: independent experimental prompt and total charge spectra in Lopes et al. (2012), then Proto charge correlations. Figure 2 is useful for multigap signal aggregation, not direct microscopic saturation-law discrimination.
