# Can the historical simulator use modern gas transport?

**Concept 03 | 11 December 2026 | Controlled numerical study**

## Question

Preserve the cylindrical electrostatic model while introducing independently specified field-dependent transport and charge-conservative attachment.

## Numerical test

Implement a separate drift–diffusion–reaction backend: electron flux Γ = v nₑ − D_L ∂nₑ/∂z; reaction rates νᵢnₑ and νₐnₑ create positive and negative ions respectively. Use tabulated flux speed, longitudinal diffusivity and temporal rates, with no extrapolation.

## Principal result

Six synthetic regression tests passed. In a constant net-rate control, 100 initial electrons grow to 122.140217 versus the exact 122.140276. A manufactured diffusion test has 7.3% variance-growth error at 800 cells with limited MUSCL, versus 250% using first-order upwind.

## Conclusion and limits

The modern transport interface and conservative equations are operational. Actual RPC gas validation is still blocked by incomplete transport tables. Ions are stationary; transverse expansion, dielectric boundaries and photons are not included. Stocco et al. (2024), DOI 10.1016/j.nima.2024.169441, motivates the flux/temporal distinction.

## Evidence

[Project source](../../../fonte1996/docs/MODERN_TRANSPORT.md). Scientific foundation: P. Fonte, IEEE TNS 43 (1996), 2135–2140, DOI [10.1109/23.502307](https://doi.org/10.1109/23.502307). Independent reconstruction and numerical extension.
