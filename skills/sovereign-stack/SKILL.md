---
name: sovereign-stack
description: Plan sovereign, self-hosted replacements for SaaS tools in M3ta-OS or a client stack — needs, open-source and self-hosted options, cost and risk, data migration and cutover. Use for "self-host this", "replace X", a sovereign rebuild, or sovereign-audit recommendations.
---

# Sovereign Stack

**Tier (cost/effort):** 3

## Inputs
- Required: the tool or capability to replace and why (cost, privacy, outages, lock-in, credits running out).
- Optional: usage numbers, data volume, users, hardware available (a home server, laptop, cloud VM).

## Steps
1. **Meta Way gate** — Arsenal-First: can something already running do it?
2. **Needs spec** — features actually used (from the product's public docs and our own usage), data held, integrations, users, uptime needs. Work from public documentation and our own data — no reverse-engineering private APIs, bypassing auth or copying proprietary code.
3. **Options** — 2–4 self-hosted or open-source candidates (plus "keep the SaaS"): license, maturity, maintenance load, hardware needs, security posture, export/import paths (research-engine, cited).
4. **Score** — fit, total cost (hardware + time + hosting), risk, privacy gain, reversibility. Recommend one with reasons.
5. **Migration plan** — export data from the current tool via its official export, transform, import, verify counts; parallel run; cutover date; rollback plan.
6. **Run plan** — where it runs (connector-doctor registry), backups, updates, monitoring, who maintains it.

## Output
- `vault/00-System/stack/sovereign/<tool-slug>.md` (spec, options, decision, migration plan)

## Guardrails
- Respect licenses and terms of service; no circumventing access controls.
- No data migration or cancellation without approval; keep the old system until verified.
- Receipt to `ops/receipts/YYYY-MM-DD/`.
