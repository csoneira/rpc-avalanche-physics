# Deterministic avalanche growth and electrode effects in RPCs

**Consolidated research report | 11 December 2026**  
RPC avalanche physics · Cylindrical hydrodynamic model  
Status: controlled numerical research, not experimental validation

## Executive summary

The project seeks a compact population-dependent Townsend law capable of predicting the deterministic avalanche trajectory $N(z)$ and the electronic charge $Q_e$, eventual total charge $Q_{\mathrm{tot}}$, and their ratio. The scientific foundation is Paulo Fonte's 1996 cylindrical avalanche and breakdown model [1]. The software is an independent reconstruction and extension of his published model, not his original code. His scientific attribution is preserved throughout.

The recent studies progressed from weak-space-charge scaling to a charge-conservative drift–diffusion–attachment formulation, then to strong suppression and synchronized confined versus remote-electrode propagation. The latter is now the preferred reference experiment.

| Main result | Numerical evidence |
|---|---|
| Weak-space-charge scaling | A logarithmic gas sensitivity variable reduces the residual error by about 31× across four controlled gas laws. |
| Growth-based closure | Weak-growth M3 fits give $B\simeq 1$; the charge ratio is predicted to about 2.1% mean relative error on ten completed cases. |
| Strong space charge | At 8.5 kV/cm, $R=100$ µm, weak M3 underpredicts the free reference endpoint population by 83–85%. |
| Boundary influence | At 8.5 kV/cm and $z_c=0.9g$, confined population exceeds the remote value by 9.28% (8.70% at the same time on a refined mesh). |
| Remote boundary check | Doubling the electrode padding changes the checked decile quantities by less than 0.07%. |

**Interpretation.** A simple growth-based Townsend closure remains worth developing, but calibration in weak space charge is insufficient for strong suppression. Electrode effects and collection should be investigated separately from intrinsic propagation. The latest paired campaign is a controlled comparison, not yet a predictive RPC model: the gas table is synthetic, ions are stationary, the radius is fixed, and the electrode kernel is approximate.

**Scope.** This report synthesizes archived investigations recorded on the research branch through commit `fa8680f`; the logging audit at `cedbb08` is also retained. No new transport solve or refit was performed for this report. Source paths and companion archives are listed at the end.

<!-- pagebreak -->
## 1. Transport modernization and effective multiplication

The historical reconstruction uses a uniform-radius cylindrical charge distribution and an approximate gas law. The modern backend incorporates distinct local flux drift velocity $v$, longitudinal diffusion coefficient $D_L$, ionization frequency $\nu_i$, and attachment frequency $\nu_a$. The density equations are [2–5]

$$\frac{\partial n_e}{\partial t}+\frac{\partial\Gamma_e}{\partial z}=(\nu_i-\nu_a)n_e,\qquad \Gamma_e=v n_e-D_L\frac{\partial n_e}{\partial z},$$

$$\frac{\partial n_{\mathrm{pos}}}{\partial t}=\nu_i n_e,\qquad \frac{\partial n_{\mathrm{neg}}}{\partial t}=\nu_a n_e,\qquad \rho=e(n_{\mathrm{pos}}-n_{\mathrm{neg}}-n_e).$$

The conservative finite-volume implementation uses limited MUSCL fluxes and SSP-RK2 time integration. A tabulated SI input interface with shape-preserving interpolation rejects fields outside support. Six synthetic regressions passed; the diffusion variance increment at 800 cells was $4.293\times10^{-10}$ m² versus the exact $4.000\times10^{-10}$ m² (7.3% error). That test verifies numerical transport, not RPC gas data.

For the recent campaigns, define $u=E/(750\ \mathrm{kV/m})$ and $a_r=\ln(4\times10^6)/(4\ \mathrm{mm})$. The explicitly synthetic transport uses $v=5\times10^4 u^{0.6}$ m/s, $D_L=0.05(0.7+0.3u)$ m²/s, $\nu_i=1.25va_r\exp[4(1-1/u)]$ and $\nu_a=0.25va_r$. These expressions are assumptions, not measurements or Magboltz outputs. No photons are included in this modern branch.

Two coefficients must be distinguished. The superscript “net” denotes the conventional effective Townsend coefficient α*. The drift-weighted microscopic net coefficient is

$$\alpha_{\mathrm{micro}}^{\mathrm{net}}(t)=\frac{\int(\nu_i-\nu_a)n_e\,dz}{\int |v|n_e\,dz}.$$

The target of the reduced model is instead the observed growth coefficient, with $N=\int n_e\,dz$ and electron centroid $z_e$:

