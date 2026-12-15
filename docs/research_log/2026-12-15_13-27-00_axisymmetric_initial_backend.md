# Initial axisymmetric avalanche model development

Record creation: 2026-12-15T13:27:00+02:00 (Europe/Bucharest).

## User request
Begin development of the 2D axisymmetric model proposed by Paulo Fonte.

## Work and decisions
Verified HANDOFF-001 completed, principal checkout synchronized, five coordination tests passed, and previous CI successful. Common protocol v2.0.1 and project adapter preserved unchanged. Main independently advanced to 821087811e8ba9247712fbac53985287dea85b49 before this task; test a61ef06934a28258513746d2131ecce25281f83f; neither modified here. Created separate structured cylindrical finite-volume solver with axial DST-II/prefactored radial tridiagonal Poisson inverse, SI physical electric fields, donor-cell flux, scalar synthetic D_T=D_L, ionization/attachment, stationary ions, absorbing boundaries, SSPRK2 and explicit loss/charge accounting. This is intentionally not full FEM: parallel-plate separability and conservation give a simple fast baseline; later dielectric FEM/anisotropic transport remain open. No changes to existing 1.5D solver or archived data.

Six focused tests passed twice (final 0.56 s, Python 3.13.5 NumPy 2.3.5 SciPy 1.17.0). Manufactured Bessel/sine potential weighted L2 errors 1.260885e-3,3.153586e-4,7.884828e-5 at nr16,32,64. Three repeated 2 ns coupled cases at 7.5 kV/cm, 2.5 mm gap, outer radial wall 1 mm, neutral100 Gaussian sigma50 um, had identical NPZ payload hashes. Final integration times .969/2.033/23.972 s, steps112/124/345, ms per step8.65/16.39/69.49. N~146.2332, RMS radius~72 um, normalized charge residual <2e-16. Earlier four-case launcher interrupted during 40 ns case, no completed long case; preserve partial evidence, not silently counted. Exact source, manifest and test hashes transferred as Git blobs; original transport source blob matches remote cbd5ae36a89aee6a6bf174e6368741b47d655da9. Companion downloadable verification ZIP holds raw arrays and interrupted launcher. No claim of converged strong space charge, physical gas validation, whole-trajectory speed or signal charge. First-order transport, finite radial wall, isotropic diffusion, stationary ions and no dielectric/weighting are material limitations. See fonte1996/docs/AXISYMMETRIC_INITIAL.md and fonte1996/results/axisymmetric_initial/online_smoke_manifest.json.

## Next
AXISYM-001 exact-source local focused tests and three short performance cases, no new physics or repairs by Codex. Prior Python 3.10 legacy workflow test and missing historical ZIPs remain outstanding. After local evidence, develop higher-order transport, anisotropy, domain/time/mesh convergence and weighting diagnostics before repeating synchronized paired studies. No promotions or release. 
