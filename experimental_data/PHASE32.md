# Phase 32: matched cross-gap experimental charge benchmarks

Aielli et al. (2016), JINST 11 P07014, [DOI](https://doi.org/10.1088/1748-0221/11/07/P07014), [source](https://arxiv.org/pdf/1606.03448). Journal Tables 2 and 3 and preprint Table 2 inspected as text. Source-image retrieval failed; source bytes and SHA-256 unavailable. No plotted coordinates inferred.

Six operating points, common gas 94.5/5/0.5 C2H2F4/isobutane/SF6, 1.8 mm HPL electrodes, cosmic-ray trigger. Match journal Tables 2 and 3 for three amplified operating points; preprint Table 2 duplicates the total-charge data, not counted again. Keep table-specific prompt input charge label; no extra factor of two. 0.5 mm plateau knee is 77%, not 90%. No uncertainties assigned.

| Gap mm | Efficiency % | Unamplified V | Total pC | Amplified V | Total pC | Input prompt pC |
|---|---:|---:|---:|---:|---:|---:|
| 2 | 90 | 10040 | 19.6 | 9660 | 6.5 | 0.4 |
| 1 | 90 | 6260 | 9.3 | 6010 | 4.9 | 0.2 |
| 0.5 | 77 | 4000 | 4.3 | 3780 | 3.05 | 0.11 |

Derived ratios compare means, not event-wise ratios. At constant gap the total-charge reductions are 3.01538462, 1.89795918, 1.40983607. The across-gap combined reduction 19.6/3.05 is not at equal efficiency. Journal text defines split-corrected strip prompt charge, but Table 2 calls its value input prompt charge; preserve this distinction pending image and calibration review. Do not equate Table 3 mean ratios with Figure 10 asymptotic ionic/prompt ratio (~12). Potential overlap with Cardarelli 2013 not resolved. Figures 5–10 are source-verified candidates only.

[Data](aielli_et_al_2016/digitized/working_points.csv) · [Ratios](aielli_et_al_2016/derived/working_point_ratios.csv) · [Metadata](aielli_et_al_2016/metadata.json). Six primary representation rows and three derived rows. Cumulative 38421 primary, 210 alternate, 113 derived, 99 graphical records, 56 PNG comparisons, zero accepted. JavaScript generation and checks ran online; Node replay script archived but not independently executed. No fit.
