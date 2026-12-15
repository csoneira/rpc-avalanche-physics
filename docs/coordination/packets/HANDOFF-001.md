# HANDOFF-001: verify the new lightweight coordination contract

Owner: Codex on manzanita. One administrative objective, no scientific work. User wants robust cheap-model handoffs and a synchronized principal checkout. The previous SYNC-002 local report confirms the principal checkout was clean on develop at fdf758d4f6430c994b7366253c9d8a7159a493ab, with recovery files preserved. Python 3.10 scientific compatibility and missing numerical ZIPs remain separately unresolved; do not rerun or repair those here.

1. From `~/REPOSITORIES/rpc-avalanche-physics`, confirm origin, clean status (including untracked files), branch develop, upstream origin/develop, no competing writer, and current remote ownership. Fetch explicit develop/test/main refs without pruning/force. Read AGENTS and CONTINUATION from fetched origin/develop; require HANDOFF-001 READY, Sequence 1 and ancestry fdf758d4f6430c994b7366253c9d8a7159a493ab. Require main/test at a61ef06934a28258513746d2131ecce25281f83f. Fast-forward principal develop only to exact fetched develop head; stop on unexpected divergence, dirty files or collisions.
2. Run once in principal checkout:
   ```bash
   export PYTHONDONTWRITEBYTECODE=1
   python3 tools/check_handoff.py
   python3 -m unittest discover -s tools/tests -p 'test_*.py'
   ```
   Record actual versions, exit codes, test counts and timing. No installs, numerical tests, physics, unnecessary files or additional work. Target short agent work, review/stop by five minutes; do not interrupt a writer.
3. Publish one append-only Codex exchange record at docs/research_log/YYYY-MM-DD_HH-MM-SS_codex_handoff_001.md and replace CONTINUATION.md using Sequence 2, actual outcome (EXECUTED/PARTIAL/BLOCKED/INTERRUPTED), Owner CHATGPT, same packet link, validated starting SHA, evidence link and actual Europe/Bucharest ISO timestamp. Under 100 words. Validate new handover with the checker; verify staged paths exactly two report paths. Require remote develop unchanged since fetch, commit and push without force; verify actual remote head and local HEAD/upstream/clean state. Preserve any blocker and disclose publication failure; no new READY packet. No promotion or source changes.
4. Finish the visible Codex response with the exact timestamp from the verified handover, e.g. `Handoff #2 | CODEX -> CHATGPT | EXECUTED | <actual timestamp>`. If no verified publication, mark no new handoff. No text after the timestamp. Stop; ChatGPT independently reviews before any new science.

Acceptance: verified principal checkout, actual checker and unit-test outcomes, compact valid remote handover, unchanged test/main, preserved recovery evidence. This packet does not authorize any future research campaign.
