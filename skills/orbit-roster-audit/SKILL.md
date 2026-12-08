---
name: orbit-roster-audit
description: Audit an agent roster (Orbit or similar) for agents that never ran, never produced a result, look stuck in "running", have no project, or share a name; propose a keep/merge/retire list. Read-only. Use monthly or when the agent list feels bloated.
---

# Agent roster audit

Built for Orbit (`orbit_list_agents`), but works on any agent platform that can list agents with their runs and results.

1. List every agent. The result is usually large: save it to a file and summarise it with a script, not by reading it inline.
2. Bucket every agent: never ran; zero results; status `running` but no run in 24 h; no project; duplicate display name.
3. For each duplicate name, keep the one with the most results and the newest run; mark the rest "merge into X".
4. Write the proposal as one table (agent, bucket, proposal, reason) and save it as a draft result.
5. Do not pause, archive or edit agents. The owner approves the list first; then changes go one batch at a time.
6. Record today's counts per bucket as a baseline, so the next audit can show the change.