$$\alpha_g^{\mathrm{net}}(t)=\frac{d\ln N/dt}{dz_e/dt}=\frac{1}{N}\frac{dN}{dz_e}.$$

It is meaningful as an intrinsic growth closure only before appreciable collection, for advancing centroid and positive growth. The population loss during collection must not be reinterpreted as microscopic attachment. Published bulk, flux, temporal and steady-state Townsend quantities are also not generally interchangeable [4,5].

<!-- pagebreak -->
## 2. Reduced variables: weak-space-charge evidence and limitations

The candidate M3 law is $F=\alpha^{\mathrm{net}}/\alpha_0^{\mathrm{net}}=[1+X^B]^{-1}$, with $X=N/N_s$ or a generalized scaled population. For small field perturbations and nearly invariant charge geometry,

$$1-F\simeq kN S(E_0),\qquad S(E_0)=\frac{\partial\ln\alpha_0^{\mathrm{net}}}{\partial E_0}.$$

The coefficient $k$ represents the charge-geometry-dependent electrostatic coupling. For the historical inverse-field exponential law, $S\propto E_0^{-2}$. The first seven-field sweep (7–8.5 kV/cm) gave $p=-2.110$, $B=0.999$, with $X=(N/N_{s,r})(E/E_r)^p$ on common weak support; suppression reached only 0.28% in the fit interval. The corresponding 2,400-cell result was $p=-2.109$.

Twelve controlled matched-gain cases across four analytical gas laws reduced the weak-support RMSE from $6.57\times10^{-4}$ (population only) to $2.11\times10^{-5}$ (logarithmic sensitivity). This establishes a useful first-order scaling in the model, not a universal nonlinear saturation curve. Three planned refined cases were interrupted; two coarse cases reached stopping conditions.

The modernized seven-field scan (14 completed runs at 600 and 1,200 cells) changed the result. Its best empirical $p$ was −1.449, while fixed −2 predicted the two held-out fields better over common weak support. The sensitivity variable alone no longer improved the fit. At $N=30,000$, the directly evaluated $k_{\mathrm{field}}=(E_0-\langle E\rangle)/N$ increased from 0.00657 to 0.00831 V/m per electron across 7–8.5 kV/cm. Including this solved coupling recovered first-order suppression to within 0.08% relative error at that population. This is diagnostic, not an independently predictive closure.

| Model or scaling | Weak-support finding |
|---|---|
| Historical inverse-field law | $N/E^2$ motivated by gas sensitivity; $B\approx1$. |
| Four matched-gain gas laws | $NS(E)$ substantially improves collapse. |
| Modern transport | $k$ varies with field, attachment and charge geometry; $NS(E)$ alone is insufficient. |

Because all these common-support fits use weak suppression, their inferred characteristic populations and exponents should not be treated as measured saturation scales. Different seed and transport choices also prevent attributing the change to a single physical ingredient.

<!-- pagebreak -->
## 3. Growth-based Townsend closure and charge validation

For the deterministic ODE, let $J=\int N\,dz$. In the ideal uniform weighting field $1/g$ and constant drift-length attachment coefficient $\eta_0$, the model is

$$\frac{dN}{dz}=\frac{\alpha_0^{\mathrm{net}}N}{1+(N/N_s)^B},\qquad \frac{dJ}{dz}=N,$$

$$Q_e=\frac{eJ}{g},\qquad Q_{\mathrm{tot}}=e(N+\eta_0J).$$

The second expression assumes a neutral initial seed, negligible cathode electron losses and eventual charge separation; it requires an attachment closure rather than net multiplication alone. For independently anchored trajectories, retain the accumulated $J$ and created-pair count at the anchor. The hydrodynamic $Q_e$ integrates signed face flux; $Q_{\mathrm{tot}}$ is the eventual charge attributable to created pairs, not an instantaneous ion pulse.

The 28-experiment growth/charge campaign used fields 7.5, 8.0 and 8.5 kV/cm, a 6 mm free reference, actual gaps 2–4 mm, $R=300$ µm, and a 100-electron seed. Weak-growth M3 fits (first 5% suppression) gave $N_s=1.604,1.702,1.859\times10^7$ and $B=0.9825,0.9873,0.9907$. No collecting-gap data were used to calibrate these fits. Ten fully collected coarse cases were scored; six collecting cases across both meshes did not complete and were excluded from final-charge scoring.

