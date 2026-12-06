---
name: docs-drift-check
description: Compare what an Obsidian-style vault says (wikilinks, ports, active components) with what exists, and list the gaps. Read-only. Use after an infrastructure change or weekly on your system notes.
---

# Docs drift check

Use after any infrastructure change, and weekly on the notes that describe your system.

1. Run `python3 scripts/docs_drift.py VAULT --folders 00-System 01-Command-Center --retired ToolA ToolB` (add `--json` for machine output). Keep the `--retired` list in one place, such as a standing-instructions note, and update it when you retire a tool.
2. For each **missing link**, decide: write the note, or remove the link. Do not invent content for a missing note.
3. For each **port described more than one way**, check which service really listens (fleet-health-check) and fix the one wrong note plus your port registry.
4. For each **retired component mention**, mark it historical or remove the routing to it.
5. If several agents write to the vault, check that no other session is writing before you edit, and keep the vault's frontmatter conventions (for example `type`, `status`, `tags`).
