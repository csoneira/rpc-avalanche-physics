# Phase 39: CMS six-gap experimental charge summary from conference slides

Source: Sung Park, RPC2016 presentation, [PDF](https://indico.ugent.be/event/1/contributions/37/attachments/29/32/SungParkRPC2016-cms-Feb13.pdf), slides 22–28. Direct PDF text-layer table transcription, not graph-coordinate inference. Associated with Park, Kang and Lee (2016), DOI 10.1088/1748-0221/11/11/C11034. Six double-gap configurations; gas and cosmic-muon context inherited from Phase 37 journal campaign and not independently established by the inspected slide text.

The branch advanced during publication; Phase 38 (Lee et al. 2012) was committed independently. This conference extraction was transferred onto that updated base as Phase 39 without modifying the existing phase or reusing its identifiers. The duplicate Table 1 voltages are not counted again.

## Results

Slide 28 reports mean pickup charge (pC) with printed +/- values at threshold 1.0 mV. Efficiency nominally 95%, except 1.2 mm at 94%. Uncertainty type unknown. Voltage is as printed, not asserted to be pressure/temperature corrected.

| Gap mm | HV kV | Mean pC | Printed +/- pC |
|---:|---:|---:|---:|
| 1.0 | 5.66 | 1.423 | 0.079 |
| 1.2 | 6.50 | 1.448 | 0.049 |
| 1.4 | 7.21 | 1.473 | 0.069 |
| 1.6 | 7.99 | 1.607 | 0.080 |
| 1.8 | 8.77 | 1.621 | 0.072 |
| 2.0 | 9.39 | 1.658 | 0.108 |

Slides 22–27 give six parameter sets for the empirical charge law q(V)=K ln(1+exp(a(V-V0))). K in pC, a in inverse kV, V0 in kV by dimensional consistency. Source uses alpha instead of a. This is a softplus voltage-domain law, not a population-dependent Townsend coefficient, and fit parameters are not independent experimental observations. Six fit rows archived as auxiliary, excluded from primary/derived/alternate counts. Six derived nominal fields 10 HV/gap in kV/cm, no invented uncertainty. No physical charge conversion or new fit.

## Cross-version checks and limitations

Slide 13 efficiency voltages match Phase 37 Table 1, but slide 28 gives 8.77 kV for the 1.8 mm charge working point, not 8.78 kV. Preserve both. The conference endpoint means imply 14.17% reduction from 2 to 1 mm, whereas the [CERN preprint discussion](https://cds.cern.ch/record/2151514/files/arXiv%3A1605.02167.pdf#page=7) states 18% from 1.66 pC. Journal Table 2 values not recovered: [preprint table caption](https://cds.cern.ch/record/2151514/files/arXiv%3A1605.02167.pdf#page=8) only. Do not reconcile or count journal and conference versions independently. All six V0 values agree between the slide summary and fit boxes. Positive finite values, unique gaps and exact expected voltage discrepancy checked during generation. The 1.2 mm efficiency is not 95%. No independent PNG: screenshot calls for slides 21,22,28 failed; PDF bytes/hash not available. Original journal PDF open also failed. Chiodini author-hosted PDF text indexed but direct PDF unavailable. ECOgas 2025 publisher Figure 5 image inaccessible; data availability says author request and associated repository, but no repository identifier verified. No digitized curve vertices or inferred plot values.

## Artifacts

[Charge CSV](park_et_al_2016/digitized/conference_slide28_mean_charge.csv), [raw table](park_et_al_2016/raw/conference_slide28_transcription.csv), [raw fit transcription](park_et_al_2016/raw/conference_slides22_27_fit_transcription.csv), [auxiliary fit parameters](park_et_al_2016/auxiliary/conference_slides22_27_charge_fit.csv), [nominal fields](park_et_al_2016/derived/conference_slide28_nominal_fields.csv), [metadata](park_et_al_2016/conference_metadata.json), [script](scripts/reproduce_phase39.mjs), [inventory](phase39_experimental_inventory.json), [matrix](phase39_benchmark_matrix.csv). Generation function executed online; standalone Node wrapper not separately executed. Manual text-layer transcription has no independent visual review yet.

Six new primary numerical representation rows, six derived rows, six auxiliary fit rows excluded from cumulative counters; no new graphical records. Cumulative 53834 primary, 210 alternate, 125 derived, 119 graphical records, 56 PNG comparisons, zero accepted. Same campaign as Phase 37, not six new independent experiments. No fitting. Next: recover original journal Table 2 and spectra; prioritize independent experimental sources and source-image access.
