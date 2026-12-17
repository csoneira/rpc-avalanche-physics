# Acceptance record and ancestry reconciliation

2026-12-17. This record supplements the frozen [validation ledger](VALIDATION.md). Scope: administrative release preparation only.

## Initial integrated candidate (historical)

Develop `5527b620cc770fe78601bf39188200f22326ad18`, tree `b711daf171a3a251d03817a9f7b2ee6c51c30d34`. [PR #2](https://github.com/csoneira/rpc-avalanche-physics/pull/2) passed [run 50012471237](https://github.com/csoneira/rpc-avalanche-physics/actions/runs/50012471237); tested synthetic merge f7e4231e80228affe6af9e52387c7bcb274a16fb had the same tree. Job 154165263207: Python 3.11.18, NumPy 2.4.6, SciPy 1.17.1, pytest 9.2.0; 104 passed, 5 warnings in 4.21 s; 10 coordination tests; 144 preserved checksums, 213/203 scalar states and 8 SVGs, 756 literature references (529 unique) passed. Test merge ece7e507d5dd30e198e9c2e68e25bc0f22dcbe69 had identical tree; [run 50012659230](https://github.com/csoneira/rpc-avalanche-physics/actions/runs/50012659230), job 154165898224, passed same counts (pytest 5.86 s). Inherited SciPy interpolation overflow warnings retained. These exact-source runs predate the final axis approval metadata.

## Final literature review

[PR #4](https://github.com/csoneira/rpc-avalanche-physics/pull/4) merged as `96c471284d4d6ecf84cdb00197e302f2ccbcc50e`. Reviewed all 30 changed paths: documentation/review JSON and the integrity verifier only; no numerical CSV, image, scientific source or transport changes. All 51 paired numerical-axis entries approved, 78 reconstruction references, 180 overlay/source/reconstruction references checked against remote tree, zero mismatches; decision register agrees entry by entry. 51/51 overlay and axis entries approved by user, zero scientifically accepted datasets. See [final review](../../../experimental_data/FINAL_REVIEW.md). New exact-candidate workflow required.

## Main ancestry

Draft test-to-main PR #3 initially conflicted only on historical AGENTS.md and CONTINUATION.md added by old main `821087811e8ba9247712fbac53985287dea85b49` relative to a61ef06934a28258513746d2131ecce25281f83f. Those files were safety redirects to develop, not scientific changes. Reconcile main ancestry into develop retaining current v2.0.1 AGENTS and IDLE state; old redirects remain in history. New two-parent commit preserves all lineages. No source/data changes. Validate updated develop through a reviewed PR to test, then test push and separate test-to-main PR and main push. v0.1.0 remains conditional on verified main; no tag claim before actual publication. No new science authorized.
