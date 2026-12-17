# Phase 31: independent experimental working-point and laser benchmarks

Source-text extraction only. Original figure screenshots failed, no estimated plot coordinates published.

## Cardarelli et al. (2013), Table 3

[Source PDF](https://project-cms-rpc-endcap.web.cern.ch/rpc/UpscopeHighEta/RPCDevelopements/Korea/Korea/NewChamber10May2017/Documents/papier-Atlas_electronices.pdf), printed p.5. Three 90% efficiency working points in a 1 mm RPC.

| FE | HV V | Total gas charge pC | Half prompt charge pC | Threshold fC (table) | Threshold fC (text) |
|---|---:|---:|---:|---:|---:|
| SiGe | 5800 | 2 | 0.035 | 4 | 4 |
| Si | 6050 | 4.5 | 0.125 | 14 | 10 |
| Oscilloscope | 6300 | 8.5 | 0.225 | 26 | 100 |

Source explicitly distinguishes transported total from half-prompt charge. Source text and table thresholds differ; preserve both. Fig.4 references PoS(RPC2012)069; possible reused charge curve, not independent observations across publications. Gas composition unavailable in inspected section. Three derived ratios of means archived separately; not event-level ratios. [Data](cardarelli_et_al_2013/digitized/table_3_working_points.csv) · [ratios](cardarelli_et_al_2013/derived/table_3_charge_ratios.csv).

## Camarri et al. (1998), Table 1 and Section 3

[Source PDF](https://art.torvergata.it/retrieve/e291c0d4-885d-cddb-e053-3a05fe0aa144/NIMA_414_2-3_317.pdf). 2 mm bakelite single gap, cosmic rays, 97/3 tetrafluoroethane/isobutane base and SF6 additions. Rescaled voltage reference 1010 mbar, 20 C. Streamer threshold = 1% streamer fraction.

| SF6 % as labelled | V50 V | V95 V | V98 V | Streamer threshold V | Approximate avalanche signal charge at threshold pC |
|---:|---:|---:|---:|---:|---:|
| 0 | 8300 | 8700 | 8800 | 9000 | 1 |
| 1 | 8700 | 9200 | 9400 | 10300 | 3 |
| 2 | 8950 | 9400 | 9600 | 10600 | 3 |
| 5 | 9600 | 10000 | 10300 | 11200 | 3 |

The three 3 pC values are a grouped textual summary, not independently resolved mean estimates. A separate single grouped record preserves approximately 0.6 pC at full detection efficiency for all mixtures; no exact voltage assigned. These are integrated strip avalanche signals, not gas charge. [Threshold data](camarri_et_al_1998/digitized/table_1_and_section_3_thresholds.csv) · [full-efficiency summary](camarri_et_al_1998/digitized/section_3_full_efficiency_charge.csv). Fig.8 six spectra and Fig.9 mean curves remain priorities.

## Laser-induced avalanche evidence

Golovatyuk et al. (2003), Figs.3,5,6,7: four printed fit-box records with parameter names P1–P5 and adjacent errors. Association provisional because the PDF text is interleaved. No assumed double-exponential formula, no event points or amplitudes converted to charge. Gas percentages preserved as reported (100.1% total). Irradiation degradation must not be interpreted as instantaneous saturation. [Fit boxes](golovatyuk_et_al_2003/digitized/printed_fit_boxes.csv).

Chiodini et al. (2009): 115 ±20 initial ionizations per pulse at full transmission, estimated from Fig.3 counting fraction fit; 2 mm RPC II, 10.5 kV, 1.5 mm from anode. Reported peak-voltage to estimated total avalanche charge calibration ≈4 pC/V, conditional on assumed drift velocity and weighting factor. No inferred spectrum bins. [Laser fit](chiodini_et_al_2009/digitized/section_2_laser_ionization_fit.csv).

## Model evidence, separately classified

Stocco et al. (2025) Table 1 / Section 4: reported fitted mean charge slopes 5.4 and 30 pC/kV, fixed streamer threshold 8000 V and streamer onset 110 pC. This is a fitted phenomenological charge-deposition model constrained by efficiency data, not a measured avalanche charge spectrum or a Townsend coefficient. One auxiliary model parameter set, excluded from primary count. Erratum notice located; parameter review pending. [Model parameters](stocco_et_al_2025/digitized/table_1_model_parameters.csv).

## Remaining access blockers

Naumann Fig.7 and Fonte/Peskov Figs.2,6 re-opened as text; screenshot attempts unsuccessful. Fonte/Peskov Fig.6 fast-charge axis arbitrary units. Fig.2 contains observed four-gap histogram and derived convolution; separate classes when recovered. Fig.3 18 operating conditions already archived; no duplicate count. Other previous extraction blockers remain unresolved. New lead Aielli et al. (2016), Improving the RPC rate capability, DOI 10.1088/1748-0221/11/07/P07014, compares different gaps and delivered charge; prioritize original numeric source.

## Counts and verification

13 new primary representation rows (3 working points, 4 threshold conditions, 1 grouped charge, 4 fit boxes, 1 laser fit), not independent events; 3 new derived ratios of means; 1 auxiliary fitted model parameter set excluded. Cumulative 38415 primary, 210 alternate and 110 derived rows, 99 graphical records, 56 existing PNG comparisons, zero accepted datasets. No new graph digitization or fitting performed by this project. The table generation logic ran online; Node wrapper not separately executed. All gas charge definitions remain source-specific. Source PDF bytes and SHA-256 unavailable; no independent image review.

[Manifest](phase31_manifest.json) · [Reproduction script](scripts/reproduce_phase31.mjs).
