---
name: "bot-fleet"
description: "M3ta-OS bot fleet manager — registry of every bot and agent (every assistant, persona agent and router), their instructions, access scopes, health and drift. Use for \"check my bots\", sync agent instructions, or audit bot access."
---

# Bot Fleet

**Tier (cost/effort):** 2 for checks, 3 for changes
**Schedule (optional):** fleet check with the Monday 9:00 weekly upgrade

## Fleet registry
`vault/00-System/fleet/registry.md` — one row per bot/agent:
name · job · brand(s) · runtime and machine (home server, laptop, cloud, agent platform) · model (local/cloud) · instruction file path (`agents/<bot>/AGENTS.md`, `CLAUDE.md`, persona prompt) · tools/MCPs it can reach · access scope (read-only / draft / act) · channels (iMessage, Slack, Telegram, web) · owner · status · last verified.
Seed it with every bot you know of, and confirm each with the owner.

## Steps
1. **Meta Way gate** (meta-way-gate) on entry.
2. **Inventory** — read the instruction files and configs the user has granted; never read credential files. Add missing bots, mark retired ones (never delete rows).
3. **Instruction drift** — compare each bot's AGENTS.md / CLAUDE.md against the canonical fleet rules (vault as canonical record, provenance, no secrets, review gates, Arsenal-First). List missing or conflicting rules per bot.
4. **Access audit** — for each bot: what it can actually reach vs what its job needs. Flag over-broad access, stale tokens, endpoints that should be read-only, and anything with send/post/spend power that doesn't route through approval-inbox.
5. **Health** — one harmless read per bot (ping, status, last run). Record green / yellow / red with the error.
6. **Sync plan** — proposed edits per instruction file as diffs. Apply only after approval; then re-verify.
7. **Report** — red first, then drift, then access tightening, then upgrade ideas.

## Output
- Registry updated; `fleet/checks/YYYY-MM-DD.md`; instruction diffs in `fleet/diffs/`

## Guardrails
- Never read, copy or store credentials or tokens; note only that a credential exists and where it's managed.
- No config, permission or access changes without approval; reductions in access are still changes.
- A bot never gets more access than its registry row says it needs.
- Receipt to `ops/receipts/YYYY-MM-DD/`.