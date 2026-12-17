# Modern transport backend: initial implementation and evidence
Paulo Fonte's 1996 cylindrical model remains the scientific foundation (DOI 10.1109/23.502307; see ../NOTICE.md). The historical dense and FFT solvers and their result checksums are unchanged. This is a separate avalanche-regime extension, not a validated streamer simulator.

## Literature and data policy

1. Riegler, Lippmann and Veenhof, Detector physics and simulation of resistive plate chambers, NIM A 500 (2003), 144–162. https://www.sciencedirect.com/science/article/abs/pii/S0168900203003371
2. Lippmann and Riegler, Space charge effects in resistive plate chambers, NIM A 517 (2004), DOI https://doi.org/10.1016/j.nima.2003.08.174. Motivates field-dependent transport and longitudinal/transverse diffusion.
3. Nijdam, Teunissen and Ebert, The physics of streamer discharge phenomena (2020), https://doi.org/10.1088/1361-6595/abaa05. Drift–diffusion–reaction fluid equations, charge balance, LFA and its limitations.
4. Wang, Sun and Teunissen, A comparison of particle and fluid models for positive streamer discharges in air (2022), https://doi.org/10.1088/1361-6595/ac417b. Supports using flux transport with temporal rates for a classical fluid model; air comparison does not validate RPCs.
5. Stocco, Metting van Rijn and Franck, Pulsed Townsend electron and ion swarm parameter measurements of the trigger RPC standard mixture (2024), https://doi.org/10.1016/j.nima.2024.169441. Sections 1–4 distinguish bulk and flux velocities, temporal rates, PT and SST coefficients. Measurements support revised R134a cross sections in Magboltz 11.19 in the investigated trigger range, with remaining diffusion and other discrepancies. Positive ions roughly three orders slower than electrons. Dataset https://www.lxcat.net/ETHZ.
6. Fan et al., Precise measurement of gas parameters in a realistic RPC configuration (2022), https://doi.org/10.1016/j.nima.2021.166124; data https://doi.org/10.14278/rodare.1377. Independent effective-coefficient and velocity comparison, not a complete set of separate temporal rates.
7. Garfield++ 2025 status presentation, https://indico.cern.ch/event/1489983/contributions/6363875/attachments/3021531/5331074/Slides.pdf, slide 3. Gas format v13 includes flux/bulk velocity and TOF ionization/attachment rates. Pin the version/cross-section set; 11.19 is a documented reference, not a claim that it is the latest.

The RODARE data download and numerical LXCat tables could not be retrieved here, and Magboltz/ROOT are not installed locally. No numerical RPC transport curve is claimed or manufactured. Generate or retrieve a versioned table using Magboltz with updated R134a cross sections, record exact composition (first target 95.2/4.5/0.3 R134a/iC4H10/SF6), pressure, temperature, B=0, field grid, Monte Carlo statistics/uncertainties, software version and raw output. Validate against Stocco and Fan at their respective mixture and measurement conventions. Do not equate the measured SST alpha with a local temporal source or bulk drift with microscopic flux. For timing RPCs, obtain a separately documented timing mixture and extend the table to its actual field range. Do not transfer the Ar+TEA coefficients to RPC gas.

## Implemented physics

Linear number densities ne, npos, nneg, cylindrical radius fixed. Electron continuity is d_t ne = -d_x Gamma + (nu_i - nu_a) ne, Gamma = v_flux ne - D_L d_x ne. Stationary ion equations d_t npos = nu_i ne and d_t nneg = nu_a ne. The electrostatic source is e(npos-ne-nneg). This preserves local reaction charge exactly. Initial finite neutral packet inside the gas, absorbing boundaries, no cathode feed. No photoionization is implemented in this backend: do not infer breakdown predictions. Geometry and initial seed are configurable; nearest-image cylinder electrostatics retained, still approximate, no dielectric multilayer or exact voltage enforcement. Fixed radius, no transverse diffusion or ion drift yet; no detachment, recombination or nonlocal energy transport.

## Input and analysis contract

CSV columns E_V_m, flux_speed_m_s, D_L_m2_s, ionization_s_inv, attachment_s_inv. All SI, nonnegative, strictly increasing field. D_L is a physical diffusion coefficient (m2/s), not a spatial spread per square root of length. Use temporal rates per electron per second. If using a rate coefficient in m3/s multiply by the actual gas number density; do not do so again for a rate in s^-1. For a spatial rms diffusion coefficient dL in m/sqrt(m), D_L = dL^2 * speed / 2 only if the speed and diffusion conventions are consistent. Preserve original units and conversion script. For E/N use N_g=p/(k_B T) under ideal-gas assumptions; 1 Td=1e-21 V m2. The table is tied to one thermodynamic state; no automatic density scaling.

