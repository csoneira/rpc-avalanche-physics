# Low-gain axisymmetric numerical verification through AXISYM-008

Independent extension of Paulo Fonte's 1996 hydrodynamic model (DOI 10.1109/23.502307). This is a numerical verification record, not experimental RPC validation.

## Provisional reference

One synthetic neutral 100-electron seed, Gaussian sigma_r=sigma_z=50 um, truncated at three sigma, z0=.2 mm, 2.5 mm gas gap, 6 kV/cm, isotropic tabulated synthetic flux/temporal transport, stationary ions, uniform gas, ideal planar signal weighting. Reference from AXISYM-008: 48x500, outer radius 1 mm, dr=20.833333 um, dz=5 um, CFL .4, 85 ns, .5 ns saves. 171 states; sampled peak 532.759632173 at 49 ns; first qualifying saved collection 64 ns, preceded by 63.5 ns; Qe=.0423974215821 fC, projected eventual Qtot=.201166765742 fC, ratio 21.075758426%. These quantities are not continuous-time peaks, exact collection crossing, or physical detector charge. The projected total assumes eventual collection without further reactions or side losses.

## Evidence

| Control | Observed sensitivity | Interpretation |
| --- | --- | --- |
| AXISYM-003 | Charge and moment identities near roundoff; complete low-gain collection | Numerical accounting only |
| AXISYM-004 | Axial peak +1.76861%; Qe -.25731%; Qtot -.32191%; radial refinement peak -.000371% | Initial spatial sensitivity |
| AXISYM-005 | Radius 1->2 mm at equal spacing: peak +.0009544%; max saved N difference .00353087% of reference peak | Accept 1 mm wall for this case only |
| AXISYM-006 | dz 10->5 um, fixed radial mesh: peak +.385409%; Qe -.058891%; max saved N difference 2.66212% of reference peak | Collection transient not spatially converged |
| AXISYM-007 | CFL .4->.2 at fixed mesh: max saved N difference .00488975% of reference peak; Qe +.0000246672% | Accept .4 for this case only |
| AXISYM-008 | .5 vs 2.5 ns observation: peak +2.1361946% on same trajectory; segmentation peak +.0000779881%; common-time max N difference .000403924% | Use .5 ns provisionally for sampled observations |

These are successive sensitivity comparisons, not a simultaneous error bound or a formal convergence-order study. The axial comparison changes timestep with mesh; the CFL control shows small observed temporal sensitivity only on the tested mesh. Output cadence clips integration steps in the current driver. A fine-grid sampled peak need not equal a continuous-time maximum. The earlier radial/domain tests use a coarser axial mesh. Low-gain evidence does not justify high-gain or physical RPC claims. Inherited PCHIP tiny-rate warning persists without extrapolation.

Source evidence: [AXISYM-003 charge controls](../../fonte1996/docs/AXISYMMETRIC_CHARGE.md), [AXISYM-004](../research_log/2026-12-15_14-27-59_codex_axisym_004.md), [AXISYM-005](../research_log/2026-12-15_14-52-32_codex_axisym_005.md), [AXISYM-006](../research_log/2026-12-15_15-09-19_codex_axisym_006.md), [AXISYM-007](../research_log/2026-12-15_15-32-21_codex_axisym_007_result.md), [AXISYM-008](../research_log/2026-12-15_15-50-14_codex_axisym_008_result.md). Raw arrays and full analysis JSON preserved separately with recorded checksums.

## Next scientific milestone

Before fitting a reduced alpha(N) model, distinguish intrinsic multiplication from loss of electrons at electrodes. On each saved state reconstruct the local field with the same discrete Poisson operator and evaluate the temporal ionization and attachment rates using the identical transport input. Define I=integral(n_e nu_i dV), A=integral(n_e nu_a dV), P=integral(n_e |v_flux| dV), and L=sum outward electron number fluxes over absorbing walls, evaluated from the discrete RHS. Then dN/dt=I-A-L, alpha_reaction=(I-A)/P, alpha_population=(dN/dt)/P. These are rates per electron drift length, not SST alpha or a derivative with respect to the electron-cloud centroid. F_reaction=alpha_reaction/alpha_nominal only for positive nominal coefficient and nonzero P. L/(I-A) is defined only for positive net reaction. Do not equate loss-driven reduction of N with suppression by space charge. Undefined ratios are null; tiny populations flagged by N/sampled_peak<=1e-6. Instantaneous discrete RHS balance is checked separately, not a finite-difference estimate from sparse saved times.

AXISYM-009 analyzes existing AXISYM-008 data without advancing the simulation. No reduced-model fitting on this weak synthetic example. Subsequent research needs realistic provenance-verified flux and temporal swarm coefficients, separate longitudinal/transverse diffusion, controlled high-gain trajectories and renewed spatial/time/domain verification, weighting/ion modeling as required by the observable, and independent experimental validation.
