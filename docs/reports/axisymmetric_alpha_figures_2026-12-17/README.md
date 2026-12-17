# Complete effective Townsend coefficient curves: AXISYM-045 review and visualization

**Date:** 2026-12-17. **Basis:** verified `316fa7f1ccfcd052865d67b3ff472fde0ba0a3ea` on develop. **Scope:** scalar data only; the scientific trajectory remains closed at 43 ns, and growth diagnostics end at 35 ns. Independent extension of Paulo Fonte's hydrodynamic model (1996), DOI [10.1109/23.502307](https://doi.org/10.1109/23.502307). See [campaign report](../AXISYMMETRIC_CAMPAIGN_FINDINGS_2026-12-16.md), [higher-gain verification](../AXISYMMETRIC_HIGHER_GAIN_VERIFICATION.md), [charge programme](../AXISYMMETRIC_CHARGE_VALIDATION_PLAN.md).

## Data and independent verification

[Full precision alpha_history.csv](../axisymmetric_alpha_export_2026-12-16/alpha_history.csv) is the authoritative 88,345-byte scalar table. Its SHA-256 `e4437e8cae50ebd2dd07842acff6169caf700002400266d0a3168843d1971bdf` was independently recomputed from remote file bytes before rendering. [Original export](../axisymmetric_alpha_export_2026-12-16/README.md) records six historical input JSON hashes and checks; those private files remain unavailable for independent online rehash. The original partial manifest and Codex report remain immutable. The new rendering validates row ordering, time grid, finite fields, nominal field/alpha, rates, coefficient identities, centroid distance, branch flags and reported peak. 71 states per geometry from 0 to 35 ns in 0.5 ns increments, 213 total; 66/66/71 in the initial contiguous reaction-dominated branch (203 total). Maximum recorded instantaneous balance residual 5.031958e-16. All figures use full-precision values; no observation interpolation, numerical fitting, field reconstruction, raw array access or solver execution. Marker counts are machine checked. Lines between saved samples are visual guides. Earlier chat plots used 27 selected qualifying samples; this removes that reporting undersampling, not the physical/numerical sampling interval.

For each state let I and A be integrated temporal ionization and attachment rates, P the integral of electron density times flux speed, L the outward electron loss rate. Define alpha_i=I/P, eta=A/P, alpha_reaction=(I-A)/P, alpha_population=(I-A-L)/P, F=alpha_reaction/alpha_nominal. These are drift-length-normalized temporal coefficients, not SST coefficients. Nominal alpha=8.302722482048692 mm^-1 at 9 kV/cm. Meshes 48x500, 48x1000 (2.5 mm) and 48x700 (3.5 mm); same synthetic transport. Branch requires positive net reaction, L/(I-A)<.01, N/peak>1e-6 and strictly increasing N/time, with no reentry after exclusion. This is a selection convention for closure assessment, not deletion of late observations.

## 1. Complete coefficient-population curves

![Normalized coefficient on logarithmic population axis](F_population_log.svg)

![Normalized coefficient on linear population axis](F_population_linear.svg)

The low-population histories are close to unity, separate gradually at high population, and diverge sharply near the shorter-gap anode. Coarse and fine short-gap qualifying minima at 30 ns are 0.655395 and 0.652613; the coefficients rise to 0.856229 and 0.826962 at 32.5 ns. The longer gap has minimum 0.585663 at 34.5 ns and endpoint 0.586172; this is a sampled near-plateau, not an asymptotic saturation proof. Early AXISYM-015 M3 overlay uses rounded N_half=2.9152e7 and B=.76748118; solid over training range through 25 ns, dashed outside. It is not a new fit. High-population recovery cannot be represented by that monotone population-only law. Fine refinement supports persistence of recovery but does not bound numerical error.

![All coefficient-population observations in time order](F_population_all.svg)

Retain the ten excluded short-gap samples separately (open markers and dashed paths). The 33 ns sampled maximum F is 1.260439 / 1.169426 on coarse/fine meshes, after the loss threshold fails. Later N is no longer monotonic, so sorting by N would create a false single-valued closure.

