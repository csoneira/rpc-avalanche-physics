# Independent reconstruction of Fonte (1996)

Source: P. Fonte, *A Model of Breakdown in Parallel-Plate Detectors*, IEEE Transactions on Nuclear Science 43(3), 2135–2140 (1996), supplied PDF. This is a research prototype for understanding the paper, not the author's original program or a validated breakdown simulator.

## Run
Python 3 with numpy, scipy, matplotlib. For the dense linear algebra, setting OPENBLAS_NUM_THREADS=1 is recommended.

```
OPENBLAS_NUM_THREADS=1 python fonte_sim.py --n 400 --duration 200 --output run.npz
```

All lengths, fields, speeds, time integration and linear densities in the solver use SI units. The `--duration` option is in ns. `--n` sets the number of cells; `--gain` sets the nominal Townsend gain; `--photo signed|symmetric` changes the solid-angle kernel; `--no-photo` and `--no-space` disable the associated effects. `--cfl` controls the maximum transport time step. The bundled plotting script regenerates the figures from the archived named runs. Dependencies: `pip install numpy scipy matplotlib`.

## Physical reconstruction
- Fixed radius cylinder, 4 mm gap, R = 300 um, radially uniform density. Electrons and positive ions have linear number densities ne, ni; ions are stationary. No diffusion, attachment, or recombination, as in the simplified source equations.
- E is the electron driving field (-physical axial E), positive towards the anode in this convention. The applied field is always present. SI Coulomb field from the finite-radius charged disks is integrated over each piecewise-constant axial cell. Opposite-sign images at the two conducting electrodes are included (nearest images only, as in the paper). Consequently the field integral is not exactly equal to the applied voltage; the residual is recorded.
- Conservative electron transport and local pair creation: d_t ne + d_x(v ne) = alpha |v| ne + S; d_t ni = alpha |v| ne + S. Photoionization S is the exponential nonlocal convolution of impact ionization with M=1e-6 and photon mean free path 500 um. The printed Eq. (6) uses a signed argument in the solid-angle expression, so the default uses it literally. The symmetric option substitutes absolute axial distance, as a physically motivated sensitivity test, not a claim that the author used this alternative.
- Drift law: v=sign(E)*50000*(1-exp(-abs(E)/30000)) m/s. The signed extension for reversed field and the evaluation of the Townsend coefficient using field magnitude are explicit modelling choices.
- Initial truncated Gaussian electron cloud: Ne0=100, sigma0=300 um, centre=-900 um. It drifts from the pre-cathodic region into an initially empty gap. No multiplication or photoionization is modelled outside the gap; the analytical inflow follows the truncated profile in the paper (not renormalized). It injects about 97.07 electrons in the continuum model.
- Gas law: the paper gives alpha/p=A exp(B p^k/E), but does not tabulate A,B,k. At fixed p=20 Torr, use alpha(E)=alpha(E0) exp[C(1/E0-1/|E|)], with E0=7.5 kV/cm estimated from Fig. 2, C=30 kV/cm as a rough estimate of the Ar+TEA curve shape in Fig. 1, and alpha(E0)=ln(4e6)/d. C is NOT a precision digitization or a fitted gas transport coefficient. The field is adjusted consistently if nominal gain is changed. No parameters were tuned to reproduce the published current.
- Numerical method: explicit second-order SSP Runge-Kutta with minmod-limited conservative upwind transport, approximate face drift velocities, adaptive CFL and local reaction-rate constraints, approximate boundary fluxes, and midpoint photon convolution. This is not the characteristic-based incremental scheme of Eqs. (7)-(12) in the paper, for which the derivation is not supplied. Negligible negative roundoff is clipped, a substantial positivity failure stops the run. The electron-induced current is evaluated with the uniform parallel-plate weighting field: I=e/d integral ne v dx.

## Results and limitations
The early current precursor is reproducible between grids (about 70 uA around 87 ns); the late current is not mesh converged. The paper's example displays a different precursor magnitude and much earlier subsequent streamer pulse. The signed photoionization kernel gives a delayed second rise; the symmetric and disabled alternatives do not produce a comparable rise within 200 ns in this test. This is a sensitivity observation, not a validation of either kernel. No streamer propagation speed or breakdown threshold is claimed. In particular, do not use this prototype as a quantitative predictor of the full discharge.

The archived runs cover 200, 400, 800 and 1200 cells (1200 to 140 ns), half-CFL at 400 cells, symmetric kernel, no photoionization, and Townsend-only controls. Absolute charge-balance residual and voltage-integral error are available per saved time in `history`. The early low-field solution is a useful starting point for checking the author's original gas-law and photoionization conventions before pursuing the late regime.

## Output
NPZ keys: x (m), t (ns), ne and ni (1/m), E (V/m, driving field), history columns: total electrons, total ions, induced current (uA), minimum and maximum driving field (kV/cm), voltage defect (V), net cathode inflow (electrons), net anode outflow (electrons), particle-balance residual (electrons). Each history row corresponds to a recorded time. The arrays are deterministic fluid densities, not microscopic integer counts.
