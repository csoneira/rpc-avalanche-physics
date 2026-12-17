# Axisymmetric computational feasibility

Recorded retrospectively 2026-12-15T13:19:47+02:00; preceding exchange completed 13:19:01. Publication was blocked by the expected-head guard when the remote changed.

## Request
Would a 2D axisymmetric solver still be reasonably fast?

## Answer
Illustrative grids of 375 x 50, 375 x 100, and 750 x 200 cells correspond to 18,750, 37,500 and 150,000 cells. Axial CFL 0.4 at 6.7 micrometre spacing and 50 km/s gives about 54 ps; illustrative 10–50 ps steps over 85 ns correspond to 1,700–8,500 steps. At 3,000 steps, 1–100 ms per step would imply 3–300 s. These are conditional estimates, not measured performance or convergence requirements. Prefer reusable structured Poisson operators, conservative transport, and independent-case parallelism; benchmark complete steps and trajectories before broad scans. No new computation or scientific source changes.
