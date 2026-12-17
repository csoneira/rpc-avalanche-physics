# RPC Literature Investigation

| **Continue the RPC avalanche physics literature-benchmark investigation.**<br>****Repository:** [https://github.com/csoneira/rpc-avalanche-physics](https://github.com/csoneira/rpc-avalanche-physics)**<br>****Working branch:** `research/literature-benchmarks`**<br>****Last verified commit:** `720e910a34a552a347fa153e618e8df42b7a6655`**<br>**### 1. Recover the previous investigation**<br>**Access the repository directly through the GitHub integration. Verify the actual current branch HEAD and read the following files:**<br>**- `experimental_data/README.md`**<br>**- `experimental_data/WORKLOG.md`**<br>**- `experimental_data/2026-12-15_rpc-literature-review.md`**<br>**- `experimental_data/2026-12-16_continue-literature-benchmarks.md`**<br>**- `experimental_data/PHASE27.md`**<br>**- `experimental_data/phase27_manifest.json`**<br>**- `experimental_data/lippmann_riegler_2004/surface_extraction_inventory.json`**<br>**Inspect the relevant data contracts, publication catalogue, extraction manifests, original publications and reproduction scripts.**<br>**Treat the current repository state as authoritative. Do not rely exclusively on the archived conversations.**<br>**### 2. Scientific objective**<br>**Continue constructing a comprehensive, reproducible literature database for assessing population-dependent Townsend multiplication models in resistive plate chambers.**<br>**The eventual objective is to compare unsuppressed Townsend multiplication, hard saturation, logistic saturation, Fonte-type rational saturation and generalized rational saturation models involving the electron population N, characteristic saturation population Ns and shape parameter b.**<br>**The database should support investigations of their dependence on electric field, gas composition and gas-gap thickness, including their ability to reproduce experimental charge spectra, mean charges and microscopic avalanche evolution.**<br>**### 3. Continue the extraction campaign**<br>**The previous session completed Phase 27, reporting:**<br>**- 33,088 primary numerical representation rows.**<br>**- 210 separate alternate-source rows.**<br>**- 107 additional derived rows.**<br>**- 91 graphical records.**<br>**- 56 existing PNG comparisons.**<br>**- No scientifically accepted datasets yet.**<br>**Continue from the first unfinished extraction phase.**<br>**The immediate priorities are:**<br>**1. Extract the planar electron-density representation in Figure 20 of Lippmann & Riegler (2004).**<br>**2. Develop a mathematically justified projection-inversion method for the three-dimensional microscopic wireframes in Figures 19–24.**<br>**3. Recover the local effective Townsend coefficient distributions in Figure 23, without confusing projected graphical coordinates with physical coordinates.**<br>**4. Complete the remaining experimental publications, particularly Naumann et al. (2014), Fonte & Peskov (2002), Lopes et al. (2012), Proto, Rigoletti and ECOgas publications.**<br>**5. Search for additional relevant experimental measurements, especially charge spectra and mean total or induced charge versus applied electric field.**<br>**Prioritize genuinely new scientific evidence over redundant graphical representations of already extracted datasets.**<br>**### 4. Extraction methodology**<br>**Maintain the extraction-first strategy agreed upon in the previous session. Comprehensive graphical validation, scientific acceptance and model fitting will occur after the literature extraction campaign is complete.**<br>**For every extraction:**<br>**- Prefer original PDF vector geometry over raster digitization whenever possible.**<br>**- Preserve raw source coordinates, calibration parameters, units, series identities and publication provenance.**<br>**- Generate machine-readable numerical datasets and reproducible extraction scripts.**<br>**- Distinguish experimental measurements, microscopic simulations, analytical predictions and derived quantities.**<br>**- Document unresolved ambiguities, graphical limitations, masked values and potential duplicate evidence.**<br>**- Do not fabricate unavailable data or silently impose uncertain physical interpretations.**<br>**- Perform essential extraction-integrity and numerical-consistency checks, while deferring comprehensive validation.**<br>**If a particular source is inaccessible or cannot be reliably digitized, document the blocker and proceed with the next scientifically valuable accessible source.**<br>**### 5. Repository workflow**<br>**Work entirely online through ChatGPT and the GitHub integration. Do not involve Codex.**<br>**Restrict all modifications to `research/literature-benchmarks`, under `experimental_data/`.**<br>**For each completed extraction phase:**<br>**- Publish the numerical datasets, source metadata, reproduction scripts and extraction manifest.**<br>**- Update the phase report, worklog, README and relevant publication catalogue.**<br>**- Commit the results directly to GitHub.**<br>**- Retrieve and verify the committed artifacts remotely.**<br>**- Report the cumulative extraction status, distinguishing numerical representation rows from independent scientific observations.**<br>**- State the remaining limitations and the next extraction priorities.**<br>**Do not modify, merge or rebase any other branch.**<br>**### 6. Execution**<br>**Begin by recovering and verifying the current remote state, then proceed directly with the highest-priority unfinished extraction tasks.**<br>**Do not merely propose a plan. Perform the scientific and numerical work, publish the results, and verify the resulting GitHub commits.**<br>**Continue the investigation as far as the current session permits.** |
| :--- |

# RPC avalanche physics: continuation of the literature investigation

## 1. Remote repository verification

The GitHub integration confirms that the working branch is exactly at the revision specified in your instructions.

| Parameter | Verified state |
|---|---|
| Repository | `csoneira/rpc-avalanche-physics` |
| Working branch | `research/literature-benchmarks` |
| Initial HEAD | `720e910a34a552a347fa153e618e8df42b7a6655` |
| HEAD discrepancy | None |
| Last completed extraction | Phase 27 |
| Execution agent | ChatGPT, through GitHub |
| Authorized modification scope | `experimental_data/` |

I recovered the two archived conversations, Phase 27 extraction manifest, worklog, README, data contract, publication catalogue and spatial extraction inventory.

The archived, re-rendered Lippmann & Riegler (2004) PDF is also accessible through GitHub, with the expected Git blob identifier `3a32b466335bd698dd766f990eee4a40e5eab0aa`. This permits further extraction from the existing source rather than relying on approximate reconstructions.

### Recovered numerical baseline

| Indicator | Phase 27 baseline |
|---|---:|
| Primary numerical representation rows | 33,088 |
| Separate alternate-source rows | 210 |
| Additional derived rows | 107 |
| Graphical records | 91 |
| Graphical records with existing PNG comparisons | 56 |
| Scientifically accepted datasets | 0 |

These counts describe archived numerical representations, not statistically independent physical observations. That distinction will remain explicit throughout the investigation.

## 2. Phase 28 completed: planar electron-density contours

I extracted the complete planar vector representation of Figure 20 from Lippmann & Riegler (2004), including both time snapshots.

### Operating conditions

| Physical parameter | Value |
|---|---:|
| Gas-gap thickness | 0.3 mm |
| Applied voltage | 2.8 kV |
| Nominal electric field | 93.33 kV/cm |
| Gas mixture | Standard timing RPC mixture |
| Source classification | Microscopic numerical simulation |

### Extraction results

| Quantity | Figure 20(a) | Figure 20(b) |
|---|---:|---:|
| Time (ns) | 0.50 | 0.65 |
| Electron population | 768,610 | 13,130,621 |
| Extracted contour segments | 328 | 575 |
| Closed contour components | 19 | 19 |
| Minimum longitudinal position (mm) | 0.11693 | 0.14041 |
| Maximum longitudinal position (mm) | 0.18523 | 0.25733 |
| Maximum absolute radial extent (mm) | 0.03406 | 0.04781 |

**All 903 extracted contour segments form closed components**, without requiring artificial endpoint merging or interpolation. This is a useful extraction-integrity check.

The corresponding dissertation figure, Figure 7.3, contains matching time and population labels and describes the development of the initially approximately symmetric electron cloud into a more asymmetric distribution under space-charge effects. It should therefore not be counted as independent evidence. ([GSI](https://web-docs.gsi.de/~lippmann/files/Dissertation.pdf#page=148))

### Published numerical datasets

| Artifact | Repository file |
|---|---|
| Figure 20(a), complete contour geometry | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_20a_contour_segments.csv) |
| Figure 20(b), complete contour geometry | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_20b_contour_segments.csv) |
| Electron populations | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_20_snapshot_populations.csv) |
| Figure 20(a), reconstructed contours | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_20a_contour_reconstruction.svg) |
| Figure 20(b), reconstructed contours | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_20b_contour_reconstruction.svg) |
| Reproduction script | [JavaScript](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase28.mjs) |
| Extraction manifest | [JSON](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase28_manifest.json) |
| Phase report | [PHASE28.md](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE28.md) |

