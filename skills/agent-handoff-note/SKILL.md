---
name: agent-handoff-note
description: Writes a handoff so the next agent (or the next session) can continue a task without asking the owner anything twice. Use when ending a run with work unfinished, passing work to another agent, or before a context reset.
---

# Agent handoff note

## Template
```
# Handoff — <task name>
## Outcome wanted (one line, in the owner's words)
## Current verified state (dated; a source for each fact)
## Do, in order  1. … 2. … 3. …
## Guardrails (secrets, confirmed-only facts, never-send list)
## Definition of done + how to report back (one message, counts not secrets)
## Waiting on the owner (one batched list — ask once, together)
```

## Rules
- Every fact carries a date and a source. "Verified live" means you saw it this run.
- Name stale drafts as stale so nobody sends them.
- Never put endpoint URLs, tokens or password-manager values in a handoff.
- Save the handoff where the receiving agent will look, and tell that agent it is there.
