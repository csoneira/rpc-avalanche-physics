# Validation ledger: integrated research freeze

**Scope:** this is a dated acceptance ledger, not a passing certificate for the integrated candidate. It distinguishes historical execution, online data integrity, candidate CI and physical validation.

| Evidence | Exact scope/status |
| --- | --- |
| Hosted runs [49786869031](https://github.com/csoneira/rpc-avalanche-physics/actions/runs/49786869031), [49786881966](https://github.com/csoneira/rpc-avalanche-physics/actions/runs/49786881966) | Both remotely verified success at `51a5be9f1367e2630f169100c7e47a221b17c68b`; 93 tests reported. |
| [AXISYM-021](../../research_log/2026-12-16_12-12-14_axisym_021.md) | 49 tests, 7.66 s, Python 3.10.12 / NumPy 2.2.6 / SciPy 1.14.1; three inherited PCHIP overflow warnings; exact source `35c6897aa72d443ef572352374b3368306dcd0ed`. |
| Later resource guard | 20 focused tests reported, see [campaign](../AXISYMMETRIC_CAMPAIGN_FINDINGS_2026-12-16.md). Not whole current candidate. |
| AXISYM-045 | Six local scalar-input hashes checked by Codex; independent online SHA-256 of 88345-byte CSV `e4437e8cae50ebd2dd07842acff6169caf700002400266d0a3168843d1971bdf`, 213 rows / 203 qualifying and coefficient/rate checks passed; 8 SVGs verified. |
| Literature inventory integrity | Pinned tree audit: 466 historical inventory references (210 graphics and 256 CSV), 102 gallery source/display references, 8 dataset evidence references, 180 axis-review overlay/source/reconstruction references; all matched exact Git blob IDs. Counts include duplicates across registers. No claim of independent source PDF or physical acceptance. |
| Integration | Full nontruncated tree comparison: 1185 literature paths, no non-experimental paths or overlap; merge must retain exact literature payloads and development blobs except documented administrative changes. |
| Pre-freeze CI [50002918287](https://github.com/csoneira/rpc-avalanche-physics/actions/runs/50002918287) | Skipped at `1fce651386002769a68cc4fe5622c23e43a1b655`, not passing. |
| Integrated exact candidate CI | Pending when this ledger is committed. Record actual runs and results in later acceptance record; do not rewrite this historical snapshot. |
| External raw data | Not rehashed online in this freeze; preserve prior verified evidence and limits. |
| Physical validation | Not established; incomplete collection, synthetic gas, no scientifically accepted literature datasets. |

## Required validation

Existing Research checks uses Python 3.11 and pinned requirements on hosted runner. Run compact handover checker, tools unittest discovery, common-protocol unittest discovery, preserved evidence verifier and full `pytest -q -p no:cacheprovider fonte1996/tests`. The new `python tools/verify_freeze_evidence.py` checks committed scalar/figure manifests, XML parseability, time grids/branch counts/rate identities, literature registers and original inventory blob identities. These are bounded verification of existing files, not a scientific trajectory or a new numerical fit. Exact candidate PR must be ready for review, not draft. Review actual job logs, warnings, failures and elapsed times; no skipped-as-pass. No promotion of unvalidated candidate, no tag on untested source. Post-merge test and main checks are separate. If the integrated candidate is not yet validated, keep it frozen on develop and preserve existing stable main.

Reproduction commands (from root):
```sh
python tools/check_handoff.py
python -m unittest discover -s tools/tests -p "test_*.py"
python -m unittest discover -s DOCUMENTATION/COLLABORATION -p "test_check_handoff.py"
python tools/verify_evidence.py
python tools/verify_freeze_evidence.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 MPLBACKEND=Agg python -m pytest -q -p no:cacheprovider fonte1996/tests
```

All validation is software/data integrity, not a new physics execution packet. No new avalanche campaign is authorized.

## Phase 53 follow-up (2026-12-17)

Hosted [run 50012471237](https://github.com/csoneira/rpc-avalanche-physics/actions/runs/50012471237) completed successfully at integrated develop SHA `5527b620cc770fe78601bf39188200f22326ad18`: compact handover, preserved evidence, frozen scalar/literature evidence and focused software/model regressions all passed. A separate run 50012403059 was skipped, not counted as success. The user subsequently approved all 51 paired axis-review entries. The finalization verifier now requires 51 approved records, 78 reconstruction references and matching evidence identities without promoting any dataset to scientific acceptance. Exact finalization candidate CI remains to be run/reviewed after integration. The preceding ledger remains a historical record.
