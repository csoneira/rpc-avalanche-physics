# Is a virtual centroid cutoff equivalent to an absorbing anode?

**Concept 06 | 11 December 2026 | Controlled numerical study**

## Question

Isolate finite cloud width and diffusion from space charge, and test whether a simple collection correction improves absolute charge predictions.

## Numerical test

Disable space charge at 8 kV/cm and compare actual absorbing anodes at 2, 2.5 and 3 mm with virtual centroid termination. Derive a linear drift–diffusion first-passage multiplier using λ = 2ν/(v + √(v² − 4D_Lν)), where ν is the net temporal rate. Apply the multiplier to both charges of the shared M3 model (dN/dz = α₀N/(1 + N/Nₛ)).

## Principal result

Actual-to-virtual charge factors are approximately 1.12–1.16, while Qₑ/Qtotal changes by less than 0.2%. On ten completed cases, corrected mean errors are 3.15% (Qₑ), 3.26% (Qtotal) and 2.38% (ratio), versus 7.81%, 9.33% and 2.38% before correction.

## Conclusion and limits

Finite-width collection affects absolute charges even without space charge. The common multiplier is an exploratory extension of linear transport, not an exact nonlinear correction; individual errors still reach approximately 14%.

## Evidence

[Project source](../../../fonte1996/docs/GROWTH_CHARGE_RESULTS.md). Scientific foundation: P. Fonte, IEEE TNS 43 (1996), 2135–2140, DOI [10.1109/23.502307](https://doi.org/10.1109/23.502307). Independent reconstruction and numerical extension.
