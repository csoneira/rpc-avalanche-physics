# Literature benchmark collection — final review and research freeze

**Date:** 2026-12-17. **State:** collection frozen at user request; human visual review complete for the displayed scope. No further extraction, fitting or simulations authorized.

## Review and evidence

| Item | Frozen state |
|---|---:|
| Primary numerical representations (historical count, not independent observations) | 56,495 |
| Alternate-source rows | 210 |
| Derived representations | 125 |
| Historical digitized CSV files | 256 |
| Historical graphical files (Phase 51 inventory) | 210 |
| User-approved overlay views | 51/51 |
| User-approved numerical-axis comparison entries | 51/51 |
| Reconstruction references in paired gallery | 78 |
| Publications represented in human visual review | 16 |
| Individually recorded graphical dataset approvals | 8 |
| Scientifically accepted datasets | 0 |

- [Source-overlay gallery](validation_review/README.md) — original approved overlays.
- [Paired numerical-axis gallery](validation_review/axis_review/README.md) — overlay left, reconstruction right.
- [Decision register](validation_review/decisions.json) — exact user statements and evidence identifiers.
- [Paired manifest](validation_review/axis_review/manifest.json) — per-entry review and Git blob identities.
- [Historical inventory](validation_review/inventory.json), [catalogue](catalogue.csv), [worklog](WORKLOG.md), [data contract](DATA_CONTRACT.md), [graphical validation requirements](GRAPHICAL_VALIDATION.md).

The user approved the full displayed overlay gallery and the full paired gallery; both reviews are complete. The last paired gallery was prepared at `fff1fa7ca407cf5935362cc1947abf2fc4782aab`, already integrated into develop. The additional approval changes review records only; no numerical or image bytes are modified. Preserve historical phase reports and source references.

## Scope and known limitations

Human visual approval is not independent source provenance, physical-context or uncertainty acceptance. The 28 historical figure-number groups without direct comparison by filename remain outside that review; 70 historical comparisons, 50 directly named comparisons and 51 displayed overlays have different inventory definitions. Do not equate any of these with unique accepted datasets. Known partial extractions, derivative crops, unresolved source-axis issues (including Proto 10b), Lippmann thesis Fig. 6.5 magnitude/unit concern and six nonpositive Fig. 6.11 log-display omissions remain documented. Missing full PDFs are external evidence; keep exact source hashes and local backups. No silent numerical correction or automatic promotion. Do not fit unaccepted data.

## Merge and release

The complete literature staging history is already an ancestor of develop `5527b620cc770fe78601bf39188200f22326ad18`; no duplicate literature merge is needed. The current finalization proposes only review metadata, documentation and evidence-verifier changes on a separate branch. Merge through a reviewed PR to develop, then validate the exact updated develop-to-test candidate via the established [development policy](../docs/coordination/DEVELOPMENT.md). No direct test/main update, tag or release. The previous integrated candidate passed [run 50012471237](https://github.com/csoneira/rpc-avalanche-physics/actions/runs/50012471237); this does not certify the new finalization. See the [integrated freeze report](../docs/reports/project_freeze_2026-12-17/README.md) and [validation ledger](../docs/reports/project_freeze_2026-12-17/VALIDATION.md).

## Resumption

No worker is dispatched. When the user explicitly chooses to resume, start with the live develop handover and the frozen report/roadmap. First choose a bounded scientific objective, not another automatic extraction phase.
