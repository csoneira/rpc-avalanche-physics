# SYNC-002: reconcile preserved local work and synchronize principal checkout

Owner: local Codex on manzanita. Objective: finish the synchronization requested by the user, including safe disposition of the known dirty files. SYNC-001 is historical and PARTIAL. The user explicitly clarified that resolving the dirty local checkout is part of the task. This packet authorizes narrowly scoped local recovery and exact archival publication, not scientific redesign or new simulations.

## 1. Pin and inspect
Run from the principal checkout `~/REPOSITORIES/rpc-avalanche-physics`. Confirm origin, no concurrent writer, and current tracked/staged/untracked state, existing branches, worktrees and stashes. Fetch without pruning or force:
```bash
git fetch --no-tags origin refs/heads/develop:refs/remotes/origin/develop refs/heads/test:refs/remotes/origin/test refs/heads/main:refs/remotes/origin/main
git rev-parse origin/develop origin/test origin/main
git show origin/develop:CONTINUATION.md
```
Require SYNC-002 READY, develop descending from 87bcaa577dcc9181904713c122d892713abf10cc, test/main at a61ef06934a28258513746d2131ecce25281f83f, and pin the fetched develop SHA. Read AGENTS and current policy at that SHA. Expected principal checkout: local main at a61ef06934a28258513746d2131ecce25281f83f, only modified README.md and untracked avalanche_threshold_gamma_spectrum.py, no existing local develop at prior inspection. Reinspect, do not assume unchanged. Stop and report unexpected new local modifications, divergence, index contents, or conflicts rather than touching them.

## 2. Resolve the known dirty checkout
Inspect the README diff and the complete untracked script without executing it. Determine scientific purpose, whether already represented in remote history, and whether either contains credentials, private material or unrelated data. Do not publish sensitive content. If sensitive or unexpected, preserve existing work and report the blocker.

For the known two non-sensitive research files, create a local-only recovery branch `recovery/manzanita-pre-sync-20261215` at the current principal HEAD (require that name absent; do not overwrite an existing ref). Use `git switch -c recovery/manzanita-pre-sync-20261215` to carry existing edits unchanged. Stage only README.md and avalanche_threshold_gamma_spectrum.py. Inspect staged diff and confirm exactly these two paths, commit with a clear recovery message, and verify both byte hashes against the original working files. Do not push this recovery branch. It preserves the pre-sync local state with full ancestry; main remains unchanged. This recovery commit and remote archival publication of its reviewed nonsensitive content are expressly authorized by this packet.

Check principal checkout clean, no ignored-file collisions, no branch in use. Create local develop tracking origin/develop with `git switch --no-overwrite-ignore -c develop --track origin/develop` if absent; if already exists and is an ancestor of the pinned tip, switch safely and fast-forward only. No reset, stash, clean, rebase or force. Verify principal HEAD equals the pinned origin/develop and upstream is origin/develop. The normal execution directory is now the principal checkout, not .local.

Archive the two exact recovered versions on develop under `fonte1996/research/local_recovery/2026-12-15_manzanita/` as `README.local.md` and `avalanche_threshold_gamma_spectrum.py`, obtained from the recovery commit with git show or equivalent byte-exact extraction. Add a brief README.md specifying old base, local recovery commit, file SHA-256, purpose, README differences compared with current root README, whether any script functionality duplicates current code, and that these are preserved research artifacts, not reviewed active implementations. Verify exact bytes; do not overwrite existing archive paths. Do not replace active root README or integrate unreviewed script logic. ChatGPT will review the actual recovered content for any necessary active integration later. If one file is identical to an existing tracked blob, still preserve provenance and record that fact. No secrets, private data or generated raw arrays in the archive.

## 3. Validate from the principal checkout
Use the installed Python 3.10.12 for the now-compatible standalone evidence verifier and for a best-effort focused regression run. This does not change the declared Python 3.11+ baseline of the scientific package. Avoid global dependency changes and environment manager installs. Disable unrelated pytest plugin autoload; existing tests do not require pytest-asyncio. Run once from the principal checkout:
```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 MPLBACKEND=Agg
python3 tools/verify_evidence.py
python3 -m pytest -q -p no:cacheprovider fonte1996/tests
```
Report actual test counts, exit codes, versions and timing; do not claim a pass if a prerequisite fails. GitHub CI on SYNC-001's source revision and report revision passed on Python 3.11. The verifier change is a streaming SHA-256 compatibility correction, not a change to any evidence or scientific algorithm. No archive re-download or expensive research runs in this packet. Eleven historical raw ZIPs were absent in Downloads; data parity remains separately unresolved unless user has since supplied exact files.

## 4. Publish and finish
Replace CONTINUATION.md with the actual SYNC-002 outcome, status EXECUTED/PARTIAL/BLOCKED as appropriate, next actor ChatGPT. Add one unique timestamped Codex exchange record, including the recovery commit and file hashes, principal checkout/upstream, exact validated SHA, checks, archive status, and blockers. The only permitted develop changes are the three exact recovery archive files and these two report files (or only report files if blocked before recovery). Verify staged paths explicitly, confirm remote develop still equals pinned base, commit and push without force. Verify local HEAD == origin/develop == remote develop, tracking develop and clean principal status. Check main/test unchanged. If publishing fails, keep preserved local commits and report exact error. Do not merge or tag.

The existing fallback worktree may be removed using ordinary git worktree remove (no force) only if it is the exact SYNC-001 disposable detached worktree, contains no tracked/untracked/ignored changes, and its HEAD is reachable from retained remote develop. Otherwise leave it intact and report. Do not remove any other worktree or user files.

Stop after publication. No new READY packet or scientific work. Acceptance requires a clean synchronized principal checkout and verified preservation of the known local work, not merely a successful fallback worktree. If the local environment still blocks tests, report partial verification separately from synchronization. Raw-data parity is not implied by matching Git SHAs.
