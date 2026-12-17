# Isolated benchmark workstream initialization

User request: establish the literature figure hierarchy and reproducible per-publication file structure without colliding with the active axisymmetric simulator development. Decision: separate branch from pinned develop, additions solely under experimental_data/, no changes to authoritative handover or simulator. Public-repository source/rights constraints require external originals and raw evidence. Prior figure references are candidates pending primary-source inspection. Existing historical digitizations identified for reuse audit. No source papers uploaded in this turn, no digitization or numerical fitting performed. Authoritative exchange logging deferred until the active develop owner releases coordination; this file is not a handover.

## Storage and execution policy update

The user explicitly confirmed that all raw data and PDFs for this workstream may be redistributed, and instructed that ChatGPT carry out the work entirely online, without Codex. The former external-only storage decision is superseded for this branch. Preserve originals and raw evidence in each publication directory, with hashes and provenance. No source PDFs or numerical data were supplied in this exchange. Develop coordination and its active simulator packet remain independent and untouched.

## Intake of complete requested corpus (batches 01 and 02)

25 originals received and identified; all SHA-256 and Git blob hashes calculated from actual bytes. Batch 01 has 12 pending binary transfers. Batch 02 has 13 originals, one exact Git blob reused and 12 pending transfers. See intake_batch_01.json and intake_batch_02.json. A verified repository-layout ZIP containing all 25 exact PDFs was prepared outside GitHub. The GitHub connector cannot ingest mounted binary files directly; no pending source is claimed as uploaded. Some IOP cover pages contain download metadata; review before public redistribution. No figure extraction or digitization yet. All changes remain isolated under experimental_data/.

## Phase 01 vector extraction

User elected to retain heavy original PDFs locally. Continue online-only on this branch. Six panels in four publications extracted: Fonte/Peskov Fig. 5 (44 markers), Lippmann/Vincke/Riegler Fig. 8a (54) and 8b (113), Ammosov Fig. 3a (12) and 3b (4), Lippmann/Riegler Fig. 6a (34). 261 plotted observations. Raw PDF coordinates, calibrations, CSVs and regeneration script committed. Visual overlays checked online, stored in downloadable local archive because binary upload is blocked. All extracted targets await independent review; no fits or accepted datasets claimed. Heavy originals remain local, prior source hashes retained. Fig. 6b is a different scale of Fig. 6a, not independent. Remaining figures not digitized in this phase.

Eight further panels extracted and visually inspected; page and crop manifest recorded, numerical extraction pending. Local PDF/evidence storage explicitly supersedes earlier plan to upload all originals. No source binary uploads attempted in this phase.

## Phase 02

Six panels extracted, 251 rows (139 markers, 112 selected numerical trajectory vertices). Original vector calibration and overlays inspected; independent acceptance pending. Added GitHub-viewable SVG reconstructions for all 12 panels; they are not source images. Original high-resolution crops and overlays are local evidence. No fitting; no changes outside experimental_data/.

## Visual review update

Added nine hash-verified compact source PNGs and SVG overlays, covering all six Phase 01 digitized panels and three Phase 02 Aielli panels. All twelve panels have SVG reconstructions and CSVs. Remaining three Phase 02 source crops and overlays and the Lopes figure 1 crop are local evidence. Browser rendering of embedded-raster SVGs has not been tested. Remote row counts verified: 512. See [visual review](VISUAL_REVIEW.md).

## Phase 03

Extracted all 18 distinct Fonte/Peskov Fig. 3 vector traces (1634 horizontal runs) and the 18 condition labels, with per-path checks against locally extracted segment counts and coordinate-grid sums. Extracted 13 SST points from Stocco Fig. 5 and directly transcribed Proto Tables 1–2, 4–5 (29 rows including a repeated reference). Local overlays inspected. Lopes Fig. 1 raster overlap precludes defensible complete histogram recovery in this pass. No fit or acceptance; all modifications isolated under experimental_data/. See PHASE03.md.

## Phase 04

Seven panels, 103 measured points, all source overlays checked locally. Four Fan raster panels and three Stocco vector panels. Original crops, raw coordinates, calibration, physical CSVs and reconstruction kept. Source image previews not transferred in this phase. No model fitting or acceptance. See PHASE04.md.

