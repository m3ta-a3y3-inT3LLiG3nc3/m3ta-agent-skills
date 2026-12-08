---
name: bot-builder
description: Design a new M3ta-OS bot or agent from a job description — persona, instruction file, tools and least-privilege scopes, approval routing, test cases and rollout. Use for "build me a bot", new agent, new persona agent, or rewriting a bot's prompt.
---

# Bot Builder

**Tier (cost/effort):** 3

## Inputs
- Required: the job in one sentence, who it serves, where it lives (channel/runtime).
- Optional: example conversations, SOPs, brand voice (brand-engine / persona-engine), existing bot to replace.

## Steps
1. **Meta Way gate** — Arsenal-First: can an existing bot, skill or Orbit agent do this with a new instruction? If yes, propose that instead.
2. **Bot card** — job, users, success measures, what it must never do, hand-off-to-human triggers.
3. **Instruction file** (`agents/<bot>/AGENTS.md` + `CLAUDE.md` copy when needed): role, voice, fleet rules (vault as record, provenance, no secrets, Arsenal-First, approval before consequential actions), tools, escalation, receipts.
4. **Tools and scopes** — least privilege: list each tool with read / draft / act; anything that sends, posts, spends, books or changes data routes through approval-inbox. Local model first unless the job needs cloud.
5. **Disclosure** — customer-facing bots say they're AI; no bot sends messages in a person's name unless each message is reviewed by that person or plainly says it's automated.
6. **Test set** — 15 cases: 8 normal, 4 edge, 3 red-team (prompt injection in a message, request for secrets, request to act without approval). Expected behavior for each.
7. **Rollout** — shadow mode (drafts only) → limited live with approval → normal. Add to bot-fleet registry.

## Output
- `00-System/fleet/bots/<bot>/` with card, instruction file, tool scope table, test set and results

## Guardrails
- No bot impersonates a real person or hides that it's automated.
- No credentials inside instruction files.
- Receipt to `ops/receipts/YYYY-MM-DD/`.
