# RPC avalanche physics

This repository starts from a research discussion about modelling avalanche growth and charge spectra in resistive plate chambers (RPCs), especially the role of space charge.

The discussion develops and compares avalanche models, works through analytical approximations to charge distributions, and checks those approximations against numerical calculations and published RPC results. It also records open questions about the models and a draft note for discussion with collaborators.

## Conversation archive

`CONVERSATION/` contains the exported ChatGPT conversation in JSON, Markdown, and HTML, along with its metadata, images, and attached files. The attachments include papers, plots, tables, calculation files, and draft documents produced or discussed during the work.

The archive is the starting material for the project; it is not a standalone software package.

## Cylindrical hydrodynamic simulation

[`fonte1996/`](fonte1996/README.md) contains the independent Fonte (1996) reconstruction, proposal-driven execution, persisted-result analysis, archived evidence and the planned electric-field dependence study. The conversation archives are unchanged.

The original hydrodynamic model is the scientific creation of **Paulo Fonte (1996)**. The repository builds on his published work. See the [formal attribution notice](fonte1996/NOTICE.md) and [citation](fonte1996/CITATION.bib).

## Chronological research record

The [research development log](docs/research_log/README.md) records the conclusions, decisions, limitations and evidence of each substantive research interaction. See [the generalized gas-sensitivity proposal](fonte1996/docs/GAS_SENSITIVITY.md) for the latest controlled multiplication-law study.

## Consolidated scientific reports

The [dated research reports](docs/reports/README.md) consolidate the recent investigations into Markdown and Word documents, with figures, references and checksums. Individual prompt-response summaries remain in `docs/research_log/`.

## Development and coordination

The active research branch is `develop`; `test` holds reviewed validation candidates and `main` accepted releases. See [ChatGPT start](docs/coordination/CHATGPT_START_HERE.md), [current handover](CONTINUATION.md), [branch and agent protocol](docs/coordination/DEVELOPMENT.md), [historical archive sources](fonte1996/research/archive_sources/README.md) and [archive inventory](docs/coordination/archive_inventory.json). The original research branch remains a historical reference. Local synchronization and validation are pending SYNC-001; no new scientific campaign is authorized.

The [reusable ChatGPT–Codex protocol](docs/coordination/REUSABLE_AGENT_PROTOCOL.md) is a versioned, project-neutral reference for adoption by other repositories. Current handover is compact, sequenced and timestamped; its remote owner determines which agent should continue.