Fan Fig. 5 compact source PNG uploaded and Git blob verified; self-contained SVG overlay added. Rendering in GitHub browser not independently tested. Other new source images remain in local archive.

## Phase 05

Five papers: 116 plotted markers, four spectra (357 runs, 400 displayed bins), five printed fit means and four table rows; 525 representation rows. Native raster and PDF vector source overlays checked locally. No fit or acceptance. Charge A.U. preserved, voltage shifts/duplicate observables documented. Source PNGs remain local pending compact preview transfer. See PHASE05.md.

Added compact thresholded original Shiroya Fig. 3 PNG (hash checked) and dual-series SVG overlay. Browser rendering of the embedded PNG within SVG not independently tested. Other source crops and overlays are local.

## Phase 06 and PNG review

Published 197 numerical rows and native PNG overlays for all 11 previously uploaded original source previews, plus a hash-verified grouped original Fig. 18 source preview and its 139-point overlay. Full resolution local source crops are not yet all online. No fit or acceptance. See PHASE06.md.

Published hash-verified RCC Figure 2 grouped source preview and 52-point PNG overlay. All six digitized Phase 06 panels now have actual original-source comparison PNGs grouped into two figures; the six printed Figure 23 values still lack a published source crop.

Verified all 13 published source/overlay PNG pairs by remote tree hashes and the two new rendered overlay PNGs by visual inspection of retrieved binary images. Verified 197 new CSV rows remotely. Added a side-by-side gallery and explicit PNG evidence gate. 18/36 digitized graphical panel/observable records have online comparisons; other source PNGs remain pending. Direct transcriptions require source crops. Reconciled RCC Figure 2 with its original stable catalogue ID; Lippmann spatial surfaces are source-verified but not digitized.

Added Blanco Fig. 2c color-preserving compact source and overlay PNG. All 357 calibrated intervals overlaid; 400 existing bins unchanged.

Added Stocco Fig. 5 compact source/overlay PNG, with 13 SST marker positions unchanged.

Added Fonte/Peskov Figure 3 original source and PNG overlay of all 1634 intervals. No voltage assignment or binning inference added.

## Phase 07

Three additional source/overlay PNG pairs published and gallery updated. 16 pairs cover 21/36 digitized graphical records. Full Shiroya fit boxes transcribed and original crop montage published; five existing means enriched, not new independent observations. Raster histogram recovery remains blocked. No model fitting or acceptance. See PHASE07.md.

## Phase 08

Extracted Mangiarotti Fig. 1: 32 experimental points plus 128 analytical samples; exact vector markers and original PDF calibration, separate experimental and analytical datasets. Published color-preserving source preview and two native PNG overlays; no fitting or acceptance.

Published Fan Fig. 8(a,b) grouped native PNG comparison for 14 previously extracted drift-velocity points. All 19 source/overlay pairs pending final remote hash check.

## Phase 09

90 thesis numerical markers extracted from exact vector objects, 45 each from Figs. 6.15 and 6.16, three gap widths. Both source and overlay PNG pairs published. Fonte Fig. 3 raster reviewed, complete extraction deferred due overlapping traces. No fitting or acceptance.

Published Stocco Fig. 3 reduced-resolution hue-class source and overlay PNG for 13 existing Zurich markers. No numerical changes. Final review requires original full-resolution figure.

## Phase 10

Extracted 103 vector vertices from thesis Fig. 6.22, two panels, four voltages. Published grouped original-source and PNG overlay. Documented time calibration irregularity, clipping, paired histories, no photonic effects. No fitting or acceptance.

Added eight printed Figure 6.7 mean induced charges (conducting vs resistive anode), with legible original source legend PNG. No histogram extraction. Cumulative 3374 representation rows. No fitting or acceptance.

## Phase 11

174 representation rows from thesis Figures 6.3 and 6.4; 162 crossings and 12 marker centers. Source and overlay PNG pairs published. Separate experimental and numerical series. Cumulative 3548 rows; 34/46 graphical records with online comparisons. No fitting or acceptance.

## Phase 12

Extracted 1350 graphical intervals from five thesis panels and nine printed mean charges; 778 numerical intervals, 572 secondary reproductions/pedestals. Verified affine correspondence with primary Fonte/Peskov Fig. 3. Three grouped original/overlay PNG pairs published. Cumulative 4907 representation rows; 39/51 graphical records with online comparisons. No fitting or acceptance.