Metadata JSON must state source, mixture, pressure_Pa, temperature_K, data_kind, convention=flux_temporal, B_T=0. Include exact generator version, cross-section source and uncertainty metadata for research runs. PCHIP interpolation, no extrapolation; simulation stops when local fields exceed support. Only synthetic fixtures exist now; explicit --allow-synthetic required. Provenance metadata is declarative, not independent verification of the data.

A modern diagnostic uses alpha_drift = integral[(nu_i-nu_a) ne dx]/integral[abs(v_flux) ne dx], excluding boundary losses. This is not automatically SST or PT alpha. F is normalized by nominal positive alpha_drift; nonpositive nominal yields undefined F. No M3 fit or precollection classification yet. The earlier sensitivity hypothesis should use the derivative of the consistently defined positive net coefficient and be checked against PT/SST data separately.

## Verification and reproduction

From fonte1996/:
```bash
OPENBLAS_NUM_THREADS=1 pytest -q tests/test_modern.py
OPENBLAS_NUM_THREADS=1 python software/run_modern.py tests/fixtures/modern/experiment.json --output results/modern_smoke/run01 --allow-synthetic
python software/analyze_modern.py results/modern_smoke/run01 --output results/modern_smoke/run01/analysis/check
```

Six local tests passed: interpolation/range, growth/attachment balance, net negative growth, diffusion refinement, coupled charge balance, absorbing collection. End-to-end synthetic 2 ns run reached Ne=122.1402169 from 100; analytic constant net rate 1e8/s gives 122.1402758. Final charge residual -3.47e-14 electron units. Independent analysis reads checksummed raw data. First-order upwind versus limited MUSCL variance growth for D=0.1 m2/s, v=1e5 m/s, t=2 ns, exact increment 4e-10 m2:
| cells | upwind (m2) | MUSCL (m2) |
|---:|---:|---:|
|200|4.4e-9|8.890329e-10|
|400|2.4e-9|5.175240e-10|
|800|1.4e-9|4.292587e-10|
MUSCL error is still about 7.3% at 800 cells. These are manufactured tests, not measured gas inputs. No physical transport, strong-suppression, streamer, temporal convergence or exact electrode benchmark has been completed.

The runner currently consumes one resolved fixed-experiment JSON, preserving simulation/analysis separation and immutable input copies; general proposal integration and a version-specific Magboltz exporter are pending. Before running a new physical sweep: acquire complete flux/temporal transport tables; verify swarm growth, diffusion and drift against independent data; enforce common comparison domain and uncertainty; perform mesh/time-step refinement; then compare one physical change at a time. Transverse expansion and dielectric electrodes are high-priority subsequent proposals, followed by gas-specific photoionization/ion transport only with defensible data.

## Further primary references and acquisition priorities

- Metting van Rijn, Biagi and Franck, *Electron scattering cross sections of 1,1,1,2-tetrafluoroethane (R134a)*, J. Phys. D: Appl. Phys. 57 (2024) 355202, https://doi.org/10.1088/1361-6463/ad4f99. Primary publication for the revised R134a electron-scattering cross-section set. Use alongside the mixture-level validation of Stocco et al., not as a substitute for a complete mixture transport table.
- Bianchi, *Advancements in the simulation of environmentally friendly gas mixtures for Resistive Plate Chambers*, NIM A 1075 (2025) 170318, https://doi.org/10.1016/j.nima.2025.170318. MATOQ comparisons with experimental swarm data for HFO-based mixtures at atmospheric pressure and room temperature; motivates a later distinct gas-mixture proposal.
- Lippmann, Riegler and Schnizer, *Space charge effects and induced signals in resistive plate chambers* (2003), https://www.sciencedirect.com/science/article/abs/pii/S0168900203012701. Three-layer dielectric electrostatics provides an RPC-specific starting point for replacing the historical nearest-image conducting-boundary kernel.

First acquire the trigger-mixture transport table and validate it against the 2024 pulsed Townsend data at their actual thermodynamic states and measurement conventions. For timing RPCs, Fan et al. provide a separate benchmark under operating conditions; the earlier Riegler et al. timing-mixture examples are not the same gas as the trigger mixture. Do not extrapolate the trigger study's field range (up to 330 Td) to all timing conditions. At 101325 Pa and 293.15 K, the ideal-gas conversion gives approximately 399.5 Td at 100 kV/cm, before local space-charge excursions. This is a scale estimate, not a measured operating point or a transport table. Sample both suppressed and enhanced fields on an adequate grid, including the attachment-dominated regime. The physical run must stop rather than extrapolate beyond that support.

Reverification: all six local tests passed again; the four modern scripts, three synthetic fixture files, and regression test file match the committed Git blobs byte for byte. No numerical RPC transport data were added during this follow-up. The synthetic end-to-end output is available in the companion verification ZIP; it is not physical validation.
