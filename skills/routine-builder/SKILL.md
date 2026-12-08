---
name: routine-builder
description: Turn work done by hand more than twice into a scheduled routine with clear inputs, a health check, receipts, quiet hours, a budget and an off switch. Use when asked to automate, schedule, or "do this every week".
---

# Routine builder

## Qualify first
Automate only if: the task repeated ≥3 times, the steps are stable, the inputs are reachable by the agent, and the output is reversible or stays a draft. Otherwise write a checklist instead.

## Design card (`ops/routines/<slug>.md`)
- **Trigger**: schedule (pick an off-peak minute, not :00) or event.
- **Inputs**: sources, connectors and the account each acts as (connector-doctor must have verified them).
- **Steps**: link the skill(s) it runs; the routine itself should be a thin wrapper.
- **Autonomy**: the level from autonomy-ladder for this task class. Outward actions stay drafts unless a standing rule says otherwise.
- **Budget**: max runtime, max items per run, max paid calls/credits per run. Stop and report when hit.
- **Quiet hours**: no notifications or outward actions in the owner's off hours.
- **Idempotency**: how a re-run avoids duplicates (check for an existing draft/row/post before creating one).
- **Health check**: what "healthy" means (a receipt within N hours, status ok). fleet-health-check or a monitor reads it.
- **Failure path**: self-heal-loop, then one batched alert. Two failures in a row → pause the routine and alert.
- **Off switch**: exactly how to pause it, written in the card.

## Steps
1. Fill the card with the owner (5 questions max).
2. Dry-run once by hand; compare with the last manual run.
3. Schedule it; first 3 runs at L1 (drafts) regardless of level.
4. After 3 clean receipts, hand to autonomy-ladder for normal promotion.
