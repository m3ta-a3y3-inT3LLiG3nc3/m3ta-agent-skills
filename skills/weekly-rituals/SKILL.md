---
name: weekly-rituals
description: Run the M3ta-OS weekly rituals — Monday Creator Commerce, Monday Weekly Upgrade, the recurring Partner Sweep and Friday Triage — each as a short, timeboxed checklist with an output. Use when one of those calendar blocks starts or the user says "run creator commerce", "weekly upgrade", "partner sweep" or "Friday triage".
---

# Weekly Rituals

**Tier (cost/effort):** 2
**Schedule:** matches the calendar blocks (Mon 8:00 Creator Commerce, Mon 9:00 Weekly Upgrade, Partner Sweep on its days, Friday Triage). Confirm times against the live calendar.

Each ritual fits its block (15–30 min) and ends with one note in `ops/rituals/YYYY-MM-DD-<ritual>.md`.

## Creator Commerce (Mon, 30 min)
1. Affiliate and storefront status per product: links/codes live, attribution working (flag any lost tracking IDs), payouts on time (finance-flags).
2. Compliance status changes (claim-evidence-check) and approvals waiting from brands.
3. This week's 3 commerce posts/videos (affiliate-engine + social-engine) → drafts to approval-inbox.

## Weekly Upgrade (Mon, 30 min)
1. Read last week's receipts, failures and the skill-candidates list.
2. Pick ONE upgrade: a broken connector, a manual step to automate, a skill to improve, a bot fix.
3. Meta Way gate (Arsenal-First) → small plan → ship or schedule it. Log before/after.

## Partner Sweep (15 min)
1. Scan partner threads and partner cards: waiting on us / waiting on them / overdue.
2. Draft replies for waiting-on-us (approval-inbox); nudge drafts for overdue.
3. New terms or decisions → decision-audit.

## Friday Triage (30 min)
1. Approval inbox to zero (approve/reject/defer).
2. Account-security-sweep and billing alerts.
3. Open loops: tasks, tickets, blocked runs → do / delegate / defer / drop.
4. Feed the Sunday weekly-ceo-review.

## Guardrails
- Timebox: if it doesn't fit the block, it becomes a task, not scope creep.
- Nothing sends or posts from a ritual without approval.
- Receipt to `ops/receipts/YYYY-MM-DD/`.
