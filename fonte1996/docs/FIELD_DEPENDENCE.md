# Proposal: electric-field dependence of the effective Townsend law

Status: planned / exploratory. The reference cylinder is the 4 mm Ar+TEA example of Fonte (1996), not a timing RPC.

## Scientific question

Can the dimensionless effective Townsend curve be described with a common exponent B and a reduced population X that accounts for the applied field, rather than a separate unrelated fit at every field?

## Fixed-experiment design

Only E_V_m is varied: 700000, 725000, 750000, 775000, 800000. Geometry, initial electron distribution, gas calibration, photoionization convention and M, space-charge switch, mesh (1200 cells), CFL (0.35), and requested duration (140 ns) are identical. Nominal alpha and gain are *derived responses* of the fixed gas law to E; do not recalibrate C or keep G artificially constant while changing E.

This first sweep is a controlled sensitivity study. It may not reach strong suppression at all fields. A comparison must disclose actual qualifying population ranges, early termination, and any mesh or numerical issues.

## Competing hypotheses

H0: F(N,E)=1/[1+(N/Ns)^B] with common Ns,B.
H1: fit Ns(E), B(E) independently for each field.
H2: F(N,E)=1/[1+X^B], X=(N/Ns_ref)(E/Eref)^p, common Ns_ref, B and p; Eref=750 kV/m.

A possible first-order physical motivation: for a fixed charge shape and size, field suppression is proportional to N. The adopted gas law has d ln(alpha)/dE=C/E^2. In the weak-suppression limit this suggests p near -2 if the effective field perturbation per electron is field-independent. This is a hypothesis, not a universal exponent; the evolving electron-ion separation may invalidate it.

## Analysis protocol

- Use the drift-weighted impact coefficient, not boundary-loss-contaminated net growth.
- Fit M3 independently, report Nmax/Ns, fit range and min F.
- Fit shared reduced-variable law only on the intersection of valid N support; equally weight logarithmic N samples and fields.
- Compare p free to p=0, including leave-one-field-out errors. A visual collapse alone is insufficient evidence.
- Check fit-window dependence and grid/time-step convergence before interpreting field dependence.
- If the support remains at F>0.5 or the optimizer reaches parameter bounds, report weak identifiability. Do not infer universal Ns or B.
- A future geometry/gap sweep must be a separate proposal after the solver geometry is explicitly configurable.

The comparison code is an exploratory descriptive test, not a statistical likelihood fit. It uses deterministic correlated data and linear interpolation on log N. No result or fitted p is claimed until the field-only simulations and diagnostics have been executed.
