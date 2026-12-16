# Axisymmetric alpha-history export

This PARTIAL package exports the 213 saved scalar states from the coarse, fine and long synthetic 9 kV/cm histories. Figures were skipped because the pre-plot PSI full avg10 was 0.41%, above the required <0.1% gate; no plotting process was launched. It contains no raw density arrays. The CSV preserves all 71 half-nanosecond observations per run and the initial contiguous reaction-dominated branch flag (66, 66 and 71 rows).

`export.py --phase all --evidence-root PATH --output PATH` rechecks the six pinned JSON hashes, validates scalar identities, writes the full-precision CSV, and creates the figures when its plotting gate is met. `--phase export` writes only the CSV and metadata; `--phase plot` consumes the CSV only. Python standard library is used for validation/export; plot mode requires the already-installed Matplotlib. No solver, analyzer or NPZ payload is read.

CSV units are encoded in each column name: populations are electron counts, distances are metres, rates are s^-1, alpha/eta are m^-1, and time is ns. `alpha_ionization_m_inv=I/P`, `eta_attachment_m_inv=A/P`, `anode_distance_m=gap-z_centroid`, and `wall_loss_rate_s_inv` is the sum of the three stored wall-loss rates. Remaining coefficient/population fields retain their validated saved values.

Figures show saved markers; connecting lines are visual guides. Frozen model overlays use rounded published parameters and are descriptive evaluations at observed states, not fits or trajectory/charge predictions. The early M3 curve is supported only through 25 ns. The training rectangle uses marginal ranges and does not establish joint support. Histories are synthetic and end at 35 ns; the separate continuation ends at 43 ns with collection unverified. No experimental validation is implied.

Scientific attribution: Paulo Fonte (1996), DOI [10.1109/23.502307](https://doi.org/10.1109/23.502307).

## Resource-gated plotting

Plotting is intentionally absent from this partial export. Before rerunning `--phase plot`, take a fresh read-only host snapshot and require MemAvailable >=1024 MiB, PSI some avg10 <1%, PSI full avg10 <0.1%, and >=800 MiB free on the output volume. If any gate fails, do not launch. When the gate passes, run the script inside a dedicated user scope capped at 256 MiB with zero cgroup swap, nice 10, idle ionice, and a 60-second timeout. The export directory must remain the existing CSV output; plot mode reads that CSV and writes the PNG/SVG files.
