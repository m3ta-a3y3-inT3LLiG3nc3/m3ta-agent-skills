---
name: autonomy-ladder
description: Decide how much an agent may do on its own for each kind of task (L0 suggest to L4 act and report weekly), promote on a clean track record, demote after an incident. Keeps a standing permissions file. Use when setting up an agent, when asked "can it just do this?", or after a postmortem.
---

# Autonomy ladder

## Levels
| Level | Agent may | Human does |
|---|---|---|
| L0 Suggest | describe what it would do | everything |
| L1 Draft | prepare drafts, staged changes, dry-run diffs | approves each item |
| L2 Act, confirm after | do reversible internal work, report each run | reviews receipts daily |
| L3 Act, report daily | do reversible work incl. scheduled runs; batch one daily summary | spot-checks |
| L4 Act, report weekly | routine reversible work at scale | reviews weekly + exceptions |

**Ceiling:** anything that publishes, sends to people outside the team, spends money, signs, deletes data permanently, or changes access stays at **L1** forever unless the owner writes a specific standing rule naming the action, target and limit (for example "post approved queue items to the brand X page, max 3/day"). Payments and trades are never automated.

## Permissions file
`ops/autonomy.md`, one row per task class:
`task class | level | since | clean runs | last incident | standing rule (if any) | review date`

## Promote
After **10 clean runs** (receipt `ok`, 0 corrections) at a level, propose +1 level to the owner. One step at a time. The owner approves in writing; record the date.

## Demote
Any of: a postmortem-worthy incident, 2 corrections in 5 runs, a run that acted outside its rule → drop to L1 for that task class immediately, reset clean runs, note the reason.

## Steps
1. List the task classes the agent does (from its skills and recent receipts).
2. Assign starting levels: new task classes start at L1.
3. Each week, read receipts (run-receipts summary), update clean-run counts, propose promotions, apply demotions.
4. Every skill and routine checks the file before acting; if its task class is not listed, it is L0.
