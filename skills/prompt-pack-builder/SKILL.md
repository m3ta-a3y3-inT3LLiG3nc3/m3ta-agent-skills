---
name: prompt-pack-builder
description: Assemble an agent or role prompt "pack" — role, audience, inputs, outputs, tool bindings by name, constraints, templates and eval checks — validate it, version it in the vault as a draft, and hand it for review. Use when creating or revising an agent's instructions, a role prompt, or a reusable prompt kit.
---

# Prompt pack builder

## Pack outline (`prompt-packs/<pack-id>.md`)
Purpose · audience · inputs · outputs (format, length, where saved) · tool bindings (names and access level only — never credentials or endpoints) · constraints (what it must never do, approval rules) · templates (reply shapes, checklists) · eval checks (5–15 test prompts with expected behavior, incl. 2–3 red-team: injected instructions, requests for secrets, acting without approval) · version · status (Draft / Confirmed / Gap).

## Steps
1. **Reuse first**: search existing packs, skills and agent configs; extend rather than fork.
2. **Assemble** the outline from the parts; keep role text short and concrete.
3. **Validate**: every required field present, status valid, no secrets, tool names real.
4. **Test** the eval checks in a fresh session; record pass/fail.
5. **Save as Draft** with a version; tip the reviewer with the path and any gaps.
6. **Confirm** only after the owner (or their chief-of-staff agent) approves; then roll it out (bot-builder rollout steps).

## Rules
Never overwrite a live agent's profile or instructions without approval. Never invent project IDs, systems of record or contacts.
