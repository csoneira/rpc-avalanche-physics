# Phase 28: planar electron-density contours (Fig. 20)

Source: [archived re-rendered publication](../CONVERSATION/files/249-2004_article_space_charge_effects_in_resistive_plate_chambers.pdf), Git blob 3a32b466335bd698dd766f990eee4a40e5eab0aa, printed p.70, object 99. Timing RPC, 0.3 mm gap, 2.8 kV, standard gas mixture; nominal applied field 93.333 kV/cm. Source class numerical. Figure labels give N=768610 at 0.5 ns and N=13130621 at 0.65 ns. The dissertation Fig.7.3 reproduces the same labels; not additional evidence.

| Panel | Time ns | Population | Contour segments | Exact endpoint components | Closed degree-2 components |
|---|---:|---:|---:|---:|---:|
| a | 0.5 | 768610 | 328 | 19 | 19 |
| b | 0.65 | 13130621 | 575 | 19 | 19 |

Extracted every m/l pair from selected contiguous contour strokes, excluding borders and tick marks. Both axes calibrated from actual tick strokes: z=0–0.03 cm, signed r=-0.01–0.01 cm. Native coordinates and offsets retained; no interpolation or extrapolation. Numeric density levels are absent in the inspected source stream, hence blank. These are geometric representations, not sampled density values; no density integration or Townsend-weighted averaging is possible. Exact endpoint graph components are diagnostic, not identified density levels. Each segment is counted once; shared endpoints repeat across rows. The displayed negative r is a mirrored/signed coordinate, not a second independent radial domain. Population labels are two printed simulation snapshots; no assumption of independent events.

[20a segments](lippmann_riegler_2004/digitized/figure_20a_contour_segments.csv) · [20b segments](lippmann_riegler_2004/digitized/figure_20b_contour_segments.csv) · [populations](lippmann_riegler_2004/digitized/figure_20_snapshot_populations.csv) · [20a reconstruction](lippmann_riegler_2004/validation/figure_20a_contour_reconstruction.svg) · [20b reconstruction](lippmann_riegler_2004/validation/figure_20b_contour_reconstruction.svg).

The extraction function executed against remote source bytes; wrapper not separately executed. Public thesis screenshot and publisher-page access failed. SVGs are reconstructions, not original-source PNG comparisons. No fit or acceptance.

Cumulative 33993 primary representations, including 903 new geometric segments and two labels; 210 alternate and 107 derived rows remain separate, 93 graphical records, 56 existing PNG comparisons. No independent experimental measurements added. Next: calibrate wireframe axes and test grid-topology inversion (Fig.23 priority), then remaining experimental sources.

[Manifest](phase28_manifest.json) · [Reproduction script](scripts/reproduce_phase28.mjs) · [Projection inversion specification](lippmann_riegler_2004/projection_inversion.md).