## Publication-oriented index

Replaced work-batch organization in public figure index and gallery with publication and natural figure ordering. Added explicit machine-readable inventory and generator. Historical phases retained in worklog and extraction manifests only; no numerical values changed. Grouped source previews remain shared. Recomputed coverage directly from inventory rather than historical counters.

## Phase 13

Digitized Figures 6.1–6.2: 480 average signal vertices, 457 timing histogram intervals and four directly printed timing-statistics rows. Both grouped source and overlay PNGs published. Cumulative 5848 representation rows. Updated publication-oriented index (43/55 graphical comparisons). No model fitting or acceptance.

## Phase 14

Extracted thesis Figs. 6.13 and 6.14: 399 intervals and six printed means. Published both source/overlay PNG pairs. Recorded threshold-selection difference, skipped high-charge events, 9.5 kV induced-charge discrepancy and total-charge bin-label inconsistency. 6253 representation rows, 45/57 graphical comparisons. No fitting or acceptance.

## Phase 15

Extracted thesis Figs. 6.5 and 6.11: 364 intervals and one printed mean. Published original/overlay PNG pairs, noted unresolved unsuppressed mean discrepancy and derived fourfold convolution dependency on Fig. 6.7. Cumulative 6618 representation rows; 47/59 graphical comparisons. No fitting or acceptance.

## Phase 16

Figure 6.12: 29 vector paths, 5398 complete vertices recovered locally, 1022 selected vertices published with source/overlay PNG and full recovery script. Eight graphical records. Preserve charges/step and printed current abscissa; all one numerical event. Cumulative 7640 repository representation rows; 55/67 online graphical comparisons. No fitting or acceptance.

Full Figure 6.12 archives subsequently uploaded for all eight panels. All 5398 full vertices verified byte-for-byte against the local extraction using Git blob hashes. The 1022 overlay subset is no longer counted separately; cumulative unique representation rows 12016. Public figure index links complete data and overlay sample separately.

## Phase 17

Recovered source state; Lopes original and RCC Fig. 17 visual evidence remain blocked, public article text reviewed. Derived 7 spatial snapshot diagnostics and 38 matched-field ratios of mean charges from existing numerical data, with reproducible script and two SVGs (one source-aligned, one derived). No independent original rows added, no PNG coverage change, no fitting or acceptance. See [PHASE17.md](PHASE17.md).

## Phase 18

Transcribed Rigoletti Table 2, Lippmann Fig. 6.21a means and RCC preprint v1 Figs. 15–16 statistics; nine new unique representation rows, one repeated reference excluded. Six Fig. 7.9 labels match existing 2004 Fig. 23 and are cross-referenced with local alpha bounds, not counted again. Total 12025 original representation rows plus 45 Phase 17 derived rows. Two reconstructed SVGs, no new source PNG comparisons or acceptance. See [PHASE18.md](PHASE18.md).

## Phase 19

Recovered exact source PDF form 105 of Lippmann & Riegler (2003) Fig. 7, all 16 square-marker centres; original vector geometry rendered with documented Helvetica font substitution, compact PNG comparison published. Historical 13-row extraction cross-referenced (12 matches); no duplicate independent evidence. Cumulative 12041 representation rows plus 45 prior derived rows; 56/68 graphical comparisons. See [PHASE19.md](PHASE19.md). No fitting or acceptance.

## Phase 20

Full Fig.5a/b vector trajectories and Fig.4b spectrum from archived original manuscript. 2062 + 1151 vertices and 204 graphical runs; exclude prior 112 samples from count; cumulative 15346. Source and annotated original-form PDFs published with embedded fonts; PNG rendering pending, no independent visual review. See [PHASE20.md](PHASE20.md). No fitting or acceptance.

Phase 20 remote verification: 3213 calibrated trajectory vertices and 204 histogram runs checked; four PDF crops/overlays retain identical original form and resource objects. Graphical mean 2.265648 pC versus printed 1.95 pC, unresolved. No visual acceptance.

## Phase 21

