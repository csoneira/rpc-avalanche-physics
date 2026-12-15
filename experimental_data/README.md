# Literature benchmark database

Independent research workstream for comparing reduced-order avalanche space-charge laws with measurements and published numerical simulations. Motivated by P. Fonte, *Timing RPCs: 25 years*, RPC2024, slide 32 ([conference slides](https://indico.global/event/6191/contributions/51306/attachments/25791/44533/P.Fonte%20tRPC%20RPC2024.pdf)).

## Coordination and isolation

Work only on `research/literature-benchmarks` for this collection. Branched from develop 5bf8bb84b32b5ac28978b1e8c2d5b837f145acac. This is an explicitly requested isolated staging workstream, NOT a second coordination authority. The inherited root CONTINUATION.md is a historical snapshot on this branch: never execute or update it here. The live handover remains on origin/develop; Codex owns AXISYM-004 at the recorded base. Do not change solver, tests, CI, existing reports, existing refs or active execution packets. No PR/promotion until the user and authoritative owner coordinate integration. ChatGPT conducts this workstream entirely online: source recovery, PDF/figure extraction, digitization, analysis, verification and GitHub commits. No Codex execution packets, local checkout tasks or agent handoffs for this branch. Keep substantive branch-local notes here; defer authoritative research_log publication until the active owner releases develop.

## Priority hierarchy

1. Experimental: mean charge vs field/voltage, charge spectra, prompt/ionic/total correlations, controlled single-primary avalanches.
2. Numerical: published effective multiplication vs population, complete trajectories (including recovery and attachment), charge-vs-field and cross-gap predictions.
3. Independent gas transport: effective ionization, attachment, drift velocity, diffusion when available; prefer original tables/repositories.

[Catalogue](catalogue.csv) preserves the ten initial targets (initial_order 1–10), additional candidate figures, Lopes leads and transport inputs. P1 = early/high-value; P2 = subsequent. Every candidate is **unverified** until its original paper/panel is inspected. No numerical data or completed digitizations are claimed.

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

The user explicitly authorizes redistribution and in-repository storage of the literature PDFs and raw data for this workstream. Store complete authorized original PDFs, raw numerical files, figure extracts, calibration inputs, derived CSVs and validation overlays under each publication directory; preserve source SHA-256, page and panel, extraction versions and raw/converted units. Record user authorization as provenance, not as an assertion of a particular publisher license. Never reconstruct missing source material. For files exceeding GitHub or connector limits, record the blocker and exact artifact identity; do not silently substitute or claim upload.

## Workflow

1. Recover original PDF or numerical source; verify citation, panel, legend, axes, units, charge definition, event selection and metadata; record SHA-256 and rights.
2. Check existing archives before redigitizing. Keep old evidence immutable and distinguish historical data from newly reviewed values.
3. Prefer original numerical data; otherwise extract vector paths or high-resolution raster panel. Calibrate axes (linear/log), retain calibration references and pixel or vector coordinates. Separate markers, fit curves, simulations and experimental observations; preserve each series.
4. Save raw extraction, script/configuration, reconstructed overlay, residual calibration and digitization uncertainty. Preserve experimental uncertainty separately. For spectra retain bin edges and normalization; avoid treating densely overlapping scatter as exact event data. Keep unknown fields null, not zero.
5. Verify independently against source and document reviewer, date, limits and exclusions. Mark accepted only after source, units, calibration and overlay checks; record any actual publication blocker and source hashes; do not claim a missing artifact has been committed.
6. Only accepted series may enter fits. Identify calibration vs holdout splits before fitting; do not treat simulated predictions as experimental data. Avoid duplicate data across publications. Fit common physical inputs and compare observables with matching weighting field, charge definition, rate, threshold and geometry.

See [data contract](DATA_CONTRACT.md) and [archive leads](ARCHIVE_LEADS.md).
