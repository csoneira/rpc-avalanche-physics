# RPC Avalanche Physics: integrated research freeze

**Date:** 2026-12-17. **State:** research frozen; integrated development candidate, not an accepted main release. **Proposed first release:** v0.1.0, conditional on exact-candidate validation and successful promotion. The user explicitly requested a full project stop, consolidation, clean documentation and a flexible resumption route, and confirmed Codex is not running. AXISYM-046 is retired without execution. No new scientific task is authorized.

## 1. Scope and provenance

This independent research implementation extends Paulo Fonte's hydrodynamic model (1996, DOI [10.1109/23.502307](https://doi.org/10.1109/23.502307)). See [NOTICE](../../../fonte1996/NOTICE.md) and [citation](../../../fonte1996/CITATION.bib). Preserve original author attribution, experimental source citations and rights. The repository is research software and a literature-data collection, not a validated gas-specific detector simulator.

| Input | Exact commit |
| --- | --- |
| Simulation development | `1fce651386002769a68cc4fe5622c23e43a1b655` |
| Literature staging | `fff1fa7ca407cf5935362cc1947abf2fc4782aab` |
| Common ancestor | `5bf8bb84b32b5ac28978b1e8c2d5b837f145acac` |
| Historical Fonte branch (already incorporated) | `f02d4c2fd4761b377c70af4d611814919f7e9b17` |
| Pre-freeze test | `a61ef06934a28258513746d2131ecce25281f83f` |
| Pre-freeze main | `821087811e8ba9247712fbac53985287dea85b49` |

Complete, nontruncated Git tree comparison: 1185 literature file changes relative to the common ancestor, all under experimental_data, no overlapping divergent changes. Integrate both histories with a two-parent merge commit (nonforced expected-parent publication); retain research branches and original evidence. All 1185 literature blobs are preserved except its README, whose historical isolation instructions are replaced with the integrated freeze status. Original README remains available at the literature parent. No physics source, parameters, raw data, historical scientific report, or digitized numbers are changed. Changes outside literature are freeze documentation, the compact handover and an explicit lightweight release-evidence verifier/CI step.

## 2. Established numerical findings

| Finding | Evidence and scope |
| --- | --- |
| Conservation and accounting | 213 saved scalar observations; 203 qualifying (66/66/71). Maximum instantaneous rate balance residual 5.032e-16. Internal consistency is not model accuracy. |
| Population-only closure inadequate | At 9 kV/cm, 2.5 mm gap, coarse/fine F minima 0.655395/0.652613 at 30 ns and recovery to 0.856229/0.826962 at 32.5 ns. A monotone M3 law fitted early misses recovery; refinement preserves the effect but convergence is incomplete. |
| Electrode geometry matters | Frozen anode-shift controls and independent 3.5 mm trajectory support geometry sensitivity; longer gap endpoint F=0.586172 at 35 ns, not an established asymptote. No isolated microscopic causal decomposition. |
| Geometry-aware descriptive models | Fixed-k and free-k floor plus boundary term improve coefficient transfer on observed N,d. Fixed-k better conditioned and lower long-gap late RMSE; free-k better fine-mesh late RMSE. Neither predicts independently evolved populations or charges yet. |
| Attachment | Effective attachment 0.9501128074 mm^-1 is constant within this synthetic transport parameterization only. Distinguish impact ionization I/P, attachment A/P, reaction (I-A)/P and population (I-A-L)/P. |
| Integrated charge | C1 species-resolved accounting complete; C2 partial at 43 ns. 87 merged scalar rows, 17 suffix frames, 5173 accepted steps. No completed collection or final-charge convergence. |

Key sources: [campaign findings](../AXISYMMETRIC_CAMPAIGN_FINDINGS_2026-12-16.md), [low gain](../AXISYMMETRIC_LOW_GAIN_VERIFICATION.md), [higher gain](../AXISYMMETRIC_HIGHER_GAIN_VERIFICATION.md), [complete alpha figures](../axisymmetric_alpha_figures_2026-12-17/README.md), [full-precision CSV](../axisymmetric_alpha_export_2026-12-16/alpha_history.csv), [charge validation plan](../AXISYMMETRIC_CHARGE_VALIDATION_PLAN.md).

### Representative figures

![All qualifying coefficient branches](../axisymmetric_alpha_figures_2026-12-17/F_population_log.svg)

![Frozen model comparisons](../axisymmetric_alpha_figures_2026-12-17/frozen_models.svg)

![Rate coefficients and collection regime](../axisymmetric_alpha_figures_2026-12-17/rate_coefficients.svg)

