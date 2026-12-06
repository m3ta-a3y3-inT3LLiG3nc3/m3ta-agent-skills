# M3ta agent skills

Agent skills from **M3ta-OS**, an agentic operating system for running several businesses with AI agents. Each folder in `skills/` is one skill with a `SKILL.md`. They work with Claude Code, Cursor, Codex and other agents that read skills.

## Install

```bash
# all skills
npx skills add m3ta-a3y3-inT3LLiG3nc3/m3ta-agent-skills

# one skill
npx skills add m3ta-a3y3-inT3LLiG3nc3/m3ta-agent-skills --skill content-cascade
```

## What's inside

| Group | Skills |
| --- | --- |
| Content | content-cascade · source-intel · video-teardown · tutorial-builder · edit-pipeline |
| Growth | research-engine · social-engine · affiliate-engine · leadgen-engine · sales-engine · brand-engine · analytics-engine |
| Agentic OS | ops-engine · vault-index · skill-mining · client-install-engine |
| Agent governance | claim-evidence-check · publish-gate-decision · memory-write-router · agent-handoff-note |
| Engineering | repo-audit · fleet-health-check · docs-drift-check · release-gate · orbit-roster-audit · rea-intake |
| Design | m3ta-design-cube · grokbot-design · board-operating-kit |

The three audit skills (`repo-audit`, `fleet-health-check`, `docs-drift-check`) ship a small Python 3 script in their `scripts/` folder. All three are read-only.

`templates/skill-template.md` is the starting point `source-intel` uses when it turns a method into a new skill.

## Ground rules every skill follows

- **Drafts only.** Publishing, sending, buying and deleting wait for a human yes.
- **Confirmed facts only.** Unsourced numbers are marked "not sourced", never estimated.
- **Receipts.** Skills that write to a vault also write a short receipt of what they did.

Many skills mention connectors (Descript, Handler, Canva, Postiz, Kit, Notion and others). Use whichever of those you have connected; the steps still make sense without them.

## License

No license has been chosen yet, so all rights are reserved for now. Open an issue if you want to reuse something.
