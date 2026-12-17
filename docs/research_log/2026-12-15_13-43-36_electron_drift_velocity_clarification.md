# Electron drift velocity clarification

Record creation: 2026-12-15T13:43:36+02:00 (Europe/Bucharest).

## Request
Clarify the apparently surprisingly large 50 km/s electron drift speed used in the axisymmetric numerical verification.

## Answer
50 km/s equals 50 micrometres/ns, 0.05 mm/ns or 5 cm/microsecond; at constant speed a 2.5 mm gap corresponds to 50 ns. Electron swarm drift is distinct from microscopic electron speed and ion drift. The order of magnitude is plausible: the RPC review DOI 10.1140/epjp/s13360-024-05063-9 quotes an illustrative electron drift velocity near 5e6 cm/s. This does not validate our chosen velocity for a real gas at the chosen field. The exact remote synthetic transport metadata (fonte1996/research/archive_sources/paired_electrode_scan/paired_electrodes/transport.json at b183899f5811dc12aefdf3d5d0563b8d736fa2e4) defines v=50000*(E/750000 V/m)^0.6 m/s, synthetic_test, not measured or Magboltz gas data. The reference field 7.5 kV/cm is a controlled synthetic reference, not a representative operating field for ordinary fluorocarbon RPCs. The numerical diffusion estimate was based on that synthetic control. Realistic, traceable gas transport remains necessary before physical predictions. No code change or new scientific run.

## Coordination
Remote Sequence 6, AXISYM-002 READY, owner CODEX, at b183899f5811dc12aefdf3d5d0563b8d736fa2e4. Defer publication to the next safe ChatGPT ownership window. No remote modification or handoff.