| Model | $Q_e$ MAPE | $Q_{\mathrm{tot}}$ MAPE | Ratio MAPE |
|---|---:|---:|---:|
| M0 (constant Townsend) | 41.73% | 74.03% | 13.00% |
| Virtual free cutoff | 13.46% | 8.93% | 4.98% |
| Microscopic weak M3 | 8.34% | 7.90% | 2.31% |
| Full-growth M3 | 11.78% | 12.10% | 2.35% |
| Weak-growth M3 | 7.40% | 8.69% | 2.12% |
| Shared $B=1$ | 7.81% | 9.33% | 2.38% |
| Shared $B=1$ + correction | 3.15% | 3.26% | 2.38% |

MAPE: mean absolute percentage error. The last row applies an exploratory linear drift–diffusion first-passage correction to both charges; no final-charge data were used to calibrate it. No-space-charge controls found actual-to-virtual charge factors of approximately 1.12–1.16, but a ratio change below 0.2%. The correction improves aggregate absolute charges, not all individual cases. Maximum corrected errors remain about 14% ($Q_e$), 13% ($Q_{\mathrm{tot}}$) and 11% (ratio). It is not a validated nonlinear collection model.

<!-- pagebreak -->
## 4. Strong space charge: radius scan and trajectory-level failure

The 33-experiment radius/field study reduced $R$ from 300 to 25 µm at 8 kV/cm and increased the field to 9.5 kV/cm at $R=100$ µm. Smaller transverse scales are motivated by RPC diffusion studies [3,6], but the fixed uniform-cylinder radius is not a measured Gaussian diffusion radius.

| $R$ (µm), 8 kV/cm | Weak $N_s$ | Weak $B$ | Minimum eligible $F_g$ |
|---:|---:|---:|---:|
| 300 | 1.702e7 | 0.987 | 0.354 |
| 150 | 7.956e6 | 0.973 | 0.363 |
| 100 | 5.611e6 | 0.965 | 0.343 |
| 50 | 3.526e6 | 0.953 | 0.304 |
| 25 | 2.514e6 | 0.943 | 0.288 |

The empirical weak-radius fit gave $N_s=5.088\times10^6(R/100\ \mu\mathrm{m})^{0.680}$ with fixed $B=1$. At 8.5 kV/cm, $R=100$ µm, the coarse free trajectory reached $F_g=0.225$ and last eligible $N=3.862\times10^8$. Weak M3 predicted only $5.60\times10^7$ ($B=1$) or $6.39\times10^7$ (fitted $B$); a full-window fit predicted $2.93\times10^8$, still 24.2% low. The high-field refined reference stopped at the transport-table limit, so this endpoint is not numerically converged. Only six actual collecting cases completed, all predominantly weak before collection.

![Figure 1. Single free trajectory at 8 kV/cm, R = 25 µm, g = 6 mm. Weak M3 overpredicts the eventual charge ratio at large populations.](figures/01_strong_ratio.png){width=95%}

At the last common comparison position, 4.042 mm, the hydrodynamic reference gives $N=6.82\times10^7$, $Q_e=0.420$ pC, $Q_{\mathrm{tot}}=13.32$ pC and ratio 3.15%; weak M3 gives $1.38\times10^7$, 0.320 pC, 4.04 pC and 7.92%. A fit to weak $\alpha_g$ therefore does not ensure accurate charge-ratio evolution in strong space charge.

<!-- pagebreak -->
## 5. Preferred experiment: synchronized confined and remote propagation

Each applied field now has a matched pair with identical initial charge distributions, gas transport, radius and local nominal field. The remote geometry shifts both electrodes away while translating the seed and preserving its position relative to the original detector.

| Quantity | Confined | Remote |
|---|---:|---:|
| Cathode position (mm) | 0 | −5 |
| Anode position (mm) | 2.5 | 7.5 |
| Gap (mm) | 2.5 | 12.5 |
| Initial centroid in detector coordinates (mm) | 0.2 | 0.2 |
| Seed population / sigma | 100 / 50 µm | 100 / 50 µm |
| Cylinder radius | 100 µm | 100 µm |

The 42 recorded runs comprise 17 matched field pairs (5.5–9.5 kV/cm, step 0.25 kV/cm), four farther-electrode references (22.5 mm gap) and four refined-mesh cases. The confined voltage spans 1.375–2.375 kV; nominal synthetic $\alpha_0^{\mathrm{net}}$ spans 0.159–10.077 mm⁻¹. Mesh spacing is 6.67 µm, with selected 3.33 µm checks. The time horizon is 85 ns.

**Correspondence:** time is the independent matching coordinate; both observables are plotted at the confined centroid $z_c(t)$. The free centroid $z_f(t)$ is retained separately. At each voltage, define $t_j$ by the first upward crossing $z_c(t_j)=jg/10$. Evaluate both trajectories at the same $t_j$ by interpolation. No sorting of nonmonotone centroid histories, extrapolation or invented $1.0g$ sample is permitted.

