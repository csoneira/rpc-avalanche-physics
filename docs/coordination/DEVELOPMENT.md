# Online ChatGPT and local Codex collaboration

Repository: csoneira/rpc-avalanche-physics. Principal local checkout: `~/REPOSITORIES/rpc-avalanche-physics` on manzanita. Adopted 2026-12-15 at the user's request; informed by the actual development protocols in rpc-electroquasistatic-simulation and mingo-computing. No change to physical or numerical assumptions.

## Permanent branches and releases

| Branch | Responsibility |
| --- | --- |
| develop | All routine research, scientific design, implementation, fixes, software tests, proposal definitions, and documentation. Current coordination records live here. |
| test | Reviewed, frozen coherent candidate; independent software, model, integration and provenance validation. Do not repair the product here. |
| main | Accepted stable snapshots; explicit user approval before release. Immutable Semantic Versioning tags on verified main releases. |

Initial migration: develop inherits the complete research tip f02d4c2fd4761b377c70af4d611814919f7e9b17; test and main start at the unchanged historical baseline a61ef06934a28258513746d2131ecce25281f83f. Historical research/fonte1996-proposal-workflow is retained for immutable links and provenance but is no longer the active branch. PR #2 is the initial draft develop-to-test candidate. No release or promotion is implied. Old documentation may refer to historical branch names.

Implement on develop. Promote through a reviewed develop-to-test PR only after a coherent batch, exact revision and successful checks have been reviewed. Prefer one merge commit per candidate to retain producing revisions and first-parent clarity. Freeze the test SHA and return failures to develop. Promote test-to-main only after independent acceptance and explicit user approval. Verify post-merge CI and then create an immutable vMAJOR.MINOR.PATCH tag; do not tag untested code or invent an initial release version. Reconcile permanent branches without rewriting history. Policy does not imply server-side branch protection. Never force-push, delete historical refs, reset, clean, rebase or bypass approval.

Software tests check numerical contracts, configuration, interfaces and persistence. Model tests compare independent analytic limits or prior verified references, with explicit inputs, tolerances, units and provenance. Passing software tests is not experimental validation. Preserve Paulo Fonte's scientific attribution and archived source hashes.

## Local-first verification (2026-12-16)

Routine develop tests are executed locally by Codex using bounded ChatGPT-prepared packets, the actual authorized revision and the existing verified environment. Reuse accepted exact-source evidence, run focused tests for incremental changes and full regressions at coherent milestones. Hosted scientific regression checks run on test/main pushes, non-draft PRs targeting test/main and manual dispatch. The existing draft promotion PR may remain open during development: skipped checks are not acceptance evidence, and marking ready for review triggers validation. No promotion without independently reviewed exact-candidate successful gates. Do not dispatch hosted tests for routine coordination. Preserve evidence verification, compact handover checks, all scientific/resource/provenance checks and dependency policy. This does not authorize actual historical import, high-gain trajectories, host changes or releases. Trigger changes propagate to test/main only through authorized promotion.

## Project adapter and ownership

Follow the normative [shared protocol v2.0.1](../../DOCUMENTATION/COLLABORATION/README.md) and [project adapter](../../DOCUMENTATION/COLLABORATION/PROJECT.md). The sole live handover is root CONTINUATION.md on fetched origin/develop; AGENTS.md is the bootstrap. Use the principal checkout `~/REPOSITORIES/rpc-avalanche-physics` on manzanita tracking origin/develop. A separate registered worktree at `$HOME/.local/state/rpc-avalanche-physics/sync-worktree` is a safety fallback only. Preserve existing work and report whether the principal checkout is synchronized. Branch promotion and release authorization follow the preceding project policy.

Use Europe/Bucharest local ISO-8601 time with the explicit UTC offset. Per-prompt summaries and Codex exchange records belong in docs/research_log/; consolidated scientific reports remain in docs/reports/. Keep CONTINUATION at or below 100 whitespace-separated words and 2000 UTF-8 bytes; exact common nine fields. Validate with the shared checker including previous and expected parent before publication; legacy wrapper remains for CI. A handoff commit may contain only changes authorized for the packet or ChatGPT objective; report-only publication must not alter a frozen test candidate. Use expected-head/nonforced publication and independently verify the remote result. Both agents end their user-visible response with the common two-line project/sequence/SHA/status footer and actual completion time. The final line never overrides the remote owner.

## Scientific evidence

Active reusable implementation remains fonte1996/software and its focused tests. Historical exact source/configuration/transport/manifests are snapshots under fonte1996/research/archive_sources, not alternative active implementations. Do not overwrite or import into the active package indiscriminately. docs/coordination/archive_source_hashes.json records exact Git blob and SHA-256 identities. docs/coordination/archive_inventory.json identifies the companion ZIPs by exact whole-file SHA-256 and size; internal checksums were verified for nine archives (the two without checksum manifests are identified by their ZIP hash only). The original raw NPZ/GIF payloads are not committed in ordinary Git. Obtain the actual archives from their original downloads, store outside the checkout, verify before extraction, preserve originals; never reconstruct missing evidence or silently regenerate it. Research reports and historical summaries stay append-only. A later data storage/import decision must be explicit, not disguised as synchronization.

The latest scientific baseline is the paired confined/remote 17-field study and the nine concept reports. Existing gas inputs are synthetic, high-field collection is incomplete, and realistic gas/dielectric/temporal convergence validation remains outstanding. Do not proceed to new research until synchronization is reviewed and the user asks.

The last line of every ChatGPT and Codex response is exclusively the actual response-completion timestamp in UTC, exactly `YYYY-MM-DD HH:MM:SS UTC` (24-hour clock, seconds, no prefix, bullets, code fences, bold, local time or trailing text). Obtain it after remote verification; Codex uses `date -u '+%Y-%m-%d %H:%M:%S UTC'`; ChatGPT uses an actual clock and converts to UTC. If unavailable, use `Completion time unavailable` alone. This is a display rule: retain existing offset-aware Handoff fields and archive timestamp conventions; do not rewrite history.
