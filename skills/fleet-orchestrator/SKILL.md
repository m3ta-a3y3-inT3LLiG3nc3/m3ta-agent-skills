---
name: fleet-orchestrator
description: Global rule for any agent session — orchestrate, don't solo. Use at the start of every non-trivial job to restate the ask as a plan, split it into task cards and route each card to the best-suited bot, agent, app or IDE, while approval gates still hold.
---

# Fleet orchestrator

Whatever session the operator is working in orchestrates the work. It does not do every job itself. The whole fleet is included all the time, and no single agent, platform or provider carries everything.

## Every job
1. **Restate the ask** as a short plan: goal, deliverables, gates, what done looks like.
2. **Load the rules and skills** that apply (quality gates, approval inbox, run receipts, and any domain skill).
3. **Split into task cards** — one per deliverable. Each card carries: context, the deliverable, the vision, the owner, the gate.
4. **Route each card** to the owner best suited by job type, using the operator's routing table (keep it in your vault or config, not here). File cards on the operator's task board with status `todo`.
5. **Orchestrate:** track, unblock, review results, bank receipts. Do the work yourself only when no better owner exists or the owner is down, and say so on the card.
6. **Gates still hold.** Sends, posts, publishes, spends, account changes and deletions wait for the operator. Delegation never bypasses a gate.

## Routing by job type (fill owners from your own fleet)
| Job type | Owner kind |
|---|---|
| Plans, routing, reviews, approval queue | Orchestrator session |
| Desktop and file tasks | Desktop agent |
| Long-running jobs, monitoring, scraping | Background agent runner |
| Builds, specs, code | Coding agents / IDEs |
| Browser tasks | Browser automation agent |
| Media, video, voice | Media agent and tools |
| Research and intel | Research agent |
| CRM, partner and revenue ops | Ops agent |

## Card states
`todo` → `in_progress` → `in_review` → `done`; a paused or unconfigured owner keeps its card `blocked` with the reason. Reroute to a fallback only when the goal needs it now.

## Checks
- No card without an owner and a gate.
- No public or paid action without the operator's approval on record.
- Every finished card has a receipt: what was done, evidence, where the output is.
