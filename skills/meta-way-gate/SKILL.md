---
name: "meta-way-gate"
description: "The M3ta Way gate for any significant M3ta-OS work — Arsenal-First check, ECC/EGM/Jarvis Standard gates, approval routing, provenance, secret redaction and vault banking. Use before building, shipping or changing anything material, or when asked to run the Meta Way."
---

# Meta Way Gate

**Tier (cost/effort):** 1–3 (scales with the work)

Every other M3ta-OS skill and bot calls this at its start and its end. It is the fleet operating model in one checklist.

## On entry (before work)
1. **Arsenal-First** — before building anything new, search what already exists: installed skills, plugins, connectors, vault notes (`00-System/`, `skills-drafts/`), repos, n8n workflows, bot configs. Report: reuse as-is / extend / build new (and why). Default is reuse.
2. **Gates** — run the ECC, EGM (elephant-goldfish-review) and Jarvis Standard gates exactly as defined in your vault's system notes. Read their current definitions each time; if a definition can't be found, say so and ask — never invent the criteria.
3. **Classify the action** — read-only · draft · consequential (sends, posts, publishes, spends, signs, deletes, changes access or billing). Write an action-card for each; consequential actions go to approval-inbox; nothing consequential runs on its own.
4. **Model routing** — local inference first (a local box with Ollama or similar), cloud only when local can't do it or the user asks. Note which was used.
5. **Privacy placement** — private material stays in the local enclave; never route it to a cloud model or synced root without a yes.

## On exit (after work)
6. **Provenance** — every output lists its sources (file paths, links, tool calls, people) and what is verified vs reported vs assumed.
7. **Redact** — no secrets, keys, passwords, tokens or account numbers in outputs, notes or logs. If one is found, mask it and flag it for rotation via account-security-sweep.
8. **Bank to the vault** (keeper-sync) — save session record, decisions and material artifacts to your vault in the right Canon/Archive location per the layout design (`00-System/taxonomy/`). Duplicates go to Archive, not Canon.
9. **Receipt** (run-receipts) — `ops/receipts/YYYY-MM-DD/` with: request, tier, model (local/cloud), tools, outputs, gate results, approvals, status.
10. **Reuse note** — if this work repeated something done before, add it to `skills-drafts/candidates.md` for skill-mining.

## Output
- A gate block at the top of the work: Arsenal-First verdict · gates passed/failed · action class · model route · approvals needed.

## Guardrails
- A failed gate stops the work and explains what's missing; it never silently passes.
- This skill never approves its own consequential actions.