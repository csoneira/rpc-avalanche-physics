# Axisymmetric SVG progress figures

Created: 2026-12-15T14:04:59+02:00 (Europe/Bucharest).

## Request
Produce SVG figures in GitHub so the user can inspect the development while Codex runs AXISYM-003.

## Answer and actions
Generated three SVGs from the existing checksum-verified online numerical histories: mirrored r-z electron density at 0, 25, 47.5 and 60 ns in the 6 kV/cm low-gain collection control; population, collected electrons, geometry and charge history; and radial-integrated axial profiles and width comparison for the four 7.5 kV/cm upwind/MUSCL cases. Verified every plotted NPZ payload against its manifest, and checked saved collection population and electronic signal against the trajectory CSV. Visually inspected the figures. Geometry moments are masked below 1e-6 of sampled peak; the density panel is a cropped mirrored contour view, not actual particle positions; charge convention and synthetic inputs explicitly marked. No new simulations or changes to the numerical solver.

Prepared publication tree with plotting script, three SVGs, README and SHA-256 manifest under fonte1996/results/axisymmetric_progress/. The remote develop was ff3036fc64032d4d40940656b3e91507c77a82d9, Sequence 8, AXISYM-003 READY, owner CODEX. Deferred GitHub publication to the next safe ChatGPT turn to preserve the guarded Codex push. No new handoff or concurrent remote changes.