## 2. Temporal and mechanism separation

![Effective net reaction coefficient versus time](alpha_time.svg)

![Species-rate coefficients versus time](rate_coefficients.svg)

The effective attachment coefficient is constant to floating-point precision: 0.9501128074 mm^-1 (range 950.11280744276–950.1128074427606 m^-1). This is a property of the synthetic transport parameterization, not a gas-independent law. Net reaction changes are therefore attributable to effective ionization changes within this model. Population growth also includes electrode/wall losses. In both short gaps the population coefficient becomes negative at 34.5 ns although the net reaction remains positive. Do not equate loss-driven population decay with negative intrinsic reaction or intrinsic saturation. The shaded short-gap exclusion begins at 33 ns, not a collection-completion time.

## 3. Geometry dependence

![Coefficient versus centroid distance](F_anode_distance.svg)

![Population-distance scatter with coefficient color scale](F_N_d.svg)

The trajectories sample correlated N and d. No interpolated surface or independent two-dimensional sampling is implied. The common color scale permits comparison including the short-gap late coefficient peak; open markers mark excluded samples. These curves complement, rather than replace, the [AXISYM-018 frozen-density displacement controls](../../research_log/2026-12-16_11-14-53_codex_axisym_018.md), which hold charges fixed but change the geometry and radial boundary extent. Geometry dependence is supported in the investigated cases, not a unique decomposition into image-charge mechanisms.

## 4. Frozen model comparison

![Frozen models evaluated at observed states](frozen_models.svg)

AXISYM-020 models use S=1/(1+(N/Nc)^B), with floor+(1-floor)S+C(N/1e7)exp(-k d/R), R=1 mm, for geometry models; C=0 for M3 and floor. These overlays evaluate rounded published parameters only (see [AXISYM-020](../../research_log/2026-12-16_11-57-26_axisym_020.md)). The earlier AXISYM-015 M3 is a different fit. Crosses indicate outside the marginal training ranges N<=6.131353e7 and 0.3141828<=d<=2.878639 mm; inside does not establish joint support. The following RMSE values are recomputed from rounded parameters on the observed qualifying late samples t>=25 ns, so they are approximate reproductions, not exact original fit metrics.

| Case | Outside marginal rectangle (all qualifying states) | M3 late RMSE | Floor | Fixed k | Free k |
| --- | ---: | ---: | ---: | ---: | ---: |
| coarse | 1 | 0.091262 | 0.067074 | 0.012997 | 0.003122 |
| fine | 0 | 0.083001 | 0.058677 | 0.013128 | 0.005303 |
| long | 20 | 0.037513 | 0.021074 | 0.002435 | 0.002937 |


The free-k model best reproduces the short-gap coefficient data, while fixed k is competitive on the longer gap and better conditioned in the original fit. These are conditional coefficient predictions at observed N and d, not dynamical trajectories or integrated-charge predictions. No model selection by final charge has occurred.

## 5. Reproducibility and next step

[render.mjs](render.mjs) is a deterministic, standard-library Node.js SVG renderer using the exact pinned CSV; the same function was executed online. Run from this directory, with a new destination:

```sh
node render.mjs ../axisymmetric_alpha_export_2026-12-16/alpha_history.csv /absolute/new/output
```

[Diagnostics JSON](diagnostics.json) records computed extrema and model residual summaries; [manifest](manifest.json) records exact byte hashes and marker counts. SVGs are scalable and embedded directly. PNG versions were not produced in this online rendering; the previous local Matplotlib exporter remains available but its plot mode was not executed under failed local PSI admission. No local host activity was needed here. Visual layout generated as explicit SVG geometry; XML rendering has not been independently visually inspected in a browser. No raw-data replacement.

The next authorized read-only step is to recover the complete frozen-density scalar controls, exact frozen-model parameters/evaluations and merged charge history through 43 ns from their already existing, hash-pinned reports. This supports publication-quality geometry and charge figures without additional solver calls. The original C2 collection remains incomplete; C3–C6 are not authorized by this postprocessing task. Do not infer final-charge convergence, physical RPC validation or a charge prediction from these synthetic curves.