All eight SVGs, renderer, numerical diagnostics and manifest are linked in the complete alpha report. Values are from synthetic saved scalar observations, not experimental data. Growth diagnostics stop at 35 ns; continuation to 43 ns was charge-only.

### Final accepted partial reference

| Quantity at 43 ns | Value |
| --- | ---: |
| Electron population | 55.9363518163 million |
| Accumulated electronic signal | 2.1892699606 pC |
| Remaining electronic projection | 0.4451333683 pC |
| Electronic projected total | 2.6344033289 pC |
| Ionic projected total | 23.4769464759 pC |
| Total projected signal | 26.1113498047 pC |

The projected charges assume ideal planar weighting and complete specified collection with no future reaction/lateral escape; no ionic drift waveform. Remaining electron fraction ~0.5923 of sampled peak and remaining/accumulated electron charge ~0.2033 fail the provisional collection conditions. Slow projected-charge change from 38 to 43 ns does not establish final-charge convergence. No extrapolation beyond 43 ns. The three prelaunch resource blocks AXISYM-042/043/044 do not demonstrate solver instability. AXISYM-045 scalar export succeeded; its local plotting gate failed and SVGs were rendered online. AXISYM-046 scalar recovery remains unexecuted and is retired.

## 3. Literature collection

The [literature database](../../../experimental_data/README.md), [worklog](../../../experimental_data/WORKLOG.md), [catalogue](../../../experimental_data/catalogue.csv), [data contract](../../../experimental_data/DATA_CONTRACT.md), [approved overlay gallery](../../../experimental_data/validation_review/README.md) and [paired axis review](../../../experimental_data/validation_review/axis_review/README.md) preserve the full extraction and review history through Phase 52.

| Metric | Recorded state |
| --- | ---: |
| Primary numerical representations (includes published model representations) | 56495 |
| Alternate-source rows | 210 |
| Derived representations | 125 |
| Historical graphical records | 133 |
| Historical direct comparison total | 70 |
| Direct comparisons in Phase 51 filename inventory | 50 |
| Historical graphical files in that inventory | 210 |
| Digitized CSV files in that inventory | 256 |
| Figure groups missing direct comparison by filename | 28 |
| Graphically approved overlay views across 16 publications | 51 |
| Individually graphically validated datasets | 8 |
| Paired axis-review entries | 51 |
| Axis review approved | 51 |
| Scientifically accepted datasets | 0 |

Counts use different definitions and pinned inventories; do not reconcile them by inventing missing figures or treating graphical approval as acceptance. All 51 displayed overlay views were approved by the user; scope and source/display Git blob IDs are in the [decision register](../../../experimental_data/validation_review/decisions.json). Phase 52 numerical-axis reconstructions were subsequently approved in full by the user on 2026-12-17 (Phase 53, 51 paired entries / 78 reconstruction references). See the [final literature review](../../../experimental_data/FINAL_REVIEW.md). Partial extraction, missing native source images, uncertain calibration/context, nonpositive points omitted from logarithmic display and unknown units remain documented. No literature dataset is authorized for quantitative fitting until source/units/selection/uncertainty/observable review and accepted status. Keep experimental observations, published simulations, theory and derived rows separate.

## 4. Verification and version

See [validation ledger](VALIDATION.md), [freeze evidence verifier](../../../tools/verify_freeze_evidence.py) and [changelog](../../../CHANGELOG.md). Historical successful tests refer to specific earlier revisions; exact integrated-candidate CI is a separate gate. The release tag v0.1.0 is proposed, not created in this commit. Promote only after a reviewed non-draft develop-to-test PR passes checks, then verify test and separate test-to-main PR and main checks. No release without actual acceptance. No force pushes, history deletion, local raw evidence imports or new physics.

## 5. Evidence storage and restart

Raw NPZ, original external archives/PDFs and some complete scalar JSONs are outside Git. Their identities and location conventions are preserved in [campaign findings](../AXISYMMETRIC_CAMPAIGN_FINDINGS_2026-12-16.md), [archive inventory](../../coordination/archive_inventory.json) and historical packet/report records. Back up these immutable external artifacts separately. Never silently regenerate or substitute them. The 43 ns report SHA-256 is `70a01df60c9ec0390bbe77a519ec675d39a75831bc17de29a6a24d70f3d19d80`. Local existence and rehashing have not been independently verified in this freeze.

The [roadmap](ROADMAP.md) is deliberately nonbinding. Resume by selecting an objective and explicitly authorizing it; bare continue while IDLE does not start science. Existing packet AXISYM-046 is historical only. No scientific activity is authorized by this report.
