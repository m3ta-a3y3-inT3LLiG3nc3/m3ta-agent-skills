---
name: publish-gate-decision
description: Decision tree that sorts any outward action into low, medium or high risk and says whether an agent may proceed. Use before any publish, post, send, spend, clone, live config change or social account change.
---

# Publish and send gate

One gate for every outward action. Approval for one item never covers the next one.

## Tree (start at `leaves_house`)
- **leaves_house**: Does the action publish, post, send to someone outside the team, spend money, clone a voice or face, or reactivate a social account? Yes → `high` · No → `live_change`
- **live_change**: Does it change something live (a design pack, an ops doc, a tracker other agents read, an agent's config)? Yes → `medium` · No → `low`
- **high**: Is there a recorded yes from the owner for this exact item? Yes → `go_high` · No → `hold_high`
- **medium**: Has a human OK'd this change? Yes → `go_medium` · No → `hold_medium`
- **low** → Low risk. Do it, save the result, normal review.
- **go_high** → Proceed with exactly what was approved. Log the approval with the result.
- **hold_high** → Stop. Draft it, ask the owner with the full item inline, and wait.
- **go_medium** → Proceed. Note who OK'd it.
- **hold_medium** → Stage it as a draft or dry-run diff, ask, and continue other work.

## Notes
- When you ask, put the whole item in the message (the draft, the recipient, the amount), not a path to it.
- Ask once. Batch every open ask for the owner into one list per run.
- Never auto-post, never auto-spend, consent before any clone.
