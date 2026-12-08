---
name: executor-handoff
description: For work needing several specialists, brief ONE executor agent that picks the team, gets the plan approved, assigns sub-tasks and returns one acceptance package — instead of prompting many specialists in parallel by hand. Use whenever a task would otherwise mean messaging several agents yourself.
---

# Executor handoff

## Steps
1. The orchestrator (you or a chief-of-staff agent) writes the mission spec (mission-cockpit): objective, limits, artifact path.
2. Route it to one executor agent (a general execution agent, or a named lead for code work).
3. The executor proposes team + step plan → **Approve Plan** gate.
4. The executor assigns research / data / content / code specialists, each with a scoped brief and time limit.
5. Briefs and replies stream with timestamps; long outputs land in files (long-reports-to-docs).
6. The executor returns a single acceptance package: what was done, artifact links, tests passed, open issues → Review → Delivered.

## Don't
Send the same ask to every specialist without an executor; let specialists talk to the owner directly mid-mission (questions go through the executor, batched); let any specialist take outward actions — those come back as drafts.
