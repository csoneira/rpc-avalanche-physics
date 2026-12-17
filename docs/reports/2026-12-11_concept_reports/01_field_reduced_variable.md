# Can voltage dependence be absorbed into a reduced population?

**Concept 01 | 11 December 2026 | Controlled numerical study**

## Question

Determine whether the field dependence of space-charge suppression can be described by a single scaled population instead of a separate saturation law at every voltage.

## Numerical test

Seven fields, 7–8.5 kV/cm, in the historical cylindrical reconstruction; 1,200 and 2,400 cells. Fit F = α/α₀ = 1/[1 + Xᴮ], with X = (N/Nₛ,ref)(E/Eref)ᵖ, Eref = 7.5 kV/cm. Train on 7–8 kV/cm and reserve 8.25 and 8.5 kV/cm.

## Principal result

On common weak-suppression support, p = −2.110, B = 0.999 and Nₛ,ref = 8.02 × 10⁷. The 2,400-cell fit gives p = −2.109. Fixing p = −2 reduces RMSE from 1.16 × 10⁻⁴ (population only) to 7.01 × 10⁻⁶.

## Conclusion and limits

The inverse-square scaling is consistent with the derivative of the historical inverse-field gas law. It is not a universal saturation law: the training interval reaches only 0.28% suppression, and the late trajectories are mesh-sensitive.

## Evidence

[Project source](../../../fonte1996/docs/FIELD_SWEEP_RESULTS.md). Scientific foundation: P. Fonte, IEEE TNS 43 (1996), 2135–2140, DOI [10.1109/23.502307](https://doi.org/10.1109/23.502307). Independent reconstruction and numerical extension.
