# Fonte (1996) cylindrical hydrodynamic reconstruction

Independent research prototype based on P. Fonte, *A Model of Breakdown in Parallel-Plate Detectors*, IEEE TNS 43(3), 2135–2140 (1996), DOI 10.1109/23.502307. Not the author's original code, and not a validated breakdown simulator.

**Scientific credit:** the original cylindrical hydrodynamic model is Paulo Fonte's creation (1996). This module independently implements and extends his published model; it does not contain his original source code. See [scientific attribution and licensing status](NOTICE.md) and [BibTeX citation](CITATION.bib).

**Simulation advances physics; analysis never advances physics.** The proposal/fixed-experiment terminology follows [rpc-electroquasistatic-simulation](https://github.com/csoneira/rpc-electroquasistatic-simulation), scaled to this single solver.

## Layout

```text
fonte1996/
  configs/shared/       physical and computational defaults
  configs/proposals/    abstract experiments, fixed values and axes
  software/
    fonte_sim.py        preserved original transport solver
    workflow.py         proposal resolution, hashing, manifests
    run_proposal.py     simulation and persistence only
    analyze_proposal.py diagnostics, M3 fits, figures, optional GIF
    compare_field.py    multi-field analysis of stored diagnostic tables
  tests/                numerical and workflow regressions
  results/<proposal>/<run>/
    run_manifest.json   resolved settings, execution status, provenance
    raw/<point>/result.npz
    analysis/<analysis-id>/<point>/...
  legacy/               original exploratory scripts and scientific notes
  docs/                 model, evidence and research plan
```

A proposal defines one or more abstract experiments; each pairs physical and computational setups with fixed values or Cartesian sweep axes. Each resolved point is a fixed experiment. A run records execution of selected points. An analysis consumes a run without integrating the transport equations. Original legacy scripts retain their historical paths and assumptions; the active interface is the new workflow.

## Quick start (Python 3.11+)

```bash
cd fonte1996
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1
pytest -q tests

# Resolve only: no simulation.
python software/run_proposal.py configs/proposals/reference_reconstruction.json --plan

# Execute only the baseline experiment.
python software/run_proposal.py configs/proposals/reference_reconstruction.json --point reference-000 --run-id reference_01

# Analyze previously saved numerical results.
python software/analyze_proposal.py results/reference_reconstruction/reference_01 --analysis-id alpha_fit

# Additional analysis: same raw data, new result directory.
python software/analyze_proposal.py results/reference_reconstruction/reference_01 --analysis-id movie --gif
```

A run ID or analysis ID must be new; results are not overwritten. The simulation saves primitive fields and histories in compressed NPZ, with SHA-256 and resolved settings in the manifest. The analysis verifies the raw input checksum and records its own options and source hash. Failed or prematurely stopped points remain visible; the runner exits nonzero and the analyzer requires an explicit `--allow-partial`. A partial run does not imply a converged or physical streamer.

## Field-only proposal

```bash
python software/run_proposal.py configs/proposals/field_dependence.json --plan
python software/run_proposal.py configs/proposals/field_dependence.json --run-id field_01
python software/analyze_proposal.py results/field_dependence/field_01 --analysis-id alpha_fit
python software/compare_field.py results/field_dependence/field_01/analysis/alpha_fit --output results/field_dependence/field_01/analysis/collapse
```

The five fields are 7.0, 7.25, 7.5, 7.75 and 8.0 kV/cm, with fixed gas calibration, geometry, photon model, grid and duration. Per-point fits estimate B and Ns. The comparison fits a shared reduced variable X=(N/Ns_ref)(E/Eref)^p on common population support, uses a p=0 null model and tests leave-one-field-out predictive error. This proposal is exploratory and has not been executed as a physical sweep during the migration.

## Evidence and scope

See [scientific and numerical notes](docs/MODEL_AND_EVIDENCE.md) and [field-dependence proposal](docs/FIELD_DEPENDENCE.md). The [archived results](results/reference_reconstruction/archived_chat/README.md) include table exports and vector figures in Git; the original binary arrays and animations are available in the separately supplied checksum-verified archive. No raw physics data were regenerated in the migration.

## Modernized transport (experimental)

See [the literature-grounded modernization and verification record](docs/MODERN_TRANSPORT.md). The separate `modern_sim.py` backend uses tabulated flux/temporal transport, attachment and negative ions, longitudinal diffusion and finite neutral seeds. `run_modern.py` and `analyze_modern.py` remain independent. Only synthetic regression inputs have been exercised; realistic gas datasets and full proposal integration are pending. Historical Fonte reconstruction is unchanged.

## Axisymmetric 2D backend (experimental)

See [initial axisymmetric model, tests and runtime](docs/AXISYMMETRIC_INITIAL.md). A separate structured cylindrical finite-volume and separable Poisson solver evolves radial density self-consistently. The first six numerical tests and three short synthetic smoke benchmarks passed online; local verification pending. Existing 1.5D reconstruction and archives are unchanged. No claim of realistic gas transport, anisotropic diffusion, converged strong-space-charge dynamics or induced charge validation.

[Axisymmetric transport refinement](docs/AXISYMMETRIC_TRANSPORT.md): optional conservative minmod MUSCL significantly reduces numerical spreading in analytical and short synthetic coupled controls. Donor-cell remains the default reference; nine focused tests passed online. See the exact-source manifest and bounded local verification packet before interpreting physical trajectories.

[Axisymmetric planar charge and collection](docs/AXISYMMETRIC_CHARGE.md): optional conservative electronic flux integration, independent moment/count identities including radial escape, separate persisted-data analysis and a complete low-gain synthetic electron-collection control. Conditional eventual charge is not a calculated ion signal. Fifteen focused tests passed online and on manzanita; AXISYM-003 numerical charge-accounting evidence accepted. [Synthetic progress figures](results/axisymmetric_progress/README.md) visualize the stored histories. Spatial/domain and physical validation remain outstanding.

[AXISYM-004 mesh sensitivity review](../docs/research_log/2026-12-15_14-45-12_axisym_004_review.md): two complete synthetic collection refinements. Integrated charges change by less than 0.33% under the first axial refinement, but sampled peak N changes by 1.77% and the sampled collection criterion by 5 ns. No convergence claim. Next: isolate radial-wall sensitivity at fixed mesh spacing.

[AXISYM-005 radial-domain review](../docs/research_log/2026-12-15_14-56-46_axisym_005_review.md): doubling the radial domain at unchanged cell spacing changes sampled peak N by 0.0009544% and projected total charge by -0.00012255% in the low-gain synthetic collection case. This supports retaining the 1 mm radius for subsequent controls of that configuration, not for untested high gain. Next: further axial refinement at fixed radial resolution and domain.

[AXISYM-006 further axial review](../docs/research_log/2026-12-15_15-11-45_axisym_006_review.md): halving dz from 10 to 5 um at fixed radial mesh changes sampled peak N by +0.385409% and projected total charge by -0.071874%, but maximum common-time population difference is 2.66212% of the reference peak. The sampled collection criterion moves from 67.5 to 65 ns. Next: isolate timestep sensitivity on the 48x500 mesh by halving CFL at unchanged output cadence.

[AXISYM-007 fixed-mesh temporal review](../docs/research_log/2026-12-15_15-37-46_axisym_007_review.md): CFL halving changes sampled peak N by -0.00100646%, projected total charge by +0.0000411001%, and maximum saved population by 0.00488975% of reference peak. The observed temporal sensitivity is much smaller than the preceding axial-refinement discrepancy. Retain CFL .4 for this synthetic low-gain setup; next compare a finer save cadence and distinguish sampling effects from integration segmentation effects.

[AXISYM-008 sampling review](../docs/research_log/2026-12-15_15-54-16_axisym_008_review.md): fine .5 ns observations reveal a 2.136% larger sampled peak than the nested 2.5 ns observations, with negligible integration segmentation sensitivity. See the [consolidated low-gain verification record](../docs/reports/AXISYMMETRIC_LOW_GAIN_VERIFICATION.md). Next: reconstruct reaction-only effective coefficients and distinguish electrode collection without advancing the simulation.

[AXISYM-009 reaction diagnostics review](../docs/research_log/2026-12-15_16-11-39_axisym_009_review.md): the low-gain intrinsic reaction coefficient stays within 0.018% of nominal across above-cutoff states, while population growth becomes negative at the 49 ns saved state because wall losses exceed net reaction. No saturation fit is warranted. Next: one exploratory higher-gain synthetic trajectory, retaining the low-gain reference mesh only as a starting point.

[AXISYM-010 higher-gain review](../docs/research_log/2026-12-15_16-30-35_axisym_010_review.md): the exploratory 9 kV/cm synthetic trajectory reaches N=6.57424e6 at 25 ns with F_reaction=0.767472, and all sampled states satisfy the provisional reaction-dominated loss criterion. This is intrinsic reaction suppression, not a demonstrated saturation plateau or physical RPC prediction. Next: radial-mesh refinement at unchanged radius and comparison at equal times and populations.

[AXISYM-011 higher-gain radial review](../docs/research_log/2026-12-15_16-45-18_axisym_011_review.md): doubling radial cells from 48 to 96 changes endpoint N by +0.05946% and F_reaction by -0.00290%; the largest difference at the four tested matched populations is 0.00017251 in F. Retain the 48-cell mesh for an independent axial sensitivity control against AXISYM-010. No formal convergence or physical validation claim.

[AXISYM-012 higher-gain axial review](../docs/research_log/2026-12-16_02-28-14_axisym_012_review.md): halving dz from 5 to 2.5 um changes endpoint N by -0.58335%, F_reaction by -0.24311%, and maximum absolute F difference at the four matched populations by 0.00236633. Axial sensitivity exceeds the preceding radial sensitivity. Next: isolate fixed-mesh temporal sensitivity on the original 48x500 reference. No formal convergence or physical validation claim.

[AXISYM-013 higher-gain temporal review](../docs/research_log/2026-12-16_08-15-31_axisym_013_review.md): halving CFL from .4 to .2 on the original 48x500 mesh changes endpoint N by +0.007711% and F_reaction by +0.002834%; maximum absolute matched-population F difference is 0.00002672. Both provisional diagnostic thresholds are met. Retain CFL .4 for the next fixed-spacing radial-domain control; no general convergence claim.

[AXISYM-014 radial-domain review](../docs/research_log/2026-12-16_08-45-55_axisym_014_review.md): doubling radius at fixed spacing changes endpoint N by -0.09727% and F_reaction by -0.08807%; both diagnostic thresholds met. See the [consolidated higher-gain verification record](../docs/reports/AXISYMMETRIC_HIGHER_GAIN_VERIFICATION.md). Next: descriptive reduced-law comparison on five preserved synthetic growth analyses; no physical validation or saturation equilibrium claim.

[AXISYM-015 reduced-law review](../docs/research_log/2026-12-16_08-56-59_axisym_015_review.md): free-B M3 is the best of four investigated descriptive laws, but N_half and B vary materially with fitting window and all fitted N_half values lie outside support. Next: extend the same synthetic case to 35 ns and evaluate frozen fits on additional reaction-dominated states; no physical claim.

[AXISYM-016 extension review](../docs/research_log/2026-12-16_09-25-06_axisym_016_review.md): on the reaction-dominated branch F falls to .655395 at 30 ns and recovers to .856229 at 32.5 ns as N increases. Frozen M3 holdout RMSE .200660. The recovery is not represented by any tested strictly decreasing law. Next: one 35 ns axial refinement to test numerical sensitivity of this behavior. No physical validation claim.

[AXISYM-017 axial recovery review](../docs/research_log/2026-12-16_11-05-42_axisym_017_review.md): recovery persists under axial refinement (rebound .200834 to .174350), with corrected rate reporting. Next: frozen-density anode-displacement Poisson diagnostic, not new trajectory or physical validation.

[AXISYM-018 frozen-anode review](../docs/research_log/2026-12-16_11-22-57_axisym_018_review.md): moving the anode 1 mm suppresses the sampled rebound on both frozen-state sequences. Next: one self-consistent longer-gap trajectory at fixed Eapp and nominal dr,dz. Driver accepts a backward-compatible gap_m keyword; existing launchers retain 2.5 mm. No physical validation claim.

[AXISYM-019 geometry review](../docs/research_log/2026-12-16_11-50-44_axisym_019_review.md): the self-consistent longer gap removes the pronounced shared-interval rebound; at 60M electrons matched F differs by -.249158. Next: exploratory geometry-aware reduced coefficient fit, held-out longer-gap and fine numerical scores, no trajectory prediction.

[AXISYM-020 review](../docs/research_log/2026-12-16_12-01-19_axisym_020_review.md): geometry correction improves conditional coefficient scores; fixed k transfers better to longer gap. User prioritizes final electronic and ionic charge. See [charge-observable validation programme](../docs/reports/AXISYMMETRIC_CHARGE_VALIDATION_PLAN.md); next read-only species-resolved budget, no additional trajectory.

[AXISYM-021 charge-budget review](../docs/research_log/2026-12-16_12-19-36_axisym_021_review.md): late-stage projected ionic charge grows more strongly than projected electronic charge; coarse/fine projected total at 35 ns differs by -.471%, but collection incomplete. Next: one bounded 65 ns reference extension, no model fit.

[AXISYM-022 interruption review](../docs/research_log/2026-12-16_12-44-23_axisym_022_review.md): no persisted case, unknown termination cause. Scientific continuation paused for tiny checkpoint/restart and resource-safety validation; old 35 ns evidence remains intact.

[AXISYM-023 hosted checkpoint review](../docs/research_log/2026-12-16_12-51-33_axisym_023_review.md): local memory gate blocked, hosted full suite passed. Next hosted-only streaming NPZ reader validation; no scientific or local execution authorized.

[AXISYM-024 review](../docs/research_log/2026-12-16_12-56-59_axisym_024_review.md): hosted 72-test suite passed. Next hosted validation of provenance-pinned absolute-time restart anchor; original cumulative charge and steps retained. No local run authorized.

[AXISYM-025 review](../docs/research_log/2026-12-16_13-05-55_axisym_025_review.md): hosted anchor regressions passed; next framewise charge diagnostics and optional growth reconstruction, no local execution.

[AXISYM-026 review](../docs/research_log/2026-12-16_13-11-57_axisym_026_review.md): hosted 78-test suite passed; next scalar historical/continuation charge merge and common-endpoint budgets, no local execution.

[AXISYM-027 review](../docs/research_log/2026-12-16_13-16-49_axisym_027_review.md): hosted 82-test suite passed; next protected reference driver with separate import/advance/analysis phases, no local execution authorized.

[AXISYM-028 review](../docs/research_log/2026-12-16_13-31-49_axisym_028_review.md): hosted 91-test suite passed; phase integration and scalar-seam validation before advancement, no local execution authorized.

[AXISYM-030 review](../docs/research_log/2026-12-16_13-39-18_axisym_030_review.md): local-first policy retained, 93-test numerical acceptance reused. AXISYM-031 conditional protected historical import only; zero integration steps.

[AXISYM-031 blocked review](../docs/research_log/2026-12-16_15-37-51_axisym_031_review.md): swap gate failed before any import. AXISYM-032 conditional resource recheck and first protected zero-step import only; thresholds unchanged.

[AXISYM-033 import review](../docs/research_log/2026-12-16_16-22-10_axisym_033_review.md): actual zero-step anchor import verified, one protected 35–35.5 ns continuation interval authorized; resource envelope still to be measured.

[AXISYM-037 review](../docs/research_log/2026-12-16_17-32-43_axisym_037_review.md): protected first interval completed at 35.5 ns, 20 guard tests passed; charge-only verification then conditional five-interval batch to 38 ns.

[AXISYM-040 review](../docs/research_log/2026-12-16_18-15-05_axisym_040_review.md): verified 38 ns charge history; conditional two independently protected batches to 43 ns, collection still unverified.
