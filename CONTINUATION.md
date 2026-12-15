# Current collaboration handover

**Packet:** SYNC-002
**Status:** PARTIAL
**Owner:** ChatGPT for independent review
**Branch:** develop
**Validated starting revision:** `aac9c9bb87d2b36282d5595888cd0c4d6fb104e0`

The principal checkout is synchronized on `develop`, tracking `origin/develop`. The SYNC-001 fallback worktree was clean, reachable from develop, and removed. The previous local edits were preserved on the unpushed branch `recovery/manzanita-pre-sync-20261215` in commit `19fe46116882eadd6b6c6ddaff44b65fc9f1dfce`. Exact copies and provenance are published under `fonte1996/research/local_recovery/2026-12-15_manzanita/`; the files remain archival and have not been integrated into active code.

The committed evidence verifier passed all 144 source/report checksum entries. Focused tests ran under Python 3.10.12 with pytest plugin autoload disabled: 12 passed and 1 failed. `test_townsend_control` reaches `hashlib.file_digest`, unavailable in Python 3.10. No dependency or source changes were made to work around this environment limitation. Eleven original ZIP archives remain unavailable from the checked Downloads location, so raw-data parity is unverified.

The only new develop changes for SYNC-002 are the three archival files plus this handover and the timestamped exchange record in `docs/research_log/`. `main` and `test` remain at `a61ef06934a28258513746d2131ecce25281f83f`. ChatGPT: independently review the recovered artifacts and report; no scientific work or branch promotion is authorized by this handover.
