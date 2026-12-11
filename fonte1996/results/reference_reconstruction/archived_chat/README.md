# Archived conversation calculations

This run records the original independent Fonte 1996 reconstruction, not new simulations. The [archive index](ARCHIVE_INDEX.json) records all eleven fixed experiments, their completion status and SHA-256 checksums. The 800- and 1200-cell extended runs stopped at 249.15 and 251.42 ns respectively, before their requested horizons. Neither is a validated streamer prediction.

## Available in Git

- [Historical table exports](analysis/historical_csv_exports/): reference time series, effective alpha, M3 fit-window table, validation table and 1200-cell front diagnostics.
- [M3 fit](analysis/historical_csv_exports/m3_fit.svg) and [effective alpha](analysis/historical_csv_exports/alpha_vs_N.svg).

The CSVs were transferred through a table reader: trailing digits, NaN formatting and line endings may differ from the original CSV bytes. Treat these as convenience exports, not the canonical raw data.

## Original raw arrays and visualizations

The original binary results are supplied in the separate `fonte1996_archived_results.zip` companion archive from the migration conversation. It includes all eleven unmodified NPZ files, original plots, GIFs, CSVs, the canonical `run_manifest.json` and `SHA256SUMS`. Extract at repository root and verify:

```bash
unzip ~/Downloads/fonte1996_archived_results.zip -d .
(cd fonte1996/results/reference_reconstruction/archived_chat && sha256sum -c SHA256SUMS)
```

The archive's raw arrays and historical originals are not in Git until that import is performed. Do not silently substitute rerun results for these files. Original package versions were not recorded. The archive index lists the known intended configuration including historically inferred M and durations.

For re-analysis of the 140 ns reference after import:

```bash
cd fonte1996
python software/analyze_proposal.py results/reference_reconstruction/archived_chat --allow-partial --point reference-000 --analysis-id reference_fit
```

The explicit partial flag is required because the archive includes two stopped experiments. The selected reference point itself completed. To animate the extended 1200-cell run, select `extended_1200-000` and specify `--gif --gif-stop-ns 247`. Use a fresh analysis ID for each invocation.
