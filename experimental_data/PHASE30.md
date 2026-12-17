# Phase 30: experimental charge summary recovery and source-access checkpoint

Two additional publication records were located; three numerical charge summaries were transcribed from explicit published numerical statements. No graph bins were estimated from textual descriptions.

| Source | Mode / charge definition | Gap (mm) | Applied/WP voltage (kV) | Nominal field (kV/cm) | Charge (pC) |
|---|---|---:|---:|---:|---:|
| DESY-04-057 Table 1 | saturated avalanche, induced charge | 1.2 | ~7.4 | ~61.67 | 3.4 |
| DESY-04-057 Table 1 | streamer, induced charge | 1.2 | ~7.4 | ~61.67 | 400 |
| Ikram et al. 2025, Fig.6 caption | Gaussian fitted mean, single strip | 2 | 10.4 | 52 | ~1.8 |

Ammosov Table 1 reports relative charge widths 0.9 and 0.6, not uncertainties of the means; streamer comparator excluded from avalanche-only fitting. The source gas mixtures differ (TFE/iC4H10/SF6 93/5/2 versus TFE/iC4H10/Ar 80/10/10). The table working voltage is approximate. This is a distinct publication and excitation configuration from the 2002 UV-light paper already archived; campaign independence not established.

Ikram prototype B uses the standard gas mixture 95.2/4.5/0.3 and cosmic muons. The quoted value is a Gaussian fit mean, not a measured total gas charge or necessarily the unconditional arithmetic mean. Their reference 13 (Abhishek et al. 2025, DOI 10.1016/j.nima.2025.170399) reports closely matching performance from the same prototype family; possible duplicate; no additional numerical record assigned. The source does not establish a streamer rejection rule or charge integration window in the inspected paragraphs.

- [DESY-04-057 charge table](ammosov_et_al_2004_dhcal/digitized/printed_charge_summaries.csv)
- [Ikram charge summary](ikram_et_al_2025/digitized/printed_charge_summaries.csv)
- [ECOgas Table 3 mixture composition](ecogas_2024/digitized/table_3_gas_compositions.csv), three auxiliary metadata rows only.

## Remaining source queue / blockers

- **Precision measurement of timing RPC gas mixtures with laser-beam induced electrons** (https://inspirehep.net/files/f12ffc98245079d6b684b9e778532248): Naumann 2014 Figs.6–9, particularly Fig.7 induced charge vs drift distance. source_verified; screenshots of PDF pages 6–8 (zero based) failed; three printed transport estimates already in Phase23; do not recount.
- **High-rate tests on resistive plate chambers operated with eco-friendly gas mixtures** (https://doi.org/10.1140/epjc/s10052-024-12545-8): Fig.5 ATLAS strip induced-charge histograms STD/ECO2/ECO3 at HV_knee. source_verified; publisher figure page and PNG retrieval failed; Table 4 excludes ATLAS, so cannot assign those voltages to spectra.
- **High-resolution TOF with RPCs** (https://cds.cern.ch/record/491918/files/0103057.pdf): Fonte & Peskov 2002 remaining charge distributions/correlations. source lead recovered; remaining extraction not completed in this phase.
- **Studies of electron drift velocity and charge spectra in RPC by a UV laser source** (https://www.le.infn.it/~chiodini/allow_listing/pdf/14.pdf): Chiodini et al., NIM A 602 (2009) 757–760; controlled laser-induced avalanches and charge spectra. candidate; inspect panels and selection before digitization.
- **Laser beam studies of RPC behaviour in avalanche mode** (https://citeseerx.ist.psu.edu/document?doi=c55027214b42859024615bd6780447d4aff6414f&repid=rep1&type=pdf): Golovatyuk et al., NIM A 508 (2003) 29–33; laser controlled charge multiplication. candidate; source version and figure data pending.
- **Direct measurement of the avalanche charge in a resistive plate chambers detector** (https://research.manchester.ac.uk/en/publications/direct-measurement-of-the-avalanche-charge-in-a-resistive-plate-c/): NIM A 533 (2004) 159–162; direct charge, 2 mm gap. candidate; accessible abstract only, full figure extraction pending.
- **Development of eco-friendly gas mixtures for Resistive Plate Chambers** (https://iris.unito.it/retrieve/c8f7131d-c9cc-4b69-9ee7-402d65d02f2d/lucaPhDThesis.pdf): Figs.4.58–4.59 mean charge inferred from current vs cluster rate. source text available; screenshot failed; compare overlap with ECOgas/Rigoletti before counting.
- **Performance of thin-RPC detectors for high rate applications with eco-friendly gas mixtures** (https://doi.org/10.1140/epjc/s10052-024-12907-2): 1.6 mm single-gap RPC; Figs.4–6 cluster rates and Figs.16–18 absorbed current. candidate for matched J/rate analysis, not direct induced charge spectra; distinguish extrapolated high-rate current.
- **Sealed (zero gas flow) resistive plate chambers** (https://doi.org/10.1140/epjp/s13360-023-04647-1): Fig.2 efficiency, mean charge, streamer fraction vs HV/gap. candidate; figure digitization and overlap assessment pending.
- Lopes et al. 2012, Proto and Rigoletti remaining graphics: not completed in this phase. Keep existing catalogue targets and distinguish potentially reused ECOgas measurements.

## Integrity and counts

Computed nominal field as 10 V[kV]/gap[mm]; actual field not independently measured. Gas fractions sum to 100%; missing mean uncertainty left blank. The transcribed values and source context are in [manifest](phase30_manifest.json); [script](scripts/reproduce_phase30.mjs) regenerates both charge CSVs and auxiliary composition table. The equivalent generation logic executed online; standalone Node wrapper not separately executed. Public text was inspected, but source PDF bytes/hashes and source-table PNG are unavailable. No claim of scientific acceptance or complete spectrum extraction.

38402 cumulative primary representations (+3), 210 alternate-source rows, 107 additional derived rows, 99 graphical records, 56 existing PNG comparisons, zero accepted datasets. Three auxiliary gas compositions excluded from counts. The three summaries are not independent avalanche events. No changes outside experimental_data.