Recovered 5311 original spatial-profile vertices in Fig.3 (2260 field, 3051 provisional carrier-trace candidates, 19 paths) and 80 Fig.4a graphical intervals. Source/overlay PDFs retain original embedded geometry and font resources; PNG/visual review pending. Unsuppressed graphical mean 8.324e7 pC vs printed 8.7e7 pC. Cumulative 20737 representation rows plus 45 prior derived rows. No fit or acceptance. See [PHASE21.md](PHASE21.md).

## Phase 22

Recovered all 33 visible linear Fig.6b markers and re-extracted 34 log markers. All 25 resolved matches agree within declared graphical coordinate allowances; eight baseline-unresolved, one total point out of linear range. Original 6a remains primary; duplicate representation, zero new independent physical observations. Cumulative 20770 representation rows plus 45 prior derived rows. Source-form PDF pair and numerical crosscheck SVG; PNG review pending. See [PHASE22.md](PHASE22.md).

## Phase 23

Extraction-first; comprehensive validation deferred at user request. Located archived 2004 publisher PDF in CONVERSATION, expanded Fig.18a–d to 1822 original vertices (139 earlier subset excluded). Transcribed dissertation Tables 4.1–4.3 (15 linked rows) and Naumann 2014 laser transport estimates (3 measured rows; cited numerical comparison excluded). Cumulative 22471 representation rows plus 45 prior derived rows; no new PNG comparisons, scientific acceptance or fitting. See [PHASE23.md](PHASE23.md).

## Phase 24

Extracted 16 field-dependent transport paths (437 vertices) and 11 secondary experimental drift-velocity markers from Fig.3a/b and Fig.4a/b of archived 2004 re-rendered PDF, page 3. Separate IMONTE/MAGBOLTZ/experimental evidence, original coordinate scales and source offsets; drift/diffusion unit interpretation and some mixture associations pending. Cumulative 22919 representation rows plus 45 prior derived rows. No fitting or comprehensive validation. See [PHASE24.md](PHASE24.md).

## Phase 25

Recovered 6389 plotted scatter markers from 2004 Figures 15–17: 1395 charge–time, 2006 leading-cluster position–charge, 1228 random-start and 1760 cathode-start single-electron charge–time markers. Preserve repeated coordinates; Fig.15 charge definition ambiguous, Fig.16 inferred upper tick and step offsets, Fig.17 operating details unconfirmed. Cumulative 29308 representations plus 45 prior derived rows. No fitting or comprehensive validation. See [PHASE25.md](PHASE25.md).

## Phase 26

Extracted 20 Fig.6 convergence vertices and 210 alternate-source rows (Fig.8 120 intervals, Fig.11a/b 90 markers). Alternate rows excluded from cumulative primary count because of likely thesis duplicates; Fig.10 counterparts documented, not re-extracted. Cumulative 29328 primary representation rows, 45 prior derived rows separately. Review deferred. See [PHASE26.md](PHASE26.md).

## Phase 27

Extracted all selected Fig.13a/b stochastic signal paths: 3760 vertices, ten shared histories, 62 separate threshold-crossing diagnostics. Inventoried 28 spatial panels of Figures 19–24; physical grid inversion pending, Fig.20 planar candidate first. Cumulative 33088 primary representation rows; Phase26 alternate and earlier derived rows separate. Comprehensive validation deferred. See [PHASE27.md](PHASE27.md).

## Phase 28

Recovered 903 planar Fig.20 contour segments and two printed populations from the archived 2004 PDF. Physical z and signed r calibrated; density levels unreported and left blank. Exact endpoint topology diagnostic, SVG reconstructions only; no new PNG comparisons or experimental measurements. Cumulative 33993 primary representations; 210 alternate and 107 derived rows separate. Wireframe inversion specification recorded; actual inversion pending. No fitting or acceptance. See [PHASE28.md](PHASE28.md).

## Phase 29

Inverted all six Fig.23 wireframes conditionally on calibrated affine projection and inferred 30x30 cell-centred plotting lattice. 4406 retained nodes, 9364 separately archived raw segments, no occupancy recovery. No added population observations, no full-grid claim. Cumulative 38399 primary representations; no fit or acceptance. [Report](PHASE29.md).

## Phase 30

Transcribed two induced-charge summaries from DESY-04-057 Table 1 (avalanche and streamer) and one Gaussian strip-charge mean from Ikram et al. 2025 (possible duplicate of Abhishek et al. 2025; no second count). ECOgas 2024 Table 3 mixture compositions auxiliary; Fig.5 source verified but image unavailable. Naumann figures remain blocked on screenshot access. New experimental literature leads logged. Cumulative 38402 primary representations; no fitting or acceptance. [Report](PHASE30.md).

