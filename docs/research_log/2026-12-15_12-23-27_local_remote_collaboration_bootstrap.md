# Local/remote synchronization and permanent development workflow

Record creation: 2026-12-15 12:23:27 +02:00 (Europe/Bucharest).

## User request
Synchronize the very old local manzanita checkout with the latest remote research, establish combined online ChatGPT/local Codex collaboration following RPC-EQS and MINGO Computing, and adopt develop/test/main. Pause new scientific work until synchronization and user authorization.

## Work and decisions
Verified actual remote main a61ef06934a28258513746d2131ecce25281f83f, historical research tip f02d4c2fd4761b377c70af4d611814919f7e9b17, draft PR #1, all nine concept reports, and the lack of raw NPZ files in Git. Consulted the actual collaboration and branch policies of both referenced repositories. Created develop from full research tip and test from unchanged main; retained historical research ref. Opened draft PR #2 develop → test; no promotion or release. Recovered 118 exact archive source/configuration/transport/provenance files, in a distinct historical snapshot namespace, and verified every original blob SHA against the prepared remote Git tree. Verified all available embedded archive checksum manifests (nine ZIPs); eleven original archives identified by whole-file SHA-256 and size. Raw arrays remain outside ordinary Git; exact original files are needed for full data parity. No numerical runs or physical conclusions changed.

Established live CONTINUATION.md, AGENTS rules, ChatGPT entrypoint, development policy and first bounded SYNC-001 Codex packet. Added evidence-verification command. Local shell is not accessible to online ChatGPT: principal checkout, dependencies, local-only work, actual tests and archive availability remain to be verified by Codex. The local agent must preserve differences, safely synchronize, execute existing checks only, publish its result to develop, and stop. Branch protection and release gates are policy, not asserted server settings. Next actor Codex; ChatGPT reviews remote report; new science waits for the user's instruction.