### Important scientific limitation

The physical longitudinal and signed radial coordinates have been recovered. However, the numerical density levels of the individual contours are not specified in the inspected source geometry.

Consequently, these data can constrain the **spatial morphology of the avalanche**, but cannot yet provide an absolute electron-density field or density-weighted Townsend coefficient.

### GitHub verification

Phase 28 has been committed and remotely verified.

**Commit:** [1193e925ab8b334b45d0fc1a0bf5345a8aed8a47](https://github.com/csoneira/rpc-avalanche-physics/commit/1193e925ab8b334b45d0fc1a0bf5345a8aed8a47)

All 13 changed files are within the authorized `experimental_data/` directory. The three numerical CSVs were retrieved again from GitHub and their row counts verified. The branch advanced by exactly one commit.

## 3. Phase 29: recovery of local effective Townsend coefficients

**The projection inversion has succeeded for 4,406 of the 5,400 inferred plotting-grid nodes in Figure 23.** This corresponds to 81.59% coverage of the six reconstructed surfaces.

Unlike the earlier extraction of projected coordinates, these datasets contain provisional physically calibrated coordinates and effective Townsend coefficient values.

### 3.1. Mathematical inversion method

The graphical projection is represented by

\[
\mathbf p_{ij}
=
\mathbf p_0
+i\mathbf u_r
+j\mathbf u_z
+\alpha_{\mathrm{eff},ij}\mathbf u_\alpha,
\]

where \(\mathbf p_{ij}\) is the position in PDF coordinates and the three vectors describe the projected radial, longitudinal and Townsend-coefficient axes.

A single projected point does not uniquely determine three physical coordinates. The inversion instead exploits the connectivity of the original vector wireframes.

The method identifies the two projected mesh-edge directions, reconstructs the integer lattice through graph traversal, checks cycle consistency, calibrates the axes from their printed ticks and recovers the effective coefficient from the vertical displacement relative to the calibrated zero-coefficient plane.

Disconnected components are retained only when their placement is unique under the imposed geometric constraints. Occluded and ambiguous nodes remain unresolved.

### 3.2. Numerical results

| Panel | Time (ns) | Electron population | Recovered nodes | Coverage | Minimum \(\alpha_{\rm eff}\) (cm⁻¹) | Maximum \(\alpha_{\rm eff}\) (cm⁻¹) |
|---|---:|---:|---:|---:|---:|---:|
| 23a | 0.95 | 19,690,147 | 710 | 78.9% | −30.3 | 2,241.6 |
| 23b | 1.00 | 30,202,750 | 716 | 79.6% | 12.6 | 2,843.8 |
| 23c | 1.10 | 60,820,147 | 706 | 78.4% | −1,287.5 | 1,768.8 |
| 23d | 1.24 | 23,044,640 | 687 | 76.3% | −1,504.7 | 2,448.9 |
| 23e | 1.31 | 1,858,747 | 762 | 84.7% | −5,956.8 | 1,317.3 |
| 23f | 1.62 | 15,649 | 825 | 91.7% | −1,862.7 | 947.8 |
| **Total** | | | **4,406** | **81.6%** | | |

The reported extrema refer exclusively to the recovered graphical nodes, not necessarily to the extrema of the original microscopic simulation.

### 3.3. Relevance to population-dependent Townsend models

This is a particularly valuable result for the scientific objective of the repository.

The recovered exterior plateaus are approximately \(944–947\ \mathrm{cm^{-1}}\), while the local effective Townsend coefficient becomes strongly negative within portions of the avalanche evolution.

Consider the generalized rational model

\[
\alpha_{\mathrm{eff}}(N)
=
\frac{\alpha_0}
{1+(N/N_s)^b}.
\]

For positive \(\alpha_0\), \(N_s\) and \(b\), this function cannot become negative. Consequently, it cannot reproduce the full local coefficient distribution recovered from Figure 23.

The extracted surfaces also contain simultaneous regions of enhanced and suppressed multiplication. This demonstrates the importance of distinguishing:

- Local microscopic effective Townsend coefficients.
- Electron-density-weighted effective multiplication.
- Phenomenological population-dependent saturation laws.

It does **not** yet establish that the rational saturation model fails as a population-averaged approximation. That assessment requires the electron occupancy and density weighting, which are not recovered from these wireframes.

### 3.4. Extraction integrity

| Diagnostic | Result |
|---|---:|
| Recovered plotting-grid nodes | 4,406 |
| Unresolved nodes | 994 |
| Original projected segments archived separately | 9,364 |
| Nodes recovered from disconnected components | 203 |
| Recovered nodes with negative coefficient estimates | 167 |
| Maximum retained horizontal projection residual | 0.0523 PDF pt |
| Maximum vertical-axis calibration residual | 0.0354 PDF pt |

The 30 × 30 cell-centred plotting lattice is inferred from the graphical geometry. It has not been established as the original microscopic computational mesh.

### 3.5. Published repository artifacts

| Panel | Numerical data | Visual reconstruction |
|---|---|---|
| 23a | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_23a_provisional_nodes.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_23a_provisional_grid.svg) |
| 23b | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_23b_provisional_nodes.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_23b_provisional_grid.svg) |
| 23c | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_23c_provisional_nodes.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_23c_provisional_grid.svg) |
| 23d | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_23d_provisional_nodes.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_23d_provisional_grid.svg) |
| 23e | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_23e_provisional_nodes.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_23e_provisional_grid.svg) |
| 23f | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_23f_provisional_nodes.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_23f_provisional_grid.svg) |

Additional documentation: [Phase 29 report](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE29.md), [mathematical methodology](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/projection_inversion.md), [reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase29.mjs), and [extraction manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase29_manifest.json).

