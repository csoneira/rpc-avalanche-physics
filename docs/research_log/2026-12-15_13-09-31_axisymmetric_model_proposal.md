# Assessment of Paulo Fonte's axisymmetric-model proposal

Record creation: 2026-12-15 13:09:31 +02:00 (Europe/Bucharest).

## User request
Assess Paulo Fonte's email proposing a modern rotationally symmetric 2D finite-element model instead of his fixed-radius 1996 1.5D characteristics model, while Codex is running.

## Answer and conclusions
Agree that resolving radial evolution is the essential physical improvement; finite elements are a numerical choice, not a prerequisite for axisymmetry. The existing independent Python reconstruction already replaces characteristics with fixed-grid conservative finite-volume transport, but retains fixed radius. Prior empirical radius dependence and strong-regime closure errors motivate self-consistent radial drift and diffusion. Recommend preserving the 1.5D solver and evidence, adding a separate axisymmetric r-z drift-diffusion-reaction-Poisson benchmark, initially with the identical synthetic gas law, controlled seed and conducting boundaries, then introducing traceable transverse diffusion and gas tables and dielectric layers. Consider FEM electrostatics with conservative positivity-preserving finite-volume transport, or an existing verified axisymmetric code, before committing to a full FEM implementation. Account for cylindrical volume measure, anisotropic electron diffusion, ion charge deposition, boundary fluxes and weighting fields; validate analytical limits, charge conservation, mesh/time convergence and domain size. Compare synchronized confined/free N, Qe, eventual Qtot, ratio and dynamic transverse radius; fit simple reduced laws only after the reference is validated. Axisymmetry excludes non-axisymmetric fluctuations and overlapping off-axis avalanches; deterministic fluid models do not replace stochastic primary ionization. No new simulation or implementation authorized in this interaction.

References: Fonte (1996) DOI 10.1109/23.502307; Lippmann and Riegler, Detailed RPC avalanche simulations (2004), DOI 10.1016/j.nima.2004.06.120; Nijdam et al. (2020), DOI 10.1088/1361-6595/abaa05; FEDM (2023), DOI 10.1088/1361-6595/acc54b; Afivo-streamer documentation https://teunissen.net/afivo_streamer/ .

## Publication status
Remote develop 27158ba6ab2a7c1169d8aba860b93e0cdd0369ce verified, sequence 2 HANDOFF-001 READY, owner CODEX. Read-only discussion; defer record publication until safe ChatGPT ownership. Shared protocol unchanged.
