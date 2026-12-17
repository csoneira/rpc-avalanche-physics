# Do electrodes alter intrinsic avalanche growth before collection?

**Concept 09 | 11 December 2026 | Controlled numerical study**

## Question

Compare otherwise identical confined and effectively free avalanches at the same physical time, to separate boundary-induced field effects from intrinsic propagation.

## Numerical test

42 synthetic-transport runs: 17 matched fields (5.5–9.5 kV/cm, 0.25 steps), g = 2.5 mm confined, G = 12.5 mm remote, R = 100 µm; four farther-gap and four refinement controls. Plot both against confined centroid zc(t), and sample both at the same confined decile times. Reweight remote Qₑ by G/g for a common virtual weighting gap.

## Principal result

Doubling electrode padding changes checked N and charges by <0.07%. At 8.5 kV/cm, confined N exceeds remote by 0.654% at 0.8g with negligible collection, and 9.28% at 0.9g (8.70% at the same time on refined mesh). At 9 kV/cm, the 0.9g enhancement is 22.36%, with 4.23% cumulative loss fraction.

## Conclusion and limits

The approximate conducting-plane model supports precollection electrode-induced enhancement. Later differences mix collection and field response. Eleven confined main runs completed; only ten have a matching remote final time. Real gas, dielectric electrostatics and time convergence remain unvalidated.

## Evidence

[Project source](../../../fonte1996/docs/PAIRED_ELECTRODE_SCAN.md). Scientific foundation: P. Fonte, IEEE TNS 43 (1996), 2135–2140, DOI [10.1109/23.502307](https://doi.org/10.1109/23.502307). Independent reconstruction and numerical extension.
