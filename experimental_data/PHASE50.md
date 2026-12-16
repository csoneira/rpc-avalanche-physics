# Phase 50: remote audit of Proto Figure 10(a–b) and exact-source recovery blocker

Base: `06beb6d52535308db5760f82c42eb9cd2f3f22ad`. No new extraction, no replacement of prior evidence, no acceptance or fit. The online audit read all files at this pinned GitHub commit, independently inverted calibration anchors, checked raw/final rows, compared each source JPEG byte representation with the SVG embedding, and checked all SVG horizontal paths against final CSV coordinates. Audit core executed in the online JavaScript runtime; the standalone Node wrapper (which additionally verifies SHA-256) has not been run as a separate process.

| Panel | Rows | SVG segments (two copies) | Max tick residual (px) | Max roundtrip (px) | Max SVG coordinate residual (px) | Source |
|---|---:|---:|---:|---:|---:|---|
| 10a | 19 | 38 | 0.600 | 1.800e-8 | 1.800e-8 | full native JPEG |
| 10b | 6 | 12 | 0.500 | 6.250e-9 | 6.250e-9 | re-encoded crop |

Both source blob IDs agree with the committed calibration records. The standalone audit is [here](scripts/audit_proto_fig10.mjs); exact observed values and input blob IDs in [manifest](phase50_manifest.json).

## Visual and scientific checks

Retrieved and viewed the full committed 10(a) JPEG and the committed 10(b) display JPEG. In 10(a), the red selected staircase and blue peak agree qualitatively with the picks; the printed legend identifies the three classes. Internal edges in flat red plateaus remain nominal. The printed htemp statistics box cannot be assigned to a class on this evidence. In 10(b), the six descending red horizontal steps visually agree with the crop-relative SVG paths, but the crop lacks axes, legend and unobserved classes. This is a limited derivative visual check, not independent full-source graphical validation. Neither panel is scientifically accepted. No additional low-ordinate or cropped-edge spans extracted because of ambiguous overlaps and incomplete boundaries.

The unversioned public PDF endpoint https://arxiv.org/pdf/2112.02659 returned text identifying version v2 and printed page 14; raw PDF download and page screenshot failed in this session. Section 4.1 and the caption corroborate class-resolved ionic-to-prompt ratios and 0, 1, 2, 3% Cl-HFO panels. Section 4.1 composition totals 99%; the later stated 2% mixture totals 100%, so retain the discrepancy without renormalization. The paper relates an idealized exponential avalanche ratio to Townsend coefficient times gap; this is a model interpretation, not a direct measurement of alpha. Figure-specific voltage, selection, normalization and denominator integration convention remain unresolved. Do not convert partial graphical heights into event probabilities or fit alpha. The 3 px allowance corresponds to ±0.08264 ratio and ±4.918 displayed entries for 10(a), ±0.16000 ratio and ±2.039 displayed entries for 10(b); these are graphical tolerances, not statistical error.

## Blocker and next work

GitHub paths `proto_et_al_2022/original_paper.pdf`, `figures/figure_10b_source.jpg` and `figures/figure_10b_full_comparison.svg` (under paper directory) return 404. Original PDF not present among current mounted attachments. Version-specific PDF URL and raw download failed; text-only access cannot verify exact bytes or recover xref 243. No substitution or reconstructed source. On recovery of exact PDF SHA-256 `ef0549aa0e1dfb230d652fd5667e60115eedd049a17e44d9b124e04e5579161a`, run existing Phase 49 reproduction script and verify full native JPEG SHA-256 `bf3e397855894fc0019ef456b4d49e343f75dfcb6ab753076f7a77470e90d1b2`, publish both full artifacts, verify downloaded bytes, then inspect remaining panels. The authoritative develop handover remains owned by Codex (sequence 86, AXISYM-043); no changes outside this research branch.

Totals unchanged: 56495 primary, 210 alternate, 125 derived, 133 graphical records, 70 comparisons, zero accepted.
