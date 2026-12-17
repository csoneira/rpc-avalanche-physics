# Axisymmetric model: visual progress report

Synthetic verification results only, not physically validated RPC predictions. These figures are analysis of previously stored data, not new simulations.

## Evolution of the electron cloud

![Electron density at four saved times](figures/01_electron_cloud.svg)

Complete low-gain collection control at 6 kV/cm, 2.5 mm gap, 24 × 125 radial/axial cells, MUSCL. A mirrored meridional section illustrates the axisymmetric density; the plotted radial range is cropped to ±0.4 mm of the 1 mm simulated radius. Contours interpolate saved cell-centred values; densities below 10⁹ m⁻³ are shown at the colour floor. No particle positions or fitted cloud shape are implied.

## Population, radius and charge history

![Collection and charge history](figures/02_collection_history.svg)

Same control, saved every 2.5 ns. Geometrical moments are masked below 10⁻⁶ of the sampled peak. The eventual total charge assumes subsequent complete charge separation without further reactions, with ideal planar weighting; it is not an ion waveform.

## Numerical diffusion comparison

![Comparison of transport schemes](figures/03_transport_comparison.svg)

Four existing 2 ns controls at 7.5 kV/cm. Profiles are radially integrated electron density, using cylindrical annular weights. MUSCL reduces artificial spreading compared with donor-cell transport. The two mesh spacings are not a full convergence study.

## Provenance and reproduction

See [figure manifest](figure_manifest.json), [charge reference](../axisymmetric_charge/online_reference.json), [saved trajectory table](../axisymmetric_charge/online_trajectories.csv), and [MUSCL reference](../axisymmetric_muscl/online_manifest.json). The original numerical payloads are external to Git, in the verification packages supplied for AXISYM-002 and AXISYM-003. The plotting script verifies each NPZ checksum and cross-checks the collection trajectory against its saved population and electronic signal.

```bash
python fonte1996/software/plot_axisymmetric_progress.py \
  --charge /absolute/path/to/charge-run \
  --transport /absolute/path/to/transport-run \
  --trajectories fonte1996/results/axisymmetric_charge/online_trajectories.csv \
  --output /absolute/new/external/output
```

No raw NPZ data or new numerical calculations are included in this visual report.
