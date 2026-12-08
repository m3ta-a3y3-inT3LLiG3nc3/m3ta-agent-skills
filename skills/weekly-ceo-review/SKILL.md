---
name: weekly-ceo-review
description: One-page weekly review across every brand or business — scoreboard vs last week and target, last week's priorities, wins, problems, decisions needed, and next week's top 3 per brand. Use for the weekly review, "where are we at?", or planning the week.
---

# Weekly CEO review

Short enough to read in 3 minutes. Sits on top of analytics-engine (numbers), ops-engine (tasks) and run-receipts (what the agents did).

## Steps
1. **Gather**: KPIs per brand, finance-flags, open tasks and blocked receipts, reputation alerts, last week's priorities and decisions, `receipt.py summary --days 7`.
2. **Scoreboard**: per brand, 3–5 numbers vs last week and vs target, green/yellow/red (e.g. leads, cost per lead, appointments, closes; affiliate clicks/orders/commission; content shipped and reach; installs, MRR).
3. **Last week's priorities**: done / partly / not done, one line why.
4. **Wins** (max 5) and **problems** (max 5, each with the proposed fix).
5. **Decisions needed**: each as a question with options and a recommendation. Nothing is decided on the owner's behalf.
6. **Next week**: top 3 per brand + the one thing that matters most overall. Approved priorities become tasks (ops-engine).
7. **System health**: broken connectors (connector-doctor), skills to anneal (skill-anneal), repeated manual work worth a routine (routine-builder / skill-mining).

## Output
`reviews/YYYY-WW-ceo-review.md`; decisions logged after the owner answers. Receipt.

## Guardrails
Only numbers pulled from sources; mark anything estimated or missing. Planning only — no sending, posting or spending.
