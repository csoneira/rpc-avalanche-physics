# Modernizing the Fonte cylindrical simulator
Record creation: 2026-12-11 11:01:56 +02:00 (Europe/Bucharest).

## Objective
Improve field-dependent gas input physics based on documented contemporary RPC swarm research before further reduced-variable investigations; preserve attribution to Paulo Fonte and the historical model.

## Work and conclusions
Reviewed Stocco et al. (2024, DOI 10.1016/j.nima.2024.169441), Fan et al. (2022, DOI 10.1016/j.nima.2021.166124), Lippmann/Riegler, contemporary fluid-model literature and Garfield++ transport conventions. Revised R134a cross sections in documented Magboltz 11.19 are a suitable reference; flux/bulk velocity, PT/SST coefficients and temporal rates cannot be interchanged indiscriminately. No numeric RPC table could be downloaded and no Magboltz executable was available. No invented measured input or physical fit.

Added independent modern transport table, conservative three-species drift–diffusion–reaction solver, fixed-experiment runner and stored-result analyzer. Finite neutral in-gap seed, separate positive and negative ions, field-dependent drift/diffusion/temporal rates, strict support checks, fixed-radius historical electrostatics. Photoionization absent in this avalanche prototype, not replaced by an arbitrary model. Original solvers unchanged. Six synthetic tests passed; end-to-end synthetic run reached 122.1402169 electrons with charge residual -3.47e-14 electron units. Manufactured diffusion increment exact 4e-10 m2; MUSCL 4.292587e-10 at 800 cells vs upwind 1.4e-9. No physical validation or time convergence claim.

## Evidence and next steps
[Modernization report](../../fonte1996/docs/MODERN_TRANSPORT.md), [verification summary](../../fonte1996/results/modern_smoke/verification_summary.csv). Obtain complete provenance-traceable flux/temporal Magboltz table and independent measured data; implement version-specific exporter and proposal integration; converge transport before redoing M3 scaling. Transverse expansion, dielectric boundaries, photoionization, ion mobility and nonlocal transport remain future controlled studies.
