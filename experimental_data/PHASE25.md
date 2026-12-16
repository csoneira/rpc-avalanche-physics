# Phase 25: charge–time and leading-cluster correlations

Source: [archived re-rendered 2004 PDF](../CONVERSATION/files/249-2004_article_space_charge_effects_in_resistive_plate_chambers.pdf), Git blob 3a32b466335bd698dd766f990eee4a40e5eab0aa; pages 11–12 (printed 64–65), content streams 74 and 78. Extraction of all selected circular marker paint operations within the pinned stream ranges. Four cubic segments per marker; bounding-box centres, original stream offsets, dimensions and paint operators retained.

| Figure | Series | Markers | Distinct coordinate pairs | Repeated coordinates |
|---|---|---:|---:|---:|
| 15 | timing_RPC | 1395 | 1384 | 11 |
| 16 | timing_RPC | 2006 | 1576 | 430 |
| 17 | one_electron_random_z | 1228 | 1200 | 28 |
| 17 | one_electron_cathode | 1760 | 1035 | 725 |
| Total | | 6389 | 5195 | 1194 |

Figure 15: simulated 0.3 mm timing RPC at 2.8 kV, 10 fC threshold. Charge axis explicitly says total signal charge, while caption and section 2.3.4 describe induced charge. Both retained, canonical definition unresolved. Non-crossing events excluded. Figure 16: total signal charge versus position (step) of first cluster reaching anode, 0.3 mm gap and 2.8 kV. Zero ordinate tick is above lower plot frame; upper calibration anchor inferred from major tick spacing. 17 fill-only marks near zero position included along with 1989 fill-and-stroke marks. Signed sub-step coordinate offsets retained. Figure 17: one initial electron at random z (black) versus cathode z=0 (blue); caption does not independently specify other operating conditions. No event pairing across figures.

Repeated centres may reflect coincident simulated points, rendering duplication or quantization; they are retained as separate paint operations. Do not interpret counts as exact event numbers or use unreviewed records for likelihood fitting. Related dissertation figures may duplicate this evidence; consolidation pending. No new overlay or raster rendering, no acceptance or fitting. Extraction function executed successfully; standalone wrapper not separately tested.

[Fig.15 CSV](lippmann_riegler_2004/digitized/figure_15_scatter.csv) · [Fig.16 CSV](lippmann_riegler_2004/digitized/figure_16_scatter.csv) · [Fig.17 CSV](lippmann_riegler_2004/digitized/figure_17_scatter.csv) · [Manifest](phase25_manifest.json) · [Script](scripts/reproduce_phase25.mjs).

Cumulative representation rows 29308 (+6389), 45 separate earlier derived rows, 85 graphical records, 56 existing PNG comparisons. Continue with Fig.6 discretization and remaining charge spectra, checking against thesis counterparts before counting independent evidence.
