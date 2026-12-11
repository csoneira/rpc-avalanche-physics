# Single-avalanche trajectory and fixed-geometry HV analysis

Scientific foundation: Paulo Fonte (1996), DOI 10.1109/23.502307. Independent reconstruction/extension; see ../NOTICE.md. This analysis consumes archived data; no detector transport calculations were repeated.

## Observable contract
For each fixed experiment, keep the full chronological trajectory N(t), z_e(t), Qe(t), Qtot(t), ratio and growth diagnostic. z_e is the electron centroid. For the deterministic free-propagation region, compare N(z_e) and charge observables directly with reduced Townsend ODE solutions anchored at the same initial population and charge. Use time for the complete collecting trajectory, because the centroid can stall or reverse and is undefined when N=0. Do not sort a nonmonotone centroid history to manufacture a single-valued propagation curve.

Qe is the cumulative signed electronic induced charge for ideal uniform weighting field 1/g, integrated from solver face fluxes. Qtot_eventual(t)=e*(N_positive(t)-C_cathode(t)) is the eventual induced total charge attributable to pairs generated up to t, assuming complete separation/collection; the ions are stationary in this simulator, so this is not the time-resolved total current or slow induced pulse. The initial neutral seed contributes to the eventual total. The ratio is Qe/Qtot_eventual. Incomplete collection endpoints are provisional.

At fixed geometry, the HV axis is gas-gap voltage V=E0*g. At each voltage, extract the first upward centroid crossings at z=g/4,g/2,3g/4 from adjacent stored snapshots (linear interpolation; ratio recomputed from interpolated charges). Do not alter the gap for these checkpoints. If a trajectory never crosses the plane or starts beyond it, leave the observation missing. At actual completed collection N_in_gap tends to zero; use cumulative collected anode electrons as a separately labeled end observable, not N(g). N(g) in a reduced point-avalanche ODE instead means a virtual propagation endpoint. Only score final charges for completed collection.

## Reanalysis
Strong free example: E=8 kV/cm, R=25 um, g=6 mm, 1800 cells, stop at z_e=4.05 mm. Weak B=1 M3 fit Ns=1.9978967e6 from 67 eligible snapshots up to N=108556, F>=.95; deterministic anchor z=.906795 mm. At z=4.042242 mm, reference N=6.82476e7, Qe=.419591 pC, Qtot=13.32296 pC, ratio=.0314938. M0 predicts 1.39808e10,72.4945 pC,2653.23 pC,.027323; weak M3 predicts 1.38248e7,.319705 pC,4.03751 pC,.079184. The strong-regime charge ratio is overpredicted by a factor ~2.51 even though the fast charge is only ~24% low. No new physical validation or fit to collecting outcomes.

Completed example: E=8.5 kV/cm,R=300 um,g=2.5 mm, peak N=1.82311e7 at 36 ns, final N=18.23 at 63.6392 ns; collection criterion N/peak<1e-6. Final cumulative collected electrons=2.86982e7, Qe=.474817 pC, Qtot=5.72362 pC, ratio=.0829574. Incomplete example: E=8 kV/cm,R=100 um,g=3 mm, N=1.45857e6 at 120 ns; its Qe=.236156 pC and Qtot=3.04832 pC are not final.

Preview fixed g=2.5 mm and R=300 um at 7.5/8/8.5 kV/cm: all complete; see results/trajectory_summary/hv_checkpoints.csv. No new HV simulation needed. All cases still use synthetic transport, not measured RPC gas. No numerical changes. Maximum normalized charge residual 4.50338e-15 and normalized first-moment check 5.73401e-14 across selected histories.

## Reproduce
Extract prior archives fonte1996_radius_field_scan.zip and fonte1996_charge_closure.zip to separate directories. Run from fonte1996:
```bash
OPENBLAS_NUM_THREADS=1 python software/analyze_trajectories.py --radius-root /path/to/radius_scan --charge-root /path/to/charge_closure --output /path/to/new_analysis
```
The script verifies the raw and transport hashes, saves complete trajectory CSVs, independent reduced-model curves, checkpoint table, PNG/SVG plots and an analysis manifest. No solver imports. Exact plotted data and figures are also supplied in the companion trajectory archive. No raw NPZ transfer in this commit.

## Default HV checkpoint resolution: deciles (2026-12-11)

Subsequent HV comparisons should use absolute centroid positions z/g=0.1,0.2,...,1.0, plus an explicitly separate completed-collection observable. The dedicated analysis script `software/analyze_hv_checkpoints.py` accepts selected stored experiment IDs, verifies the common simulation configuration excluding E and gas table hash, then samples first upward crossings using the existing checksum-verified loader. Preserve missing observations with an explicit status. Do not equate 1.0g with complete collection. Earlier quarter-gap outputs remain historical evidence.

For the three archived fields (7.5,8,8.5 kV/cm, g=2.5 mm, R=300 um), the seed starts at z/g~0.16 so 0.1g is unavailable; 1.0g is never reached by the in-gap centroid. All 24 crossings at 0.2g–0.9g and three completed collection values are available. The final population plot is cumulative anode electrons, not in-gap N. Ratio values at 0.9g are 8.4300%,6.6811%,5.9553%, respectively; collection values are 8.4858%,7.2468%,8.2957%. Thus the higher-voltage recovery emerges after the 0.9g checkpoint for this three-point scan. Only synthetic transport, not experimental validation. No new transport solve.

```bash
OPENBLAS_NUM_THREADS=1 python software/analyze_hv_checkpoints.py \
    --charge-root /path/to/charge_closure \
    --case E750000_d2.5_m150 --case E800000_d2.5_m150 --case E850000_d2.5_m150 \
    --output /path/to/new_decile_analysis
```

The CSV includes all requested stages, with missing values explicit. Four PNG/SVG plots and an analysis manifest are saved independently of simulation. Summary ratio table: `results/trajectory_summary/hv_decile_ratio_pct.csv`.