For the remote arm, the electronic charge is reweighted by $G/g$ (remote gap $G$), equivalent to a common virtual weighting field $1/g$. It is a comparison diagnostic rather than the physical signal of the remote detector. The eventual pair charge is $e(N_{\mathrm{pos}}-C_{\mathrm{cathode}})$, subject to complete separation assumptions. At completed collection distinguish confined cumulative anode electrons from remote in-gap population.

![Figure 2. Synchronized population at 8.5 kV/cm. Both curves use the confined centroid as horizontal coordinate, without independently aligning their propagation histories.](figures/02_paired_population.png){width=95%}

<!-- pagebreak -->
## 6. Paired trajectories and voltage-dependent electrode influence

At high fields the confined avalanche grows more rapidly than the remote reference before appreciable collection. At 8.5 kV/cm and $0.8g$, the population enhancement is 0.654%, with cumulative loss fraction $1.13\times10^{-10}$. At 9 kV/cm the corresponding enhancement is 1.848%, with loss fraction $5.65\times10^{-14}$. This is evidence for an electrode-response effect within the present approximate electrostatic model.

![Figure 3. Time-synchronized charge ratio at 8.5 kV/cm, plotted against the confined centroid. The curves terminate at their common available time interval. Neither establishes final collection.](figures/03_paired_ratio.png){width=95%}

At $0.9g$, differences become considerably larger. The reported difference is $100(Y_c/Y_f-1)$, evaluated at the same time.

| Field (kV/cm) | $\Delta N$ | $\Delta Q_e$ | $\Delta Q_{\mathrm{tot}}$ |
|---:|---:|---:|---:|
| 7.50 | −0.03% | +0.04% | +0.14% |
| 8.00 | +1.52% | +0.56% | +1.49% |
| 8.50 | +9.28% | +2.67% | +8.56% |
| 9.00 | +22.36% | +7.08% | +27.03% |
| 9.25 | +28.92% | +10.03% | +37.17% |

At 8.5 kV/cm the refined mesh gives +8.70% population enhancement at the identical coarse-checkpoint time. At 9 kV/cm about 4.23% of generated charge has already been collected by $0.9g$, so the later divergence is not attributable exclusively to image fields. The 9.25 kV/cm result has no mesh refinement. The findings cannot yet be generalized quantitatively to dielectric RPC electrodes.

<!-- pagebreak -->
## 7. HV scans at fixed geometry and successive propagation stages

The standard voltage plots superimpose $Y(V,0.1g),Y(V,0.2g),\ldots,Y(V,0.9g)$ for the confined and synchronized remote arms. $Y$ may be $N$, $Q_e$, $Q_{\mathrm{tot}}$ or their ratio. A separate collection endpoint is plotted only when it is actually available; at collection the anode count and in-gap population are different observables.

![Figure 4. Charge ratio against nominal gas-gap voltage for each decile. Solid curves denote confined propagation; dashed curves denote the matched remote reference at the same time.](figures/04_hv_ratio.png){width=95%}

The full 17-field scan reaches $0.1g$–$0.8g$ in every pair, with 16 available comparisons at $0.9g$ and none at exactly $1.0g$. Eleven confined main simulations complete collection; three retain electrons at the time horizon and three stop at numerical/transport-support conditions. Eight remote simulations stop before the horizon. Only ten matched completed-collection times are available. At 8 kV/cm the remote reference stops before confined collection. No high-field final charges should be inferred from these incomplete trajectories.

The prior three-field scan at $R=300$ µm showed a final charge-ratio minimum followed by recovery, whereas its intermediate decile curves decreased with voltage; this recovery emerged after $0.9g$. The present broader $R=100$ µm paired scan resolves earlier electrode effects, but the high-field final-collection problem remains open. These are distinct campaigns with different seeds and radii, not interchangeable data.

<!-- pagebreak -->
## 8. Numerical evidence, limitations and next research proposal

| Verification in paired campaign | Result |
|---|---|
| Farther-electrode sensitivity at 7, 8, 8.5, 9 kV/cm | Maximum relative $N$, $Q_e$, $Q_{\mathrm{tot}}$ changes below 0.064%; ratio below 0.012%. |
| Spatial refinement | Selected decile quantities change by up to 2.09% at 8.5 kV/cm. |
| Charge-balance residual | Maximum normalized residual $6.87\times10^{-15}$. |
| Discrete moment identity | Maximum relative discrepancy $7.85\times10^{-14}$. |

