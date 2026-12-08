---
name: agent-postmortem
description: Blameless incident review for an agent or automation that did the wrong thing, did something twice, sent something it should not, or silently failed. Produces a timeline, root cause and fixes that land in skills, gates or tests. Use after any incident with real-world impact.
---

# Agent postmortem

## When
Something reached the outside world wrongly (sent, posted, published, spent, deleted), a run claimed success but did not deliver, or a human lost more than an hour cleaning up.

## Steps
1. **Contain first.** Stop the routine or agent (pause the schedule), undo what can be undone, tell affected people if needed. Record each containment step.
2. **Timeline** from receipts, logs and messages: time, actor (agent/human/system), action, evidence link. Facts only.
3. **Impact**: who or what was affected, how much, for how long.
4. **Root cause** with "5 whys", ending at something fixable: a missing check, an ambiguous instruction, a wrong default, a missing gate, a tool behaving differently than assumed. "The model made a mistake" is never the root cause.
5. **What went right** (a gate that caught part of it, a receipt that made it easy to trace).
6. **Fixes**, each with an owner and a type:
   - guard: a new check or approval gate (publish-gate-decision, autonomy-ladder demotion)
   - skill: an edit via skill-anneal, with a test case built from this incident
   - tool: a script, a lint rule, a monitor
   - doc: a learning saved to shared memory
7. **Autonomy**: lower the autonomy level for that task class until the fixes have 5 clean runs.

## Output
`ops/postmortems/YYYY-MM-DD-<slug>.md` with the sections above, plus a receipt. Share the summary with the owner; fixes go on the task list.

## Rules
- Blameless: describe systems and steps, not people or models as "bad".
- No secrets or customer private data in the write-up.
