# Literature benchmark database

Independent research workstream for comparing reduced-order avalanche space-charge laws with measurements and published numerical simulations. Motivated by P. Fonte, *Timing RPCs: 25 years*, RPC2024, slide 32 ([conference slides](https://indico.global/event/6191/contributions/51306/attachments/25791/44533/P.Fonte%20tRPC%20RPC2024.pdf)).

## Coordination and freeze

Integrated into develop on 2026-12-17 at the user's request, preserving the complete staging history at `fff1fa7ca407cf5935362cc1947abf2fc4782aab` (original fork `5bf8bb84b32b5ac28978b1e8c2d5b837f145acac`). This collection is frozen, not a second coordination authority. The historical branch is retained for immutable provenance; its inherited CONTINUATION is not executable. The sole live handover is [root CONTINUATION](../CONTINUATION.md) on origin/develop. Follow the [freeze report](../docs/reports/project_freeze_2026-12-17/README.md), [roadmap](../docs/reports/project_freeze_2026-12-17/ROADMAP.md) and [validation ledger](../docs/reports/project_freeze_2026-12-17/VALIDATION.md). No extraction, fitting, scientific acceptance or simulation is currently authorized. See the [final literature review](FINAL_REVIEW.md) for the frozen status and review links. All historical numerical, source and graphical evidence is unchanged. User graphical approval does not imply scientific acceptance; all 51 displayed numerical-axis comparisons are now user-approved. Resume only after a new user objective.

## Priority hierarchy

1. Experimental: mean charge vs field/voltage, charge spectra, prompt/ionic/total correlations, controlled single-primary avalanches.
2. Numerical: published effective multiplication vs population, complete trajectories (including recovery and attachment), charge-vs-field and cross-gap predictions.
3. Independent gas transport: effective ionization, attachment, drift velocity, diffusion when available; prefer original tables/repositories.

[Catalogue](catalogue.csv) preserves the ten initial targets (initial_order 1–10), additional candidate figures, Lopes leads and transport inputs. P1 = early/high-value; P2 = subsequent. Every candidate is **unverified** until its original paper/panel is inspected. [Phase 01](PHASE01.md) records provisional extracted data and the next figure queue.

## Layout (one directory per publication)

```
experimental_data/<paper_id>/
  README.md
  metadata.json
  original_paper.pdf
  figures/
  digitized/
  validation/
  scripts/
```

The user authorizes redistribution but has chosen to retain heavy original PDFs locally. The repository stores numerical data, raw coordinates, calibration records, scripts, hashes and review notes. Original PDFs, extracted panel images and overlays may be stored locally in the same paper-ID layout. The single existing identical PDF in the branch is retained. The uploaded originals are not guaranteed to remain accessible in future conversations; use the recorded hashes to recover exact source versions. Never substitute missing source material or claim an unverified upload.

## Workflow

1. Recover original PDF or numerical source; verify citation, panel, legend, axes, units, charge definition, event selection and metadata; record SHA-256 and rights.
2. Check existing archives before redigitizing. Keep old evidence immutable and distinguish historical data from newly reviewed values.
3. Prefer original numerical data; otherwise extract vector paths or high-resolution raster panel. Calibrate axes (linear/log), retain calibration references and pixel or vector coordinates. Separate markers, fit curves, simulations and experimental observations; preserve each series.
4. Save raw extraction, script/configuration, reconstructed overlay, residual calibration and digitization uncertainty. Preserve experimental uncertainty separately. For spectra retain bin edges and normalization; avoid treating densely overlapping scatter as exact event data. Keep unknown fields null, not zero.
5. Verify independently against source and document reviewer, date, limits and exclusions. Mark accepted only after source, units, calibration and overlay checks; record any actual publication blocker and source hashes; do not claim a missing artifact has been committed.
6. Only accepted series may enter fits. Identify calibration vs holdout splits before fitting; do not treat simulated predictions as experimental data. Avoid duplicate data across publications. Fit common physical inputs and compare observables with matching weighting field, charge definition, rate, threshold and geometry.

See [data contract](DATA_CONTRACT.md) and [archive leads](ARCHIVE_LEADS.md).

## Current extraction checkpoint

[Phase 28](PHASE28.md): calibrated Fig.20 contour geometry (903 segments) and two printed populations; density levels unknown. 33993 primary representation rows, 210 alternate-source rows, 107 derived rows, 93 graphical records and 56 existing PNG comparisons; no accepted datasets. See [projection inversion specification](lippmann_riegler_2004/projection_inversion.md).

## Phase 29 checkpoint

[Phase 29](PHASE29.md): 4406 provisional Figure 23 plotting nodes with local effective Townsend coefficients, plus 9364 raw projected segments excluded from primary count. Partial inversion only, occupancy unknown. Cumulative 38399 primary representations, 210 alternate-source rows, 107 derived rows, 99 graphical records, 56 existing PNG comparisons; no accepted datasets.

## Phase 30 checkpoint

[Phase 30](PHASE30.md): three additional published charge summaries (two avalanche-relevant, one streamer comparator); three auxiliary ECOgas mixture compositions not counted. Cumulative 38402 primary representations, 210 alternate, 107 derived, 99 graphical records and 56 existing PNG comparisons. Remaining experimental figure extraction and source-image access blockers documented; no scientific acceptance or fits.

## Phase 31 checkpoint

[Phase 31](PHASE31.md): 13 new printed experimental representation rows, including total/half-prompt working points, SF6 thresholds and laser fit parameters; 3 derived ratios of means and one auxiliary model parameter set. Cumulative 38415 primary, 210 alternate, 110 derived, 99 graphical records, 56 PNG comparisons, no accepted datasets. Source-image retrieval blockers remain.

## Phase 32 checkpoint

[Phase 32](PHASE32.md): six cross-gap working points from Aielli 2016, matched across journal tables; three derived ratios. Cumulative 38421 primary, 210 alternate, 113 derived, 99 graphical records, 56 PNG comparisons, zero accepted. Preprint duplicates excluded; image retrieval blocked.

## Phase 33 checkpoint

[Phase 33](PHASE33.md): 2973 provisional Fig.22 field plotting nodes, 6292 raw segments excluded from primary count. Signed axis values preserved; caption absolute-value ambiguity and electron-empty zero mask documented. Cumulative 41394 primary, 210 alternate, 113 derived, 103 graphical records, 56 PNG comparisons, zero accepted. Experimental source-image blockers persist.

## Phase 34 checkpoint

[Phase 34](PHASE34.md): 3028 provisional Fig.24 radial-field plotting nodes, 6108 raw segments excluded from primary count. Mirror-pair diagnostic without symmetry filling; electron-empty zero mask and differing histories documented. Cumulative 44422 primary, 210 alternate, 113 derived, 107 graphical records, 56 PNG comparisons, zero accepted.

## Phase 35 checkpoint

[Phase 35](PHASE35.md): 4903 provisional Fig.19 electron-density plotting nodes, 10115 raw segments excluded from primary count. Source multipliers preserved, arbitrary units, unknown absolute normalization. Mirror-pair diagnostic without symmetry filling. Cumulative 49325 primary, 210 alternate, 113 derived, 113 graphical records, 56 PNG comparisons, zero accepted.

## Phase 36 checkpoint

[Phase 36](PHASE36.md): 4494 provisional Fig.21 net ionic density plotting nodes, 9236 raw segments excluded from primary count. Source multipliers preserved, arbitrary units, unknown absolute normalization. Mirror-pair diagnostic without symmetry filling; duplicated 21b tick documented. All five spatial wireframe figures now partially inverted. Cumulative 53819 primary, 210 alternate, 113 derived, 119 graphical records, 56 PNG comparisons, zero accepted.

## Phase 37 checkpoint

[Phase 37](PHASE37.md): six CMS double-gap efficiency working points and one ATLAS operational current-per-count charge aggregate; six derived nominal-field rows. Cumulative 53826 primary, 210 alternate, 119 derived, 119 graphical records, 56 PNG comparisons, zero accepted. Experimental figure access blockers persist; [phase inventory](phase37_experimental_inventory.json) and [benchmark matrix](phase37_benchmark_matrix.csv).

## Phase 38 checkpoint

[Phase 38](PHASE38.md): two Lee et al. 2012 mid-plateau induced-strip charge means with threshold, gap geometry and gas mass fractions. Cumulative 53828 primary, 210 alternate, 119 derived, 119 graphical records, 56 PNG comparisons, zero accepted. [Incremental phases 37–38 inventory](experimental_inventory_phase37_38.json); original figure access remains blocked.

## Phase 39 checkpoint

[Phase 39](PHASE39.md): Six conference-version CMS mean pickup charge working points, six nominal-field derived rows, six auxiliary published voltage-domain fit parameter rows excluded from primary counts. Source-version discrepancy retained; no independent visual review. Cumulative 53834 primary, 210 alternate, 125 derived, 119 graphical records, 56 PNG comparisons, zero accepted.

## Phase 40 checkpoint

[Phase 40](PHASE40.md): Fourteen original PDF hashes inventoried; Naumann 2014 Figure 7 eight laser-induced charge measurements digitized from native raster with seven visible error bars and separate graphical allowances. Three auxiliary coefficient rows excluded from primary counts. Local Python reproduction and overlay checked; source and overlay PNGs not yet remote. Cumulative 53842 primary, 210 alternate, 125 derived, 120 graphical records, 56 repository PNG comparisons, zero accepted.

## Graphical validation standard

[Required comparison artifacts](GRAPHICAL_VALIDATION.md). [Additional 11 uploaded original PDFs](phase41_uploaded_sources.json) (25 PDFs inventoried across phases 40–41). Naumann Figure 7 native-resolution thresholded source derivative is archived; full-fidelity original remains local. See Phase 41 comparison follow-up.

## Phase 41 checkpoint

[Phase 41](PHASE41.md): 11 additional original PDFs hashed and inventoried (25 total). Mandatory graphical validation standard recorded. Naumann Figure 7 thresholded source PNG and CSV-based three-panel SVG comparison committed; full RGB source not transferred; independent review pending. No new numerical representations or acceptance; one additional SVG comparison.

## Phase 42 checkpoint

[Phase 42](PHASE42.md): Nine vector-extracted laser-trigger probability points from Ammosov 2002 Figure 2 at 7.8 kV, with raw marker bounds, log-log calibration, unthresholded source crop, three-panel SVG comparison and reproduction scripts. Same campaign as Fig.4; no N0 calibration. Cumulative 53851 primary, 210 alternate, 125 derived, 121 graphical records, 56 PNG comparisons, two additional SVG comparisons, zero accepted.

## Phase 43 checkpoint

[Phase 43](PHASE43.md): 22 PDF vector markers (13 Fig.5 induced charges, 9 Fig.6 streamer probabilities) with visible error endpoints, original unthresholded crops and CSV-based three-panel comparisons; same UV-laser campaign, no independent acceptance. Cumulative 53873 primary, 210 alternate, 125 derived, 123 graphical records, 56 PNG comparisons, four additional SVG comparisons, zero accepted.

## Phase 44 checkpoint

[Phase 44](PHASE44.md): Figure 6 partial: two 0.1 mm correlation panels from exact Fonte–Peskov preprint, 570 unique graphical coordinate rows representing 1860 marker paths; source crops and CSV-based overlays. Four panels pending. Cumulative 54443 primary, 210 alternate, 125 derived, 125 graphical records (panel-based increment 2), 56 PNG comparisons, six additional SVG comparisons, zero accepted.

## Phase 45 checkpoint

[Phase 45](PHASE45.md): Phase 45 publishes the four remaining Fonte–Peskov Figure 6 panels: 1703 distinct coordinate rows representing 3821 vector marker paths. All four original PNG crops and final-CSV three-panel SVGs match locally verified Git hashes. All six panels now extracted (2273 distinct positions, 5681 paths). Cumulative 56146 primary, 210 alternate, 125 derived, 129 graphical records, 56 PNG comparisons, ten additional SVG comparisons, zero scientifically accepted.

## Phase 46 checkpoint

[Phase 46](PHASE46.md): Fonte–Peskov Figure 2: 68 observed four-gap spectrum intervals and 236 published fourfold convolution intervals. Exact CSV hashes, original unthresholded PNG crop and CSV-based comparison SVG published. Primary numerical representation total 56450 (includes published prediction representations, not independent observations), alternate 210, derived 125, graphical records 130, 56 PNG and 11 additional SVG comparisons, zero scientifically accepted.

## Phase 47 checkpoint

[Phase 47](PHASE47.md): Lopes et al. Figure 1 partial: 20 manually traced native-raster intervals for pure-isobutane total charge, 24.28–34.85 pC, above streamer boundary; original selected crop, calibrated CSV, raw coordinates and three-panel comparison published. Other spectra unresolved. Cumulative 56470 primary representations, 210 alternate, 125 derived, 131 graphical records, 56 PNG and 12 additional SVG comparisons, zero accepted.

## Phase 48 checkpoint

[Phase 48](PHASE48.md): Proto et al. Figure 10(a), 0% Cl-HFO: 19 partial graphical spans (18 avalanche, one streamer), native full-colour JPEG and exact CSV-based three-panel comparison committed. Observable corrected from charge correlation to charge-ratio distributions. Cumulative 56489 primary representations, 210 alternate, 125 derived, 132 graphical records, 56 PNG and 13 additional SVG comparisons, zero scientifically accepted.


## Phase 49: Proto Figure 10(b), partial publication

Six selected 1% Cl-HFO avalanche spans, native coordinates and calibrated charge-ratio ordinates. Repository comparison uses a disclosed unresized but re-encoded source crop; exact full native JPEG and full-panel SVG are generated by the reproduction script from the matching PDF. Other spans/classes and panels c-d pending. No scientific acceptance. Cumulative 56495 primary representations, 210 alternate, 125 derived, 133 graphical records, 56 PNG and 14 SVG comparisons (70 total). [Report](PHASE49.md).

## Phase 50 checkpoint

[Phase 50](PHASE50.md): pinned-commit remote audit of Proto Figure 10(a–b), 25 existing spans and 50 SVG segments. Raw/final CSV agreement, inverse calibration, embedded JPEG identity and SVG coordinates verified. Exact full 10(b) source remains unavailable; no new extraction or acceptance. Totals unchanged (56495 primary, 133 graphical records, 70 comparisons). See [manifest](phase50_manifest.json) and [audit script](scripts/audit_proto_fig10.mjs).

## Phase 51: visual validation campaign

Extraction paused at user direction. [Visual review gallery](validation_review/README.md) provides all 210 existing graphical files across publication pages and links 256 digitized CSV files; 50 direct comparison files identifiable by naming (36 PNG overlays, 14 SVG comparisons), not the historical 70 count. 28 figure-number groups with digitized CSV lack a direct comparison by filename. This is an inventory discrepancy and review queue, not a scientific acceptance decision. [Checklist](validation_review/CHECKLIST.md) · [inventory](validation_review/inventory.json). No new numerical representations or acceptance; existing evidence unmodified.

### Phase 51 — overlay-only human review (2026-12-16)

User requested only source-overlaid digitization figures in the validation report. Gallery and publication review pages now display 36 existing PNG overlays, 14 overlay-only SVG views extracted from the right-hand comparison panel without changing source pixels or overlay geometry, and one additional field-extrema SVG overlay. All original artifacts are preserved. Eight approved views remain approved; 51 views total. The additional view does not resolve the historical comparison count. No new extraction or scientific acceptance. [Overlay gallery](validation_review/README.md).


## Phase 53: final human review and closure

All 51 overlays and all 51 side-by-side axis comparisons (78 reconstruction references) approved by user. [Final review](FINAL_REVIEW.md) · [Decision register](validation_review/decisions.json) · [Axis manifest](validation_review/axis_review/manifest.json). Preserve the distinction between human visual approval and scientific acceptance; no datasets accepted for fitting.