**Committed and verified:** [4baadf41c8c45d364f3916f4b8cc7988608c1df9](https://github.com/csoneira/rpc-avalanche-physics/commit/4baadf41c8c45d364f3916f4b8cc7988608c1df9). All 27 changed files are within the authorized directory. All twelve numerical and raw-coordinate CSV files were retrieved remotely, and their row counts match the extraction manifest.

## 4. Phase 30: additional experimental charge measurements

The investigation has also identified and archived additional explicitly published numerical charge summaries.

| Publication | Gas gap (mm) | Voltage (kV) | Nominal field (kV/cm) | Induced charge (pC) | Classification |
|---|---:|---:|---:|---:|---|
| Ammosov et al. (2004) | 1.2 | ≈7.4 | ≈61.67 | 3.4 | Saturated avalanche |
| Ammosov et al. (2004) | 1.2 | ≈7.4 | ≈61.67 | 400 | Streamer |
| Ikram et al. (2025) | 2.0 | 10.4 | 52.00 | ≈1.8 | Gaussian fitted strip-charge mean |

The Ammosov measurements originate from Table 1 of DESY-04-057. The reported relative charge-distribution widths are 0.9 and 0.6 for avalanche and streamer operation, respectively. These are distribution widths, not uncertainties of the mean. ([lss.fnal.gov](https://lss.fnal.gov/archive/other1/desy-04-057.pdf#page=2))

The Ikram measurement concerns cosmic muons traversing a single-gap RPC operated with the standard CMS gas mixture. A possible duplication with Abhishek et al. (2025) has been identified and documented. ([AIP Publishing](https://aipp.silverchair-cdn.com/article-minimal/3370848), [ResearchGate](https://www.researchgate.net/publication/389690611_A_modular_muon_telescope_for_tomography_and_radiography_applications))

### 4.1. ECOgas gas-mixture metadata

The original published compositions have also been recovered.

| Mixture | R134a (%) | HFO (%) | CO₂ (%) | Isobutane (%) | SF₆ (%) |
|---|---:|---:|---:|---:|---:|
| STD | 95.2 | 0 | 0 | 4.5 | 0.3 |
| ECO2 | 0 | 35 | 60 | 4 | 1 |
| ECO3 | 0 | 25 | 69 | 5 | 1 |

These are auxiliary physical metadata, not additional charge observations. ([Springer](https://link.springer.com/article/10.1140/epjc/s10052-024-12545-8/tables/3))

### 4.2. Additional literature identified

| Publication | Scientific relevance | Status |
|---|---|---|
| Chiodini et al. (2009), *Studies of electron drift velocity and charge spectra in RPC by a UV laser source* | Controlled avalanche initiation and charge spectra | Candidate identified |
| Golovatyuk et al. (2003), *Laser beam studies of RPC behaviour in avalanche mode* | Controlled avalanche multiplication | Candidate identified |
| *Direct measurement of the avalanche charge in a resistive plate chambers detector* (2004) | Direct charge measurements in a 2 mm gas gap | Full numerical extraction pending |
| *Development of eco-friendly gas mixtures for Resistive Plate Chambers* | Mean total charge estimates from current and counting rate | Source located; graphical extraction pending |
| ECOGas@GIF++ (2024), *Performance of thin-RPC detectors for high rate applications with eco-friendly gas mixtures* | Current and rate measurements in a 1.6 mm gas gap | Candidate identified |

These sources expand the experimental extraction queue, particularly for controlled avalanche multiplication and the distinction between induced and total transported charge. ([le.infn.it](https://www.le.infn.it/~chiodini/allow_listing/pdf/14.pdf#page=1), [citeseerx.ist.psu.edu](https://citeseerx.ist.psu.edu/document?doi=c55027214b42859024615bd6780447d4aff6414f&repid=rep1&type=pdf#page=1), [ResearchGate](https://www.researchgate.net/publication/237490207_Direct_measurement_of_the_avalanche_charge_in_a_Resistive_Plate_Chambers_detector), [iris.unito.it](https://iris.unito.it/retrieve/c8f7131d-c9cc-4b69-9ee7-402d65d02f2d/lucaPhDThesis.pdf#page=156), [Springer](https://link.springer.com/article/10.1140/epjc/s10052-024-12907-2))

Phase 30 has been committed and remotely verified: [d6f5baeb17ff07bc9abc3c1e2e710ebe97590292](https://github.com/csoneira/rpc-avalanche-physics/commit/d6f5baeb17ff07bc9abc3c1e2e710ebe97590292).

The complete results are available in [PHASE30.md](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE30.md) and its [extraction manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase30_manifest.json).

---

## 5. Cumulative extraction status

| Metric | Initial: Phase 27 | Current: Phase 30 | Increase |
|---|---:|---:|---:|
| Primary numerical representation rows | 33,088 | **38,402** | **5,314** |
| Alternate-source rows | 210 | 210 | 0 |
| Additional derived rows | 107 | 107 | 0 |
| Graphical records | 91 | **99** | 8 |
| Existing PNG comparisons | 56 | 56 | 0 |
| Scientifically accepted datasets | 0 | 0 | 0 |

The primary numerical database has expanded by **16.06%** during this session.

The increase consists of 903 contour segments, two printed electron populations, 4,406 reconstructed Townsend-coefficient nodes and three experimental charge summaries. The 9,364 separately archived projected segments are excluded from this count to avoid double counting.

These figures must not be interpreted as numbers of independent experimental observations.

## 6. Remaining extraction priorities

| Priority | Task | Current status |
|---:|---|---|
| 1 | Naumann et al. (2014), Figure 7 | Source verified; graphical extraction blocked by image access |
| 2 | Fonte & Peskov (2002), remaining charge spectra and correlations | Pending |
| 3 | Lopes et al. (2012) | Pending |
| 4 | Proto, Rigoletti and ECOgas experimental charge spectra | Partially investigated |
| 5 | Chiodini and Golovatyuk laser-induced measurements | Newly identified |
| 6 | Lippmann & Riegler (2004), Figures 19, 21, 22 and 24 | Projection methodology available; physical inversion pending |
| 7 | Figure 23 unresolved nodes and electron occupancy | 994 nodes unresolved; occupancy unavailable |
| 8 | Comprehensive graphical validation | Deferred |
| 9 | Scientific acceptance and model fitting | Deferred |

### Outstanding limitations and methodological decisions

- Public PDF screenshot retrieval failed for several experimental publications. I did not substitute estimated values from textual descriptions of their plots.
- Figure 20 contour-density levels remain unknown.
- Figure 23 reconstruction depends on the inferred affine projection and cell-centred plotting lattice. Its interpretation as the original simulation mesh is not established.
- The reconstructed SVGs are not independent source-image overlays.
- The numerical extraction logic was executed online, but the standalone reproduction scripts were not independently executed in a separate Node.js environment.
- Negative local effective Townsend coefficients rule out strictly positive functions as complete descriptions of the **local net multiplication coefficient**. They do not rule out models that suppress ionization while retaining a separate attachment term, or appropriately constructed population-averaged models.

## 7. Final verified repository state

| Parameter | Result |
|---|---|
| Branch | `research/literature-benchmarks` |
| Completed phases | 28, 29 and 30 |
| New commits | 3 |
| Changed files | 47 |
| Modifications outside `experimental_data/` | None |
| Other branches modified | None |
| Codex involvement | None |
| Remote HEAD verification | Successful |

**Latest verified commit:**

`d6f5baeb17ff07bc9abc3c1e2e710ebe97590292`

Repository navigation: [Working branch](https://github.com/csoneira/rpc-avalanche-physics/tree/research/literature-benchmarks/experimental_data) · [README](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/README.md) · [Worklog](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/WORKLOG.md) · [Complete session diff](https://github.com/csoneira/rpc-avalanche-physics/compare/720e910a34a552a347fa153e618e8df42b7a6655...d6f5baeb17ff07bc9abc3c1e2e710ebe97590292).

The most substantial scientific achievement of this session is the partial inversion of Figure 23, which establishes a reproducible route from projected microscopic simulation graphics to spatially resolved effective Townsend coefficients. The next session should prioritize independent experimental charge measurements before extending the method to additional, potentially correlated microscopic simulation surfaces.

| **continue** |
| :--- |

# RPC avalanche physics: continuation from Phase 30

The remote branch `research/literature-benchmarks` remains at the expected commit, `d6f5baeb17ff07bc9abc3c1e2e710ebe97590292`. The verified starting point is 38,402 primary numerical representation rows, 210 alternate-source rows and 107 derived rows.

## 1. Experimental literature investigation

Two laser-induced avalanche studies have now been inspected in greater detail. Both are particularly relevant because they reduce the uncertainty associated with the initial position of primary ionization.

| Publication | Relevant observable | Scientific importance |
|---|---|---|
| Chiodini et al. (2009), Fig. 5 | Avalanche pulse-height spectra at 9.7, 9.9 and 10.3 kV | Transition from proportional multiplication to saturation |
| Chiodini et al. (2009), Fig. 6 | Effective Townsend coefficient versus electric field | Independent low-amplification reference |
| Golovatyuk et al. (2003), Fig. 2 | Single-primary-electron amplitude distribution | Controlled initial electron population |
| Golovatyuk et al. (2003), Fig. 3 | Single-electron signal amplitude versus voltage | Multiplication dependence on applied voltage |
| Golovatyuk et al. (2003), Figs. 6–10 | Signal degradation and recovery during irradiation | Separation of avalanche saturation from electrode charging effects |

Chiodini et al. explicitly select approximately exponential pulse-height distributions when determining the effective Townsend coefficient, avoiding distributions already affected by saturation. This experimental distinction is directly relevant to estimating the unsuppressed coefficient \(\alpha_0(E)\) independently of the saturation parameters \(N_s\) and \(b\). ([le.infn.it](https://www.le.infn.it/~chiodini/allow_listing/pdf/14.pdf#page=3), [citeseerx.ist.psu.edu](https://citeseerx.ist.psu.edu/document?doi=c55027214b42859024615bd6780447d4aff6414f&repid=rep1&type=pdf#page=1))

The original page-image retrieval attempts remain unsuccessful. I will therefore distinguish printed numerical parameters from genuinely digitized graphical observations rather than converting approximate search-engine descriptions into experimental data.

## 2. Phase 31 completed: total and prompt charge measurements

### 2.1. Cardarelli et al. (2013): 1 mm RPC

Table 3 of *Performance of RPCs and diamond detectors using a new very fast low noise preamplifier* provides three particularly useful operating conditions at 90% detection efficiency.

| Front-end electronics | Voltage (kV) | Nominal field (kV/cm) | Mean total charge (pC) | Mean half-prompt charge (pC) |
|---|---:|---:|---:|---:|
| SiGe | 5.80 | 58.0 | 2.00 | 0.035 |
| Si | 6.05 | 60.5 | 4.50 | 0.125 |
| Oscilloscope | 6.30 | 63.0 | 8.50 | 0.225 |

These values are direct transcriptions of published numerical results, rather than graphical estimates. ([project-cms-rpc-endcap.web.cern.ch](https://project-cms-rpc-endcap.web.cern.ch/rpc/UpscopeHighEta/RPCDevelopements/Korea/Korea/NewChamber10May2017/Documents/papier-Atlas_electronices.pdf))

Using the authors' description of the signal splitting between the two strip terminations, I additionally calculated:

\[
R_Q=\frac{\langle Q_{\mathrm{tot}}\rangle}
{2\langle Q_{\mathrm{half-prompt}}\rangle}.
\]

| Electric field (kV/cm) | Total/full-prompt charge ratio |
|---:|---:|
| 58.0 | 28.57 |
| 60.5 | 18.00 |
| 63.0 | 18.89 |

These are ratios of means, not means of event-wise charge ratios.

An inconsistency between the thresholds reported in Table 3 and the preceding text has been preserved explicitly in the dataset. The gas composition also remains unconfirmed.

[Published charge dataset](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/cardarelli_et_al_2013/digitized/table_3_working_points.csv) · [Derived charge ratios](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/cardarelli_et_al_2013/derived/table_3_charge_ratios.csv)

### 2.2. Camarri et al. (1998): systematic SF₆ dependence

This publication is particularly relevant to the dependence of saturation on gas composition. The authors investigated a 2 mm bakelite RPC with a tetrafluoroethane/isobutane base mixture and varying SF₆ additions.

| SF₆ (%) | Voltage at 98% efficiency (kV) | Streamer threshold (kV) | Field at streamer threshold (kV/cm) | Approximate avalanche signal charge (pC) |
|---:|---:|---:|---:|---:|
| 0 | 8.80 | 9.00 | 45.0 | 1 |
| 1 | 9.40 | 10.30 | 51.5 | 3 |
| 2 | 9.60 | 10.60 | 53.0 | 3 |
| 5 | 10.30 | 11.20 | 56.0 | 3 |

The streamer threshold corresponds to a streamer fraction of 1%. The three 3 pC values represent a grouped statement in the publication, not three independently quantified means. The authors also report approximately 0.6 pC at full detection efficiency for all four mixtures. ([art.torvergata.it](https://art.torvergata.it/retrieve/e291c0d4-885d-cddb-e053-3a05fe0aa144/NIMA_414_2-3_317.pdf#page=1))

The charge observable is the integrated avalanche signal from the pickup strips, not the total transported gas charge.

[Threshold dataset](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/camarri_et_al_1998/digitized/table_1_and_section_3_thresholds.csv) · [Full-efficiency charge summary](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/camarri_et_al_1998/digitized/section_3_full_efficiency_charge.csv)

## 3. Controlled primary-ionization benchmarks

Chiodini et al. (2009) provide an additional experimentally constrained initial condition for stochastic avalanche modelling:

| Parameter | Reported value |
|---|---:|
| Gas-gap thickness | 2 mm |
| Applied voltage | 10.5 kV |
| Ionization distance from anode | 1.5 mm |
| Mean primary ionizations at full laser transmission | 115 ± 20 |
| Tetrafluoroethane fraction | 94.7% |
| Isobutane fraction | 5.0% |
| SF₆ fraction | 0.3% |
| Approximate peak-voltage-to-avalanche-charge calibration | 4 pC/V |

The last quantity is conditional on the authors' assumptions concerning drift velocity and the weighting factor. It should not be treated as a general conversion between pulse amplitude and integrated induced charge. ([le.infn.it](https://www.le.infn.it/~chiodini/allow_listing/pdf/14.pdf#page=3))

Four published fit-parameter records from Golovatyuk et al. (2003) have also been archived, including single-electron amplitude, drift time and irradiation-dependent signal degradation. Their precise graphical associations remain provisional.

[Chiodini dataset](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/chiodini_et_al_2009/digitized/section_2_laser_ionization_fit.csv) · [Golovatyuk fit parameters](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/golovatyuk_et_al_2003/digitized/printed_fit_boxes.csv)

## 4. Phase 32 completed: systematic gas-gap comparison

Aielli et al. (2016), *Improving the RPC rate capability*, provides a particularly useful cross-gap benchmark under a common gas composition and electrode configuration.

The experimental conditions are:

- Gas mixture: C₂H₂F₄/i-C₄H₁₀/SF₆ = 94.5/5.0/0.5%.
- Electrode material: phenolic high-pressure laminate.
- Electrode thickness: 1.8 mm each.
- Particle source: cosmic rays.
- Gas-gap thicknesses: 0.5, 1 and 2 mm. ([arXiv](https://arxiv.org/pdf/1606.03448))

### 4.1. Total charge measurements

| Gap (mm) | Efficiency (%) | Amplification | Voltage (V) | Nominal field (kV/cm) | Mean total charge (pC) |
|---:|---:|---|---:|---:|---:|
| 2.0 | 90 | No | 10,040 | 50.20 | 19.60 |
| 2.0 | 90 | Yes | 9,660 | 48.30 | 6.50 |
| 1.0 | 90 | No | 6,260 | 62.60 | 9.30 |
| 1.0 | 90 | Yes | 6,010 | 60.10 | 4.90 |
| 0.5 | 77 | No | 4,000 | 80.00 | 4.30 |
| 0.5 | 77 | Yes | 3,780 | 75.60 | 3.05 |

The six total-charge measurements agree between the preprint and journal versions. They have been counted only once. ([arXiv](https://arxiv.org/pdf/1606.03448#page=12))

### 4.2. Effect of front-end amplification

From these measurements, I calculated the reduction in delivered charge at constant gap thickness and detection efficiency.

| Gap (mm) | Operating voltage reduction (V) | Total-charge reduction factor |
|---:|---:|---:|
| 2.0 | 380 | 3.015 |
| 1.0 | 250 | 1.898 |
| 0.5 | 220 | 1.410 |

These results provide useful constraints for subsequently testing whether a common avalanche saturation law can reproduce the measured dependence on gap thickness, electric field and detection threshold.

The comparison between different gaps must nevertheless account for their different efficiencies, primary-ionization statistics and weighting fields.

**Repository outputs:** [Working-point measurements](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/aielli_et_al_2016/digitized/working_points.csv) · [Derived ratios](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/aielli_et_al_2016/derived/working_point_ratios.csv) · [Phase 32 report](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE32.md).

## 5. Updated database status

| Metric | Phase 30 | Phase 32 | Added |
|---|---:|---:|---:|
| Primary numerical representation rows | 38,402 | **38,421** | +19 |
| Alternate-source rows | 210 | 210 | 0 |
| Derived rows | 107 | **113** | +6 |
| Graphical records | 99 | 99 | 0 |
| PNG comparisons | 56 | 56 | 0 |
| Scientifically accepted datasets | 0 | 0 | 0 |

An additional phenomenological charge-deposition model parameter set from Stocco et al. (2025) was archived separately and excluded from the experimental count.

## 6. Repository verification

Both phases have been committed and remotely verified.

| Phase | Commit | Modified files |
|---|---|---:|
| 31 | [`83fe388`](https://github.com/csoneira/rpc-avalanche-physics/commit/83fe3882245f957710196584415601ff59be9103) | 24 |
| 32 | [`8bdf01c`](https://github.com/csoneira/rpc-avalanche-physics/commit/8bdf01c9313ae14bb594180f986b37b8e4e4183c) | 10 |

**Current verified HEAD:** `8bdf01c9313ae14bb594180f986b37b8e4e4183c`

All modifications remain within `experimental_data/` on the designated research branch.

### Outstanding limitations

Original figure-image retrieval continues to fail for several publications. The new numerical records therefore consist of explicit tabulated values, printed summaries and reported fit parameters, rather than newly digitized curves. Possible overlap between the Cardarelli and Aielli experimental campaigns remains unresolved. Reproduction scripts have been archived, but their standalone Node execution has not been independently tested.

## 7. Next extraction priorities

| Priority | Publication | Target |
|---:|---|---|
| 1 | Aielli et al. (2016) | Figs. 7, 9 and 10: prompt charge, ionic charge and their correlation |
| 2 | Camarri et al. (1998) | Figs. 8 and 9: charge distributions and voltage dependence for varying SF₆ |
| 3 | Chiodini et al. (2009) | Figs. 5 and 6: saturation onset and effective Townsend coefficient |
| 4 | Golovatyuk et al. (2003) | Figs. 2 and 3: single-electron avalanche spectra and voltage dependence |
| 5 | Naumann et al. (2014) | Controlled multiplication measurements |
| 6 | Fonte and Peskov (2002) | Remaining experimental charge correlations |

The experimental database now includes matched prompt and total charge measurements, systematic gas-gap comparisons, gas-composition variation and controlled primary-ionization constraints. These complementary observables will be substantially more informative for discriminating saturation models than mean total charge alone.

| **continue** |
| :--- |

# Continuation: Phase 33, spatial space-charge field reconstruction

The repository was verified at the Phase 32 checkpoint, commit `8bdf01c9313ae14bb594180f986b37b8e4e4183c`.

Experimental figure retrieval was attempted again for Aielli et al. (2016), Chiodini et al. (2009) and Naumann et al. (2014). The image-access limitation persists. Consequently, I resumed extraction from the original numerical publication already archived in the repository.

## 1. Lippmann and Riegler (2004), Figure 22

All four projected space-charge field surfaces have been partially inverted directly from the original PDF vector geometry.

| Panel | Time (ns) | Electron population | Recovered spatial nodes | Minimum plotted field (kV/cm) | Maximum plotted field (kV/cm) |
|---|---:|---:|---:|---:|---:|
| 22a | 0.81 | 2,889,257 | 775 | −6.02 | 11.73 |
| 22b | 1.00 | 21,542,574 | 736 | −35.69 | 52.76 |
| 22c | 1.14 | 51,029,179 | 722 | −58.85 | 32.67 |
| 22d | 1.48 | 252,213 | 740 | −68.54 | 0.41 |
| **Total** | | | **2,973** | | |

These are numerical simulation benchmarks, not experimental measurements. The recovered values represent approximately 82.6% of the inferred plotting lattice.

### Important source ambiguity

The publication's caption describes the absolute value of the space-charge field, whereas its graphical axes explicitly contain positive and negative values. I have preserved the signed values as plotted. Interpreting them as a physical field magnitude would be inconsistent with the source geometry.

Furthermore, the publication specifies that the plotted field is set to zero at locations without electrons. Consequently, a plotted zero must not automatically be interpreted as a physically vanishing space-charge field.

## 2. Projection calibration and extraction

The extraction extends the graph-based inversion developed in Phase 29 for the effective Townsend coefficient.

A significant difference is that the radial domain of Figure 22 is wider than that of Figure 23. The labeled radial ticks are interior to the plotting box.

| Parameter | Recovered value |
|---|---:|
| Longitudinal plotting domain | 0–0.3 mm |
| Signed radial plotting domain | Approximately −0.12 to +0.12 mm |
| Inferred plotting lattice | 30 × 30 |
| Total possible nodes | 3,600 |
| Recovered nodes | 2,973 |
| Unresolved nodes | 627 |
| Original projected segments preserved | 6,292 |

The following numerical integrity checks were completed:

| Calibration diagnostic | Maximum residual |
|---|---:|
| Horizontal projection | 0.05392 PDF pt |
| Radial calibration | 0.0001364 mm |
| Field-axis calibration | 0.03543 PDF pt |
| Axis anchor correspondence | 0.06457 PDF pt |

No missing spatial nodes have been interpolated. The original projected coordinates, segment offsets, hidden-line information and coordinate allowances are retained.

## 3. Scientific implications

The reconstructed field surfaces provide complementary information to the effective Townsend coefficient surfaces extracted in Phase 29.

In particular, Figure 22d exhibits a substantial field perturbation despite its relatively small remaining electron population. This is consistent with the physical importance of residual ionic space charge.

This motivates examining the limitations of population-only saturation laws of the form

\[
\alpha_{\mathrm{eff}}=\alpha_0(E)
f\!\left(\frac{N_e}{N_s},b\right).
\]

Such models do not explicitly represent the spatial distributions or historical evolution of the ionic populations. A more general description could require

\[
\alpha_{\mathrm{eff}}
=
\alpha_{\mathrm{eff}}
\left(E,N_e,N_+,N_-,\mathcal G\right),
\]

where \(\mathcal G\) represents the spatial configuration of the avalanche.

This is a physical motivation for further investigation, not yet a quantitative rejection of the Fonte or logistic saturation models. In particular, Figure 22 and Figure 23 cannot be combined directly because their populations, radial domains and snapshot histories are not demonstrably identical.

## 4. Repository artifacts

| Panel | Numerical data | Original projected geometry | Reconstruction |
|---|---|---|---|
| 22a | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_22a_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_22a_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_22a_provisional_grid.svg) |
| 22b | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_22b_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_22b_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_22b_provisional_grid.svg) |
| 22c | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_22c_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_22c_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_22c_provisional_grid.svg) |
| 22d | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_22d_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_22d_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_22d_provisional_grid.svg) |

Supporting documentation:

- [Phase 33 scientific report](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE33.md)
- [Extraction manifest and calibration parameters](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase33_manifest.json)
- [Reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase33.mjs)
- [Updated spatial extraction inventory](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/surface_extraction_inventory.json)

## 5. Updated database status

| Metric | Phase 32 | Phase 33 |
|---|---:|---:|
| Primary numerical representation rows | 38,421 | **41,394** |
| Alternate-source rows | 210 | 210 |
| Derived rows | 113 | 113 |
| Graphical records | 99 | **103** |
| Existing PNG comparisons | 56 | 56 |
| Scientifically accepted datasets | 0 | 0 |

The 6,292 additional raw projected segments are stored separately and excluded from the primary representation count.

**Verified remote commit:** [`7f6d44140841711e6d34f6d465885611b80f28d6`](https://github.com/csoneira/rpc-avalanche-physics/commit/7f6d44140841711e6d34f6d465885611b80f28d6).

All 21 modified files are within `experimental_data/`. No other branch was modified.

## 6. Remaining extraction priorities

The remaining spatial surfaces are now:

| Figure | Observable | Panels | Status |
|---|---|---:|---|
| 19 | Electron density | 6 | Pending inversion |
| 20 | Electron density contours | 2 | Geometry extracted; density levels unknown |
| 21 | Net ionic density | 6 | Pending inversion |
| 22 | Space-charge field | 4 | Partially inverted |
| 23 | Effective Townsend coefficient | 6 | Partially inverted |
| 24 | Radial space-charge field | 4 | Pending inversion |

Figure 21 is particularly important for investigating avalanche-history dependence, while Figure 24 provides complementary information about radial field effects.

The current limitations remain explicit: the plotting lattice is inferred rather than the original simulation mesh, electron occupancy is unknown, the signed-field interpretation requires clarification, and the SVG reconstructions have not undergone independent visual validation. The extraction logic was executed online, but standalone Node reproduction was not independently tested. No model fitting or scientific acceptance has been performed.

| **continue** |
| :--- |

# Phase 34: radial space-charge field reconstruction

The Phase 33 checkpoint was verified, and the extraction has been extended to all four panels of Figure 24 from Lippmann and Riegler (2004), *Space charge effects in resistive plate chambers*.

## 1. Numerical extraction results

The radial component of the space-charge field, \(E_r\), has been reconstructed directly from the original PDF vector geometry.

| Panel | Time (ns) | Electron population | Recovered nodes | Minimum \(E_r\) (kV/cm) | Maximum \(E_r\) (kV/cm) |
|---|---:|---:|---:|---:|---:|
| 24a | 0.81 | 3,045,683 | 758 | −10.585 | 14.760 |
| 24b | 1.00 | 22,731,823 | 714 | −27.153 | 43.567 |
| 24c | 1.10 | 46,929,166 | 702 | −12.839 | 57.846 |
| 24d | 1.57 | 12,128 | 854 | −3.762 | 12.998 |
| **Total** | | | **3,028** | | |

Approximately **84.1% of the inferred spatial plotting lattice** has been recovered. An additional 6,108 original projected segments have been archived separately.

The physical coordinate calibration gives a longitudinal domain of 0–0.3 mm and a signed radial plotting domain of approximately −0.12 to +0.12 mm.

## 2. Radial antisymmetry verification

For an axisymmetric field represented across a signed radial cross-section, the expected relation is

\[
E_r(-r,z)=-E_r(r,z).
\]

This provides an additional consistency check on the reconstructed coordinates and field values.

For every recovered pair of mirrored plotting nodes, I calculated the residual

\[
\epsilon_{\mathrm{sym}}(r,z)
=
E_r(r,z)+E_r(-r,z).
\]

| Panel | Recovered mirror pairs | Nonbaseline pairs | Maximum absolute residual (kV/cm) |
|---|---:|---:|---:|
| 24a | 339 | 15 | 0.0571 |
| 24b | 307 | 27 | 0.1544 |
| 24c | 305 | 9 | 0.1954 |
| 24d | 419 | 15 | 0.0543 |
| **Total** | **1,370** | **66** | **0.1954** |

All 1,370 recovered pairs satisfy the antisymmetry relation within their combined graphical coordinate allowances.

However, only 66 pairs contain a field value exceeding the individual coordinate allowance. The remaining pairs are approximately zero. This limits the strength of the verification in high-field regions.

Importantly, **antisymmetry was not imposed during extraction**, nor was it used to reconstruct missing nodes. The asymmetric recovered extrema must therefore not be interpreted as physical violations of axisymmetry.

## 3. Numerical calibration accuracy

| Diagnostic | Maximum residual |
|---|---:|
| Horizontal projection | 0.05765 PDF pt |
| Radial coordinate calibration | 0.000148 mm |
| Field-axis calibration | 0.03576 PDF pt |
| Axis anchor correspondence | 0.06425 PDF pt |

The inferred plotting lattice consists of 30 × 30 cell-centred nodes per panel. Of the 3,600 possible nodes, 572 remain unresolved.

No interpolation, extrapolation or symmetry-based filling has been performed.

## 4. Important scientific finding: different avalanche histories

The population labels provide direct evidence that Figures 22 and 24 cannot be combined merely by matching their time coordinates.

| Time (ns) | Figure 22 population | Figure 24 population |
|---|---:|---:|
| 0.81 | 2,889,257 | 3,045,683 |
| 1.00 | 21,542,574 | 22,731,823 |

Consequently, these figures do not represent demonstrably identical avalanche configurations.

It would be scientifically unjustified to combine their reconstructed fields into a single vector field or calculate a corresponding local effective Townsend coefficient without additional information.

Another particularly interesting observation is that Figure 24d retains a radial field reaching approximately 13 kV/cm when only 12,128 electrons remain. This provides further motivation for investigating residual ionic space charge and avalanche-history dependence in reduced-order saturation models.

## 5. Repository artifacts

| Panel | Numerical data | Raw vector geometry | Reconstruction |
|---|---|---|---|
| 24a | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_24a_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_24a_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_24a_provisional_grid.svg) |
| 24b | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_24b_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_24b_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_24b_provisional_grid.svg) |
| 24c | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_24c_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_24c_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_24c_provisional_grid.svg) |
| 24d | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_24d_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_24d_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_24d_provisional_grid.svg) |

Supporting files are available in the [Phase 34 report](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE34.md), [extraction manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase34_manifest.json) and [reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase34.mjs).

## 6. Cumulative database status

| Metric | Phase 33 | Phase 34 | Increase |
|---|---:|---:|---:|
| Primary numerical representation rows | 41,394 | **44,422** | 3,028 |
| Alternate-source rows | 210 | 210 | 0 |
| Derived rows | 113 | 113 | 0 |
| Graphical records | 103 | **107** | 4 |
| PNG comparisons | 56 | 56 | 0 |
| Scientifically accepted datasets | 0 | 0 | 0 |

## 7. Remaining spatial extraction

| Figure | Physical observable | Panels | Status |
|---|---|---:|---|
| 19 | Electron density | 6 | Pending |
| 20 | Electron density contours | 2 | Geometry recovered |
| 21 | Net ionic density | 6 | Pending |
| 22 | Space-charge field | 4 | Partially inverted |
| 23 | Effective Townsend coefficient | 6 | Partially inverted |
| 24 | Radial space-charge field | 4 | Partially inverted |

The next priority is Figure 19, followed by Figure 21. Their density distributions are particularly relevant to investigating whether the instantaneous electron population is sufficient to characterize saturation.

The outstanding limitations remain: the plotting mesh is inferred, electron occupancy is unknown, and the publication explicitly masks fields at electron-empty locations. The reconstructions have not undergone independent visual validation. Standalone Node execution remains untested. Experimental source-image retrieval was not retried during this phase.

## 8. GitHub verification

**Phase 34 successfully committed and remotely verified.**

- Branch: `research/literature-benchmarks`
- Commit: [`7b753a490c39ada4e62f2ed0094ebbbceea189ed`](https://github.com/csoneira/rpc-avalanche-physics/commit/7b753a490c39ada4e62f2ed0094ebbbceea189ed)
- Modified files: 21
- Modifications outside `experimental_data/`: 0
- Other branches modified: 0

No model fitting or scientific acceptance has been performed.

| **continue** |
| :--- |

# Phase 35: electron-density distribution reconstruction

The Phase 34 repository checkpoint was verified at commit `7b753a490c39ada4e62f2ed0094ebbbceea189ed`. I have extended the spatial extraction to all six panels of Figure 19 of Lippmann and Riegler (2004).

## 1. Electron-density evolution

The original source specifies a 0.3 mm timing RPC operated at 2.8 kV, filled with the standard timing gas mixture. The avalanche starts from a single electron at \(r=z=0\).

| Panel | Time (ns) | Electron population | Recovered nodes | Maximum recovered density (a.u.) |
|---|---:|---:|---:|---:|
| 19a | 1.00 | 22,083,969 | 773 | 60,591 |
| 19b | 1.05 | 38,260,973 | 874 | 209,230 |
| 19c | 1.19 | 32,774,968 | 796 | 52,133 |
| 19d | 1.29 | 8,736,025 | 797 | 185,662 |
| 19e | 1.38 | 1,134,153 | 808 | 1,487 |
| 19f | 1.52 | 50,399 | 855 | 102.58 |
| **Total** | | | **4,903** | |

The extraction recovers **90.8% of the inferred plotting lattice**, making Figure 19 the most complete spatial reconstruction obtained so far.

The source uses arbitrary density units. The numerical axis multipliers have been recovered explicitly: \(10^4\) for panels a–d, \(10^2\) for panel e, and unity for panel f. These values must not be interpreted as absolute electron number densities in \(\mathrm{mm}^{-3}\) or \(\mathrm{cm}^{-3}\).

## 2. Spatial calibration and numerical accuracy

| Parameter | Value |
|---|---:|
| Longitudinal domain | 0–0.3 mm |
| Signed radial domain | Approximately ±0.12 mm |
| Inferred lattice per panel | 30 × 30 |
| Total possible nodes | 5,400 |
| Recovered nodes | 4,903 |
| Unresolved nodes | 497 |
| Original projected segments preserved | 10,115 |

The numerical calibration residuals are consistent with those obtained in previous phases.

| Diagnostic | Maximum residual |
|---|---:|
| Horizontal projection | 0.05595 PDF pt |
| Radial calibration | 0.000147 mm |
| Density-axis calibration | 0.03256 PDF pt |
| Axis anchor correspondence | 0.06310 PDF pt |

Small negative density coordinates resulting from graphical precision have been preserved. None exceeds its corresponding coordinate allowance. They do not constitute evidence of physically negative electron densities.

## 3. Radial symmetry verification

Unlike the radial electric field, an axisymmetric electron-density distribution should satisfy

\[
n_e(-r,z)=n_e(r,z).
\]

I evaluated this relation independently after the reconstruction.

| Panel | Recovered mirror pairs | Nonbaseline pairs | Pairs satisfying coordinate allowance |
|---|---:|---:|---:|
| 19a | 330 | 24 | 330 |
| 19b | 424 | 63 | 424 |
| 19c | 346 | 18 | 346 |
| 19d | 352 | 19 | 352 |
| 19e | 368 | 24 | 368 |
| 19f | 408 | 29 | 408 |
| **Total** | **2,228** | **177** | **2,228** |

All recovered mirror pairs satisfy reflection symmetry within the declared graphical allowances. No symmetry constraint was imposed during inversion, and no missing nodes were reconstructed using their mirrored counterparts.

## 4. Relevance to avalanche saturation models

These distributions provide spatial information that is absent from conventional population-dependent saturation laws,

\[
\frac{dN_e}{dz}
=
\alpha_0(E)N_e
f\left(\frac{N_e}{N_s},b\right).
\]

Two avalanches with the same electron population can potentially generate different space-charge fields because of differences in their longitudinal and radial density distributions.

The reconstructed density profiles could eventually help investigate extensions involving effective avalanche dimensions, such as

\[
N_s=N_s(E,\sigma_r,\sigma_z),
\]

or an effective charge-density dependence,

\[
\alpha_{\mathrm{eff}}
=
\alpha_0(E)\,
f\left(\frac{N_e}{V_{\mathrm{eff}}},E\right).
\]

These are candidate modelling hypotheses, not conclusions established by the current extraction.

Absolute density normalization remains unknown, and the recovered lattice is incomplete. Moreover, common normalization between panels has not been independently established. Consequently, I have not calculated absolute density integrals or inferred avalanche volumes from these data.

## 5. Repository artifacts

| Panel | Numerical data | Original projected geometry | Reconstruction |
|---|---|---|---|
| 19a | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_19a_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_19a_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_19a_provisional_grid.svg) |
| 19b | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_19b_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_19b_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_19b_provisional_grid.svg) |
| 19c | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_19c_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_19c_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_19c_provisional_grid.svg) |
| 19d | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_19d_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_19d_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_19d_provisional_grid.svg) |
| 19e | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_19e_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_19e_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_19e_provisional_grid.svg) |
| 19f | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_19f_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_19f_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_19f_provisional_grid.svg) |

Supporting documentation:

- [Phase 35 scientific report](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE35.md)
- [Extraction manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase35_manifest.json)
- [Reproducible extraction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase35.mjs)

## 6. Cumulative database status

| Metric | Phase 34 | Phase 35 | Increase |
|---|---:|---:|---:|
| Primary numerical representation rows | 44,422 | **49,325** | 4,903 |
| Alternate-source rows | 210 | 210 | 0 |
| Derived rows | 113 | 113 | 0 |
| Graphical records | 107 | **113** | 6 |
| PNG comparisons | 56 | 56 | 0 |
| Scientifically accepted datasets | 0 | 0 | 0 |

## 7. Remaining spatial extraction

| Figure | Observable | Status |
|---|---|---|
| 19 | Electron density | Partially inverted |
| 20 | Electron density contours | Geometry recovered |
| **21** | **Net ionic density** | **Pending; next priority** |
| 22 | Space-charge field | Partially inverted |
| 23 | Effective Townsend coefficient | Partially inverted |
| 24 | Radial space-charge field | Partially inverted |

Figure 21 is the remaining untreated spatial wireframe figure. Its net ionic density distributions will be particularly relevant to investigating avalanche-history dependence and the persistence of space charge after electron collection.

## 8. GitHub verification

**Phase 35 committed successfully.**

| Parameter | Verified result |
|---|---|
| Branch | `research/literature-benchmarks` |
| Commit | [`0872aa817c2817d599214090c0acea56f0b42096`](https://github.com/csoneira/rpc-avalanche-physics/commit/0872aa817c2817d599214090c0acea56f0b42096) |
| Modified files | 27 |
| Modifications outside `experimental_data/` | 0 |
| Other branches modified | 0 |

The remote HEAD and commit scope were independently verified. The extraction and numerical integrity checks executed successfully before committing. Exhaustive post-commit file-by-file retrieval exceeded the connector's tool-call limit. Standalone Node execution and independent visual validation remain pending.

No scientific acceptance or model fitting has been performed.

| **lets keep going, please** |
| :--- |

# Phase 36: net ionic density reconstruction

The remaining spatial wireframe figure from Lippmann and Riegler (2004) has now been extracted. All five wireframe figures, Figures 19 and 21–24, have undergone partial spatial inversion.

## 1. Net ionic density evolution

Figure 21 explicitly defines its observable as the difference between positive-ion and negative-ion densities:

\[
n_{\mathrm{ion,net}}(r,z,t)
=
n_+(r,z,t)-n_-(r,z,t).
\]

The original simulation corresponds to a timing RPC operated at 2.8 kV, with an avalanche initiated by a single electron at \(r=z=0\).

| Panel | Time (ns) | Remaining electrons | Recovered nodes | Maximum net ionic density (a.u.) |
|---|---:|---:|---:|---:|
| 21a | 0.71 | 1,137,675 | 788 | 10,567 |
| 21b | 0.81 | 4,350,748 | 750 | 20,620 |
| 21c | 1.05 | 47,999,684 | 875 | 304,912 |
| 21d | 1.14 | 44,775,867 | 738 | 82,021 |
| 21e | 1.24 | 16,629,278 | 685 | 42,029 |
| 21f | 1.95 | **1** | 658 | **42,230** |
| **Total** | | | **4,494** | |

The reconstruction recovers 83.2% of the inferred plotting lattice. An additional 9,236 original projected segments have been archived.

## 2. Particularly important result: persistence of ionic space charge

Panel 21f is highly relevant to the investigation of avalanche saturation.

At \(t=1.95\) ns, the source reports only **one remaining electron**, yet the reconstructed net ionic density remains substantially nonzero. Specifically, 99 recovered spatial nodes have positive density values exceeding their graphical coordinate allowances.

This establishes, within the published numerical simulation, that the instantaneous electron population does not uniquely characterize the complete space-charge state.

Consider the conventional reduced-order model:

\[
\frac{dN_e}{dz}
=
N_e\alpha_0(E)
f\left(\frac{N_e}{N_s},b\right).
\]

A population-dependent suppression function alone generally cannot distinguish a newly initiated avalanche containing one electron from a late-stage avalanche containing one electron surrounded by residual ionic charge.

A possible extension would introduce a separate dynamical state representing ionic accumulation and transport. This is a modelling hypothesis motivated by the published result, not a quantitative demonstration that the Fonte model fails in its intended operating regime.

## 3. Calibration and numerical verification

| Parameter | Result |
|---|---:|
| Longitudinal plotting domain | 0–0.3 mm |
| Signed radial plotting domain | Approximately ±0.12 mm |
| Inferred lattice per panel | 30 × 30 |
| Total possible nodes | 5,400 |
| Recovered nodes | 4,494 |
| Unresolved nodes | 906 |
| Maximum horizontal projection residual | 0.05760 PDF pt |
| Maximum radial calibration residual | 0.000147 mm |
| Maximum density-axis calibration residual | 0.03214 PDF pt |

The original density-axis multipliers have been preserved:

- Panels 21a, 21b and 21e: \(10^3\).
- Panels 21c, 21d and 21f: \(10^4\).

The density units remain arbitrary, with unknown absolute normalization.

An apparent typographical inconsistency was identified in the vertical axis of panel 21b, where the value 10 appears twice. The inconsistent label was excluded from calibration. The remaining labeled ticks support an affine calibration consistent with the excluded position representing 15. This interpretation has been documented rather than silently correcting the publication.

## 4. Radial symmetry verification

The expected reflection symmetry for an axisymmetric ionic density is

\[
n_{\mathrm{ion,net}}(-r,z)
=
n_{\mathrm{ion,net}}(r,z).
\]

| Panel | Recovered mirror pairs | Nonbaseline pairs | Pairs within numerical allowance |
|---|---:|---:|---:|
| 21a | 340 | 14 | 340 |
| 21b | 304 | 17 | 304 |
| 21c | 425 | 82 | 425 |
| 21d | 288 | 37 | 288 |
| 21e | 260 | 25 | 260 |
| 21f | 254 | 18 | 254 |
| **Total** | **1,871** | **193** | **1,871** |

All recovered pairs satisfy the reflection-symmetry test within the declared graphical allowances. Symmetry was not imposed during extraction, and no missing nodes were filled.

## 5. Consolidated spatial benchmark database

The completion of Phase 36 represents an important milestone in the extraction of the 2004 publication.

| Figure | Physical observable | Panels | Recovered spatial nodes | Coverage |
|---|---|---:|---:|---:|
| 19 | Electron density | 6 | 4,903 | 90.8% |
| 21 | Net ionic density | 6 | 4,494 | 83.2% |
| 22 | Space-charge field | 4 | 2,973 | 82.6% |
| 23 | Local effective Townsend coefficient | 6 | 4,406 | 81.6% |
| 24 | Radial space-charge field | 4 | 3,028 | 84.1% |
| **Total** | | **26** | **19,804** | **84.6%** |

In addition, Figure 20 provides 903 calibrated electron-density contour segments, although its numerical density levels remain unknown.

The spatial database therefore contains complementary information on:

- Electron multiplication and spatial distribution.
- Residual positive and negative ionic charge.
- Electric-field deformation.
- Local effective Townsend coefficients.
- Radial electric-field components.

These quantities must remain separate until corresponding avalanche histories and normalization conventions can be established.

## 6. Repository artifacts

| Panel | Numerical data | Raw vector geometry | Reconstruction |
|---|---|---|---|
| 21a | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_21a_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_21a_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_21a_provisional_grid.svg) |
| 21b | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_21b_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_21b_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_21b_provisional_grid.svg) |
| 21c | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_21c_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_21c_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_21c_provisional_grid.svg) |
| 21d | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_21d_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_21d_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_21d_provisional_grid.svg) |
| 21e | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_21e_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_21e_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_21e_provisional_grid.svg) |
| 21f | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/digitized/figure_21f_provisional_nodes.csv) | [CSV](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/raw/figure_21f_projected_segments.csv) | [SVG](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/lippmann_riegler_2004/validation/figure_21f_provisional_grid.svg) |

The [Phase 36 report](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/PHASE36.md), [extraction manifest](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/phase36_manifest.json) and [reproduction script](https://github.com/csoneira/rpc-avalanche-physics/blob/research/literature-benchmarks/experimental_data/scripts/reproduce_phase36.mjs) are also available.

## 7. Overall database status

| Metric | Phase 35 | Phase 36 |
|---|---:|---:|
| Primary numerical representation rows | 49,325 | **53,819** |
| Alternate-source rows | 210 | 210 |
| Derived rows | 113 | 113 |
| Graphical records | 113 | **119** |
| PNG comparisons | 56 | 56 |
| Scientifically accepted datasets | 0 | 0 |

## 8. Next research priorities

With the spatial wireframe extraction completed, I recommend shifting the emphasis back towards experimental evidence and preparing a consolidated inventory of the available benchmarks.

| Priority | Task |
|---:|---|
| 1 | Recover experimental charge spectra and charge-versus-field curves from remaining publications. |
| 2 | Identify additional original numerical datasets in the archived publications. |
| 3 | Consolidate datasets by gas composition, gap thickness, electric field and charge definition. |
| 4 | Identify potentially duplicated experimental and numerical observations across publications. |
| 5 | Develop a benchmark matrix specifying which observables constrain \(\alpha_0\), \(N_s\), \(b\) and alternative saturation mechanisms. |
| 6 | Subsequently conduct independent digitization validation and scientific acceptance. |

In particular, the distinction between local effective Townsend coefficients, population-averaged multiplication and measured induced charge will be essential for a physically meaningful comparison of the saturation models.

## 9. GitHub verification

**Phase 36 successfully committed and remotely verified.**

| Parameter | Result |
|---|---|
| Branch | `research/literature-benchmarks` |
| Commit | [`e1f58f5f4e30bd48049d2ce14255f2531bd9c182`](https://github.com/csoneira/rpc-avalanche-physics/commit/e1f58f5f4e30bd48049d2ce14255f2531bd9c182) |
| Modified files | 27 |
| Modifications outside `experimental_data/` | 0 |
| Other branches modified | 0 |

All six newly published numerical CSV files were retrieved from GitHub after committing, and their row counts were verified.

The remaining limitations are the incomplete inferred plotting meshes, unknown absolute density normalization, the panel 21b labeling inconsistency, pending independent visual validation and untested standalone Node execution. Experimental figure-image retrieval remains unresolved and was not retried during this phase.

No model fitting or scientific acceptance has been performed.