## Phase 31

Transcribed Cardarelli 2013 Table 3 (3 working points); Camarri 1998 Table 1/Section 3 (4 threshold conditions and 1 grouped full-efficiency charge); Golovatyuk 2003 (4 provisional printed fit boxes); Chiodini 2009 (1 laser ionization fit). Three derived charge ratios; one Stocco 2025 model parameter set excluded from counts. Updated Fonte/Peskov source status only; no new spectrum digitization. Cumulative 38415 primary, 210 alternate, 110 derived; no acceptance or fitting. [Report](PHASE31.md).

## Phase 32

Aielli 2016: six matched experimental working points, three derived mean-ratio rows; journal/preprint total-charge values agree, no duplicate counting. 38421 primary, 210 alternate, 113 derived. Source images unavailable, no fit or acceptance. [Report](PHASE32.md).

## Phase 33

Inverted all four Fig.22 numerical field wireframes; 2973 retained nodes, 6292 raw segments, signed plotted field and interior radial tick calibration preserved. No occupancy, no interpolation, no new population rows. Cumulative 41394 primary, 210 alternate, 113 derived. Experimental screenshot retries failed. No fitting or acceptance. [Report](PHASE33.md).

## Phase 34

Inverted all four Fig.24 numerical radial-field wireframes; 3028 retained nodes, 6108 raw segments; 1370 mirror pairs (66 nonbaseline), all within coordinate allowances without symmetry filling. No occupancy, no interpolation, no new population rows. Cumulative 44422 primary, 210 alternate, 113 derived. No fitting or acceptance. [Report](PHASE34.md).

## Phase 35

Inverted all six Fig.19 numerical electron-density wireframes; 4903 retained nodes, 10115 raw segments; 2228 mirror pairs (177 nonbaseline), all within coordinate allowances without symmetry filling. Arbitrary units with source multipliers, no absolute normalization, no interpolation, no new population rows. Cumulative 49325 primary, 210 alternate, 113 derived. No fitting or acceptance. [Report](PHASE35.md).

## Phase 36

Inverted all six Fig.21 numerical net ionic density wireframes; 4494 retained nodes, 9236 raw segments; 1871/1871 mirror pairs (193 nonbaseline) within coordinate allowances without symmetry filling. Arbitrary units with source multipliers, duplicate b tick excluded, no absolute normalization, no interpolation, no new population rows. Cumulative 53819 primary, 210 alternate, 113 derived. No fitting or acceptance. [Report](PHASE36.md).

## Phase 37

Recovered six Park et al. 2016 Table 1 experimental efficiency working points (journal/preprint agreement) and one ATLAS 2021 Section 6.3 current-per-count mean charge, plus six derived nominal field rows. No plotted values inferred; source PNGs unavailable. Phase-specific inventory and qualitative identifiability matrix. Cumulative 53826 primary, 210 alternate, 119 derived, 119 graphical records, 56 PNG comparisons, no acceptance or fit. [Report](PHASE37.md).

## Phase 38

Two Lee et al. 2012 approximate four-/six-gap cosmic-muon mean induced charges, streamer exclusion and threshold documented. Alternate Park conference source repeats Table 1, no duplicate rows; no Table 2 values assigned from ambiguous prose. Incremental inventory extended. Cumulative 53828 primary, 210 alternate, 119 derived, 119 graphical records, 56 PNG comparisons, zero accepted. [Report](PHASE38.md).

## Phase 39

Six conference-version CMS mean pickup charge working points, six nominal-field derived rows, six auxiliary published voltage-domain fit parameter rows excluded from primary counts. Source-version discrepancy retained; no independent visual review. Cumulative 53834 primary, 210 alternate, 125 derived, 119 graphical records, 56 PNG comparisons, zero accepted. [Report](PHASE39.md).

## Phase 40

Fourteen original PDF hashes inventoried; Naumann 2014 Figure 7 eight laser-induced charge measurements digitized from native raster with seven visible error bars and separate graphical allowances. Three auxiliary coefficient rows excluded from primary counts. Local Python reproduction and overlay checked; source and overlay PNGs not yet remote. Cumulative 53842 primary, 210 alternate, 125 derived, 120 graphical records, 56 repository PNG comparisons, zero accepted. [Report](PHASE40.md).

