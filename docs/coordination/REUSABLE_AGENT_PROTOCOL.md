# Reusable ChatGPT–Codex collaboration protocol
Version: 1.0.0 (2026-12-15). Copy and adapt this document, not another project's live handover. This is a project-neutral coordination pattern, not a software release version.

## Project adapter
Each adopting repository specifies its repository identity, authoritative coordination branch, AGENTS/start-document/CONTINUATION paths, principal checkout, optional safe worktree, evidence directory, release rules, timezone and scientific/data contracts. Keep those settings separate from this reusable core. RPC Avalanche Physics uses root AGENTS.md and CONTINUATION.md on develop, Europe/Bucharest time, and docs/research_log/. Other repositories may use different paths or coordination branches. Do not copy their active packet, private paths, data, or permissions.

## Division of work
Online ChatGPT leads diagnosis, scientific reasoning, design, implementation, tests, independent review and authorized branch operations. Local Codex is a low-cost executor: select the least expensive available model that reliably follows prepared commands and reports results. No specific model name or price is a permanent dependency. ChatGPT prepares code and exact runnable commands, so Codex need not solve scientific or architectural problems. The user selects the model in the client; a Markdown rule cannot change model settings.

One objective per packet. Prefer one focused invocation, small machine-readable outputs, existing accepted evidence, and no repeated successful CI. Target about 3 minutes of agent work; review or stop by 5 minutes. These are agent-overhead targets, not a numerical solver runtime limit. Separate long computations into explicitly authorized durable jobs with a lock, log, PID/start identity and bounded workload; never interrupt a writer merely to meet the budget. Report actual agent time, command time and elapsed time if measured; unknown is unknown. No unrelated exploration, unsolicited fixes, repeated polling, broad file scans or dependency upgrades.

## One authoritative handover
After initial repository identification in a new chat, the user need only say **continue** in either agent. Fetch the authoritative remote ref without force and read AGENTS plus CONTINUATION from the same commit, then only the linked active packet or evidence. The remote state, not a terminal's last message or chat history, determines ownership. Never assume a stale checkout is authoritative. Read longer policy/reference files on initial setup, when changed, or when relevant; do not load historical archives routinely.

CONTINUATION is replaced, never appended. Hard limit: 100 whitespace-separated words including metadata. Store long commands, technical findings and evidence in separate packet/report files and immutable exchange records. Keep one active packet. Every authoritative handover has a strictly increasing positive sequence number, a recorded local ISO-8601 timestamp with UTC offset, author, explicit next owner, state, reviewed base SHA, and evidence link. Do not invent clocks or revisions. Use the same timestamp in the final visible handoff line after remote verification. Sequence and verified remote revision disambiguate stale screens or clock skew.

| State | Owner | Meaning |
| --- | --- | --- |
| READY | CODEX | ChatGPT has published exactly one executable packet. |
| RUNNING | CODEX | An authorized durable job is still running; do not start a second job. |
| EXECUTED / PARTIAL / BLOCKED / INTERRUPTED | CHATGPT | Codex has finished or safely stopped and published the actual result. |
| IDLE | USER | ChatGPT reviewed the result; await an explicit new objective or approval. |

ChatGPT may issue READY only after reviewing the preceding result or receiving an authorized objective. Codex never issues the next READY packet. During READY/RUNNING, ChatGPT is read-only unless Codex relinquishes ownership and any writer is confirmed stopped. During a Codex result state, Codex is read-only. IDLE is not permission to invent a new task. Saying continue in the wrong agent must produce a short direction, not repository changes or a new handoff.

## Publish and verify
Before each write, verify expected remote head, branch, owner, scope and unique log path. Preserve dirty/local-only work, ignored files and stashes; no force, reset, clean, rebase or unauthorized merges. Use only packet-authorized paths. Codex normally writes the compact handover and one append-only evidence record; other outputs require explicit authorization. A frozen validation branch stays unchanged. Use a safe report-only commit based on the authoritative coordination ref if necessary. Push without force, verify the remote head and changed paths; never claim publication or tests that did not occur. Report even failure/partial/interruption, but do not transfer ownership while a writer remains active. If publication fails, preserve local evidence, tell the user the exact blocker and explicitly mark NO NEW HANDOFF; the prior remote state remains authoritative. Do not require manual transcript relay except when publication is genuinely blocked.

Archive each user prompt-response pair and each agent exchange separately according to the project's logging contract. Defer read-only conversation records during another agent's ownership and publish at the next safe opportunity, with honest creation timestamps. No secrets or private raw data in logs. Historical records never authorize work.

## Compact template (replace placeholders)
```markdown
# Current handover
Sequence: <positive integer>
Status: READY
Owner: CODEX
Packet: [P001](path/to/packet.md)
Base: <40-character reviewed SHA>
Evidence: [review](path/to/record.md)
Summary: <one sentence on the current result>
Next: <one bounded action>
Handoff: <ISO-8601 time with UTC offset> | CHATGPT -> CODEX
```
Base is the reviewed starting revision, not the hash of the commit being created. The packet supplies the exact target revision/ancestry and required refs. For a terminal result retain the executed packet link, link the actual result and set owner CHATGPT. For IDLE use Packet: NONE. A RUNNING update remains CODEX-owned.

## Last line of every agent response
A verified transfer must end with exactly this information, in one visible line (use the actual values):
`Handoff #17 | CHATGPT -> CODEX | READY | 2026-12-15T12:00:00+02:00`

A response without a verified new transfer ends instead with:
`No new handoff | Remote owner: CODEX | 2026-12-15T12:00:00+02:00`
If owner cannot be verified, say UNKNOWN. Example timestamps above are illustrative only. Never present an old instruction as a new transfer. The user can compare the final lines, but the verified sequence and remote owner are decisive. No text after the timestamp.

## Adoption and evolution
Copy this file into an authorized repository, define its adapter, point AGENTS and its start document to it, and adapt a compact handoff checker if useful. Keep project-specific scientific and production safeguards intact. Version policy changes, test the handoff contract, preserve the old policy in Git, and migrate only when no other agent is writing. The reference pattern is informed by the RPC-EQS and MINGO Computing workflows; it does not authorize changes in those repositories. A copy is independent, not a live cross-repository dependency.
