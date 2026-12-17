# Modernized transport: electric-field scan and reduced variables

Record creation: 2026-12-11 11:36:37 +02:00 (Europe/Bucharest).

User objective: repeat the previous high-voltage scan and M3 alpha(N) reduced-variable fits with the modernized transport model.

Executed seven fields at two meshes (14 completed runs), with attachment, negative ions, field-dependent drift, longitudinal diffusion and finite neutral seed. Complete realistic RPC tables still unavailable; used explicitly synthetic transport anchored to the historical net coefficient at 7.5 kV/cm. No claim of realistic gas prediction. Original model and solver files unchanged, attribution to Paulo Fonte retained. Simulation and stored-result analysis separated.

At 1200 cells, central cutoff 2.8 mm and common N=1.052e4–5.342e4, best fitted empirical p=-1.448709, B=0.975111, Ns_ref=2.35277e7, versus p=-1.433780 at 600 cells. Fixed inverse-square scaling improves over population alone; gas sensitivity alone does not. Held-out weak-range results favor fixed inverse-square over free p, so no universal exponent. Full selected-range curves deviate from M3; high fields reach F~0.607 and recovery begins. Actual drift-weighted field coupling at N=30000 varies 0.006567–0.008305 V/m per electron; multiplying S by directly solved k gives first-order suppression to within 0.08% relative, but is diagnostic, not independent closure. This explains why constant-geometry sensitivity scaling fails here. Fit range reaches only 0.287% suppression; extrapolated Ns. Different inputs/seed preclude isolating which modification caused changed scaling. No timestep or physical validation. All 14 complete, max relative charge residual 3.06e-15.

Evidence: [results report](../../fonte1996/docs/MODERN_HV_RESULTS.md), campaign and analysis manifests, CSV fits and figures in the companion `fonte1996_modern_hv_scan.zip`. Next obtain real gas tables and test one transport/geometry change at a time; investigate a predictive geometry-dependent closure, not just a fitted p.
