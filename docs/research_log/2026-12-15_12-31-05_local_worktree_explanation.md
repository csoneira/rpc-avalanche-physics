# Local synchronization worktree explanation

Record creation: 2026-12-15 12:31:05 +02:00 (Europe/Bucharest).

## User request
Explain why Codex is working under ~/.local rather than the principal checkout at ~/REPOSITORIES/rpc-avalanche-physics while SYNC-001 is still running.

## Assistant answer
The SYNC-001 packet prioritizes safe synchronization of the principal checkout, with a detached worktree at ~/.local/state/rpc-avalanche-physics/sync-worktree as a fallback if dirty state, divergence, file collisions, branch occupancy or another safety condition prevents using the principal checkout. A linked worktree shares Git history and objects but has an independent checkout. The exact reason for Codex's choice is not yet verified; inspect its published outcome. The intended normal working directory is the principal checkout tracking origin/develop, with isolated worktrees reserved for cases requiring separation or protection of local work. No interruption, cleanup, source change or branch promotion was requested. Deferred publication of this record to develop until Codex relinquishes ownership to avoid concurrent writes.