## Phase 41

Inventoried 11 additional original PDFs, established mandatory graphical validation and transferred a native-resolution thresholded Fig. 7 source derivative. No new numerical representations or acceptance. Full original transfer remains pending.

11 additional original PDFs hashed and inventoried (25 total). Mandatory graphical validation standard recorded. Naumann Figure 7 thresholded source PNG and CSV-based three-panel SVG comparison committed; full RGB source not transferred; independent review pending. No new numerical representations or acceptance; one additional SVG comparison. [Report](PHASE41.md).

## Phase 42

Nine vector-extracted laser-trigger probability points from Ammosov 2002 Figure 2 at 7.8 kV, with raw marker bounds, log-log calibration, unthresholded source crop, three-panel SVG comparison and reproduction scripts. Same campaign as Fig.4; no N0 calibration. Cumulative 53851 primary, 210 alternate, 125 derived, 121 graphical records, 56 PNG comparisons, two additional SVG comparisons, zero accepted. [Report](PHASE42.md).

## Phase 43

22 PDF vector markers (13 Fig.5 induced charges, 9 Fig.6 streamer probabilities) with visible error endpoints, original unthresholded crops and CSV-based three-panel comparisons; same UV-laser campaign, no independent acceptance. Cumulative 53873 primary, 210 alternate, 125 derived, 123 graphical records, 56 PNG comparisons, four additional SVG comparisons, zero accepted. [Report](PHASE43.md).

## Phase 44

Figure 6 partial: two 0.1 mm correlation panels from exact Fonte–Peskov preprint, 570 unique graphical coordinate rows representing 1860 marker paths; source crops and CSV-based overlays. Four panels pending. Cumulative 54443 primary, 210 alternate, 125 derived, 125 graphical records (panel-based increment 2), 56 PNG comparisons, six additional SVG comparisons, zero accepted. [Report](PHASE44.md).

Phase 44 calibration follow-up: coordinate allowance revised from 0.24 to 0.4 pt to cover observed tick residuals, without changing calibrated values.

## Phase 45

Phase 45 publishes the four remaining Fonte–Peskov Figure 6 panels: 1703 distinct coordinate rows representing 3821 vector marker paths. All four original PNG crops and final-CSV three-panel SVGs match locally verified Git hashes. All six panels now extracted (2273 distinct positions, 5681 paths). Cumulative 56146 primary, 210 alternate, 125 derived, 129 graphical records, 56 PNG comparisons, ten additional SVG comparisons, zero scientifically accepted. [Report](PHASE45.md).

## Phase 46

Fonte–Peskov Figure 2: 68 observed four-gap spectrum intervals and 236 published fourfold convolution intervals. Exact CSV hashes, original unthresholded PNG crop and CSV-based comparison SVG published. Primary numerical representation total 56450 (includes published prediction representations, not independent observations), alternate 210, derived 125, graphical records 130, 56 PNG and 11 additional SVG comparisons, zero scientifically accepted. [Report](PHASE46.md).

## Phase 47

Lopes et al. Figure 1 partial: 20 manually traced native-raster intervals for pure-isobutane total charge, 24.28–34.85 pC, above streamer boundary; original selected crop, calibrated CSV, raw coordinates and three-panel comparison published. Other spectra unresolved. Cumulative 56470 primary representations, 210 alternate, 125 derived, 131 graphical records, 56 PNG and 12 additional SVG comparisons, zero accepted. [Report](PHASE47.md).

## Phase 48

Proto et al. Figure 10(a), 0% Cl-HFO: 19 partial graphical spans (18 avalanche, one streamer), native full-colour JPEG and exact CSV-based three-panel comparison committed. Observable corrected from charge correlation to charge-ratio distributions. Cumulative 56489 primary representations, 210 alternate, 125 derived, 132 graphical records, 56 PNG and 13 additional SVG comparisons, zero scientifically accepted. [Report](PHASE48.md).


## Phase 49: Proto Figure 10(b), partial publication

