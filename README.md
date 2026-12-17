# RPC avalanche physics

Independent research on avalanche growth, space charge and charge spectra in resistive plate chambers (RPCs), extending Paulo Fonte's hydrodynamic model (1996, DOI 10.1109/23.502307). See [formal attribution](fonte1996/NOTICE.md) and [citation](fonte1996/CITATION.bib).

## Current research snapshot

Research is frozen at the user's request on 2026-12-17. The two workstreams are integrated on develop; release promotion remains subject to exact-candidate validation. No active numerical task. Proposed initial research release v0.1.0 is not a release claim. See [freeze report](docs/reports/project_freeze_2026-12-17/README.md), [validation ledger](docs/reports/project_freeze_2026-12-17/VALIDATION.md), [candidate acceptance](docs/reports/project_freeze_2026-12-17/ACCEPTANCE.md), [future roadmap](docs/reports/project_freeze_2026-12-17/ROADMAP.md) and [changelog](CHANGELOG.md).

| Start here | Content |
| --- | --- |
| [Numerical research](fonte1996/README.md) | Independent Fonte reconstruction, axisymmetric solver, transport, tests and preserved-result analysis |
| [Campaign findings](docs/reports/AXISYMMETRIC_CAMPAIGN_FINDINGS_2026-12-16.md) | Geometry-sensitive multiplication, charge accounting, partial 43 ns reference |
| [Full alpha curves](docs/reports/axisymmetric_alpha_figures_2026-12-17/README.md) | 213 numerical observations, 203 qualifying, 8 SVGs and renderer |
| [Literature benchmarks](experimental_data/README.md) | Published numerical/experimental representations, calibration and source provenance |
| [Graphical review](experimental_data/validation_review/README.md) | 51 user-approved overlay views; no scientific acceptance |
| [Numerical-axis review](experimental_data/validation_review/axis_review/README.md) | 51/51 paired review entries approved; zero scientifically accepted |
| [Research reports](docs/reports/README.md) and [log](docs/research_log/README.md) | Dated findings, failures and provenance |
| [Evidence inventory](docs/coordination/archive_inventory.json) | External archives and identities; raw evidence stays outside Git |

The synthetic transport results are not experimentally validated. Electron collection is incomplete at 43 ns, and coefficient histories end at 35 ns. No universally valid saturation law or final charge prediction is claimed. Literature digitization and graphical review do not imply scientific acceptance.

## Historical archives and coordination

CONVERSATION/ and CONVERSATION_ABOUT_PIC_MCC/ preserve original discussions and attachments. Historical research branches remain immutable references. Current coordination is exclusively [CONTINUATION.md](CONTINUATION.md) on develop. [AGENTS.md](AGENTS.md), [development policy](docs/coordination/DEVELOPMENT.md) and [common protocol](DOCUMENTATION/COLLABORATION/README.md) govern resumption and promotion (develop → test → main). When IDLE, a new explicit user objective is required. Do not run historical packets. Maintain the scientific attribution and evidence provenance; do not force or rewrite branches.
