---
name: memory-write-router
description: Decision tree for where a piece of agent knowledge should be saved — standing instruction, ratified doc, skill, learning, file or result. Use whenever an agent is about to save something and is unsure which place owns it.
---

# Memory write router

"Save to memory" is not one action. This tree picks the right place, so the shared brain stays clean and nothing important lands as a throwaway note. Built for Orbit, but the categories fit any agent memory system.

## Tree (start at `is_rule`)
- **is_rule**: Did the owner give a standing instruction (tone, format, a source to stop using, something for every future run)? Yes → `save_instruction` · No → `is_ratified`
- **is_ratified**: Is it ground truth the owner ratified (ideal customer, offer and pricing, brand voice, ownership boundaries)? Yes → `authoritative_doc` · No → `is_method`
- **is_method**: Is it a repeatable method other agents should reuse (a format, a checklist, thresholds)? Yes → `save_skill` · No → `is_lesson`
- **is_lesson**: Is it a lesson that will clearly improve future runs (how a tool really behaves, what works)? Yes → `save_learning` · No → `is_file`
- **is_file**: Is it a real file (doc, deck, script, export)? Yes → `save_file` · No → `save_result`

## Outcomes
- **save_instruction** → Save it as a named instruction (the same name updates it). Then make the agent's prompt agree with it. In Orbit: `orbit_decide kind='instruction'`.
- **authoritative_doc** → Propose the change to the knowledge base (read first, edit only the asked part). Only the owner's own client writes it; other agents put a suggested change in their output.
- **save_skill** → Add or update the skill in the skills repo, then sync it. Never hand-save divergent copies.
- **save_learning** → Save as a learning, shared with the project or everyone when it applies to them. In Orbit: `orbit_learn`.
- **save_file** → Save the file with a stable reference so it versions in place; mark it authoritative only if the owner ratified it.
- **save_result** → Save as a result marked "checked" or "draft". Local drafts go to an inbox folder only.

## Rules
- Never write a secret, endpoint URL or token anywhere, in any of these.
- One subject, one instruction: update by name, never keep two.