Six selected 1% Cl-HFO avalanche spans, native coordinates and calibrated charge-ratio ordinates. Repository comparison uses a disclosed unresized but re-encoded source crop; exact full native JPEG and full-panel SVG are generated by the reproduction script from the matching PDF. Other spans/classes and panels c-d pending. No scientific acceptance. Cumulative 56495 primary representations, 210 alternate, 125 derived, 133 graphical records, 56 PNG and 14 SVG comparisons (70 total). [Report](PHASE49.md).

## Phase 50 checkpoint

[Phase 50](PHASE50.md): pinned-commit remote audit of Proto Figure 10(a–b), 25 existing spans and 50 SVG segments. Raw/final CSV agreement, inverse calibration, embedded JPEG identity and SVG coordinates verified. Exact full 10(b) source remains unavailable; no new extraction or acceptance. Totals unchanged (56495 primary, 133 graphical records, 70 comparisons). See [manifest](phase50_manifest.json) and [audit script](scripts/audit_proto_fig10.mjs).

## Phase 51: visual validation campaign

Extraction paused at user direction. [Visual review gallery](validation_review/README.md) provides all 210 existing graphical files across publication pages and links 256 digitized CSV files; 50 direct comparison files identifiable by naming (36 PNG overlays, 14 SVG comparisons), not the historical 70 count. 28 figure-number groups with digitized CSV lack a direct comparison by filename. This is an inventory discrepancy and review queue, not a scientific acceptance decision. [Checklist](validation_review/CHECKLIST.md) · [inventory](validation_review/inventory.json). No new numerical representations or acceptance; existing evidence unmodified.

### Phase 51 — first user validation decision (2026-12-16)

Aielli et al. (2003), Figures 1, 2 and 7: user approved the graphical comparisons. Recorded three graphically validated datasets in the [decision register](validation_review/decisions.json). No scientific acceptance, new extraction or modifications to numerical evidence. Figure 6 remains unextracted.

### Phase 51 — Ammosov 2002 user graphical approval (2026-12-16)

User assessment: excellent. Five source comparisons (2, 3a, 3b, 5, 6) approved; Figure 4(a,b) pending source overlay. Cumulative eight graphically validated datasets and eight direct comparisons, zero scientifically accepted. No numerical changes. [Decision register](validation_review/decisions.json).

### Phase 51 — overlay-only human review (2026-12-16)

User requested only source-overlaid digitization figures in the validation report. Gallery and publication review pages now display 36 existing PNG overlays, 14 overlay-only SVG views extracted from the right-hand comparison panel without changing source pixels or overlay geometry, and one additional field-extrema SVG overlay. All original artifacts are preserved. Eight approved views remain approved; 51 views total. The additional view does not resolve the historical comparison count. No new extraction or scientific acceptance. [Overlay gallery](validation_review/README.md).

### Phase 51 — complete gallery user approval (2026-12-17)

User reviewed the overlay-only gallery at `b7f422342d848fb2e81fcead1669f457d5765eec` and stated: “truly all the figures are excellent.” All 51 displayed overlay views across 16 publications are graphically approved (43 additional views, 8 reaffirmed). The decision register records every displayed and original evidence blob SHA. No automatic dataset-level promotion from grouped views, no new extraction, no scientific acceptance; missing overlays and partial extraction limitations remain. [Register](validation_review/decisions.json).

### Phase 52 — side-by-side numerical-axis review

User requested approved overlay on left and numerical reconstruction on right. Added [axis review gallery](validation_review/axis_review/README.md), 51 paired overlay entries, independent of the completed overlay-only review. Reused existing numerical reconstructions, isolated the numerical panel of existing three-panel comparisons, generated additional CSV-axis plots with explicit configurations and recorded exact source and reconstruction blob IDs. New plots use data-derived review limits; source scale and units remain for review. Six nonpositive intervals in Lippmann thesis Fig. 6.11 are excluded from log display but retained numerically. No numerical changes, new acceptance or inferred missing data.

### Phase 53 — final user approval and freeze (2026-12-17)

User approved all 51 Phase 52 side-by-side comparisons and requested consolidation for merge and cessation of research. Record covers 78 reconstruction references and exact reviewed evidence identities. Stage 1 and stage 2 visual review complete for the displayed scope; scientific acceptance remains zero, missing overlays and source limitations remain. No numerical or graphical evidence changed. See [final review](FINAL_REVIEW.md).
