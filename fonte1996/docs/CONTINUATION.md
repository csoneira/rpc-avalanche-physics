# Continuation: cylindrical avalanche research

The active working module is fonte1996/. Preserve archived raw arrays and their checksums. Do not edit the legacy outputs to make them match a later implementation.

Next bounded experiment: import the binary archive, verify SHA256SUMS, run the field_dependence plan and execute its five points, record actual completion and eligibility, then fit independent M3 parameters and the reduced-variable candidate. Compare p=0 and free p on common support. Repeat representative points at refined n and CFL if needed. No claim of universal scaling until convergence, gas-law limitations and identifiability are assessed.

Keep scientific proposals separate from software regression tests. Simulation must not invoke fitting or plotting. Analysis must not start a transport solve. Do not silently modify the reference solver: any physics or numerical change needs a separate diff, documented rationale and validation.

## Field-dependence sweep completed (2026-12-11)

See [FIELD_SWEEP_RESULTS.md](FIELD_SWEEP_RESULTS.md). The weak-space-charge scaling is consistent with p≈-2 and B≈1; stronger suppression, spatial heterogeneity and recovery remain under investigation. Seven fields have been run at two resolutions. Import the original numerical arrays and dedicated comparison scripts from the checksum-verified field-sweep ZIP; do not silently regenerate or overwrite them. Next: isolate electrode response versus charge-shape evolution and nonlinear field averaging, perform time-step convergence and investigate gas-law-independent scaling. The original solver is preserved; FFT is a separate numerical backend, not a change to the transport model.