The distance test supports the remote geometry as effectively free **within the tested interval and kernel**, not as an exact infinite-domain solution. The high-field solver stops are not evidence of physical breakdown. Time-step convergence, realistic gas data, transverse expansion, full conducting-plane image convergence and dielectric electrode response remain outstanding. Stationary ions preclude prediction of a slow induced pulse; the eventual total charge assumes subsequent separation. The original paper's scientific model remains the foundation.

**Next bounded proposal.** Calibrate M0–M3 on eligible remote trajectories alone. Compare complete $N(t)$ and $N(z)$, charge trajectories, and synchronized HV deciles against the confined arm. Separate weak-window, full-window and direct population fits; reserve fields for held-out prediction. Retain the same deterministic anchor and independently defined attachment closure. Do not optimize against incomplete final charges. Only introduce a boundary correction if the simple closure fails in a reproducible manner. Obtain traceable flux/temporal swarm inputs for documented RPC mixtures, and establish mesh, time and electrostatic convergence before making physical predictions.

### Scientific references

[1] P. Fonte, *A Model of Breakdown in Parallel-Plate Detectors*, IEEE TNS 43(3), 2135–2140 (1996). DOI: 10.1109/23.502307.

[2] W. Riegler, C. Lippmann and R. Veenhof, *Detector physics and simulation of resistive plate chambers*, NIM A 500, 144–162 (2003). DOI: 10.1016/S0168-9002(03)00337-1.

[3] C. Lippmann and W. Riegler, *Space charge effects in resistive plate chambers*, NIM A 517 (2004). DOI: 10.1016/j.nima.2003.08.174.

[4] S. Nijdam, J. Teunissen and U. Ebert, *The physics of streamer discharge phenomena* (2020). DOI: 10.1088/1361-6595/abaa05.

[5] Stocco, Metting van Rijn and Franck, *Pulsed Townsend electron and ion swarm parameter measurements of the trigger RPC standard mixture* (2024). DOI: 10.1016/j.nima.2024.169441.

[6] González-Díaz, Chen and Wang (2011). DOI: 10.1016/j.nima.2011.05.039. Diffusion-scale estimates cited in the radius study.

<!-- pagebreak -->
## Appendix. Evidence and reproducibility

All quantities in this report are summaries of previously archived simulations, not new runs. Consult the authoritative source reports and original manifests for exact settings, eligibility masks, fit windows, raw array checksums, stopping status and analysis scripts. The Markdown report and Word export are a consolidated presentation, not a replacement for the underlying data.

| Source report under `fonte1996/docs/` | Companion archive |
|---|---|
| `FIELD_SWEEP_RESULTS.md` | `fonte1996_field_sweep.zip` |
| `GAS_SENSITIVITY.md` | `fonte1996_gas_sensitivity.zip` |
| `MODERN_TRANSPORT.md` | `fonte1996_modern_transport_verification.zip` |
| `MODERN_HV_RESULTS.md` | `fonte1996_modern_hv_scan.zip` |
| `GROWTH_CHARGE_RESULTS.md` | `fonte1996_charge_closure.zip` |
| `RADIUS_FIELD_RESULTS.md` | `fonte1996_radius_field_scan.zip` |
| `TRAJECTORY_ANALYSIS.md` | `fonte1996_trajectory_analysis.zip`, `fonte1996_hv_deciles.zip` |
| `PAIRED_ELECTRODE_SCAN.md` | `fonte1996_paired_electrode_scan.zip` |

Repository: `csoneira/rpc-avalanche-physics`  
Branch: `research/fonte1996-proposal-workflow`  
Scientific source revision: `fa8680f6ae49456173d28ec28ed66d2f07db93d3`  
Documentation audit revision: `cedbb08561db82f65ff52284944f102489c80c8c`

The repository contains research summaries, selected numerical tables, source code and timestamped interaction records. Several exact executed scripts and the large raw NPZ datasets remain in the corresponding companion archives rather than Git. Each archive has its own checksum manifest. Preserve these files and the original solver source hashes. Reports should not silently regenerate or overwrite evidence.

### Figure provenance

Figure 1: `trajectory_study/results/free_strong_ratio_z.png`, extracted from the single-trajectory analysis. Figures 2–4: `paired_electrodes/analysis/verified/E850000_N_z.png`, `E850000_ratio_z.png` and `hv_ratio.png`, respectively. They are copies of the previous analysis plots, not newly computed numerical curves. The portable report bundle includes these figure files.

### Attribution

Credit for the original cylindrical hydrodynamic model belongs to Paulo Fonte (1996). See `fonte1996/NOTICE.md` and `fonte1996/CITATION.bib`. This report describes independently reconstructed software and subsequent numerical investigations. It does not imply authorship, endorsement or review of the software by Fonte. No new software license is assigned.
