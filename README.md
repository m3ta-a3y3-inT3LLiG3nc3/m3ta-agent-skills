# M3ta agent skills

95 agent skills from **M3ta-OS**, an agentic operating system for running several businesses with AI agents. Each folder in `skills/` is one skill with a `SKILL.md`. They work with Claude Code, Cursor, Codex and other agents that read skills.

## Install

```bash
# all skills
npx skills add m3ta-a3y3-inT3LLiG3nc3/m3ta-agent-skills

# one skill
npx skills add m3ta-a3y3-inT3LLiG3nc3/m3ta-agent-skills --skill self-heal-loop

# see what's inside first
npx skills add m3ta-a3y3-inT3LLiG3nc3/m3ta-agent-skills --list
```

## Global skills brain: every agent, every machine

This repo is the M3ta-OS global skills brain. One command installs every skill once into `~/.agents/skills` and links it into each AI agent's own skills folder: Claude Code, Codex, Cursor, Cline, Gemini CLI, Antigravity, GitHub Copilot, Windsurf, OpenClaw, Amp and about 70 more.

```bash
# install or refresh everything, for every agent on this machine
bash <(curl -fsSL https://raw.githubusercontent.com/m3ta-a3y3-inT3LLiG3nc3/m3ta-agent-skills/main/scripts/install-everywhere.sh)

# or directly with the skills CLI
npx skills add m3ta-a3y3-inT3LLiG3nc3/m3ta-agent-skills --skill '*' -g -a '*' -y

# keep it current (run daily or after each push)
npx skills update -g -y
```

For models and tools that don't install skills (chat apps, API agents, custom bots, RAG indexes):

- **`llms.txt`**: a plain index of every skill with a direct link, written for language models to read.
- **`catalog.json`**: the same index, machine-readable (name, group, description, raw URL, bundled files).
- Each skill's raw URL can be fetched and placed in a system prompt or knowledge base.

After adding or editing skills, run `python3 scripts/build_catalog.py`, then run skill-lint, then push.

## What's inside

| Group | Skills |
| --- | --- |
| The M3ta Way | meta-way-gate · elephant-goldfish-review · action-card · approval-inbox · offer-check · claim-evidence-check · publish-gate-decision · keeper-sync · memory-write-router · agent-handoff-note · dictate-clean |
| Self-healing & autonomy | self-heal-loop · run-receipts · skill-anneal · agent-postmortem · autonomy-ladder · connector-doctor · resume-check · routine-builder · skill-router |
| Agent fleet & missions | mission-cockpit · executor-handoff · long-reports-to-docs · bot-builder · bot-fleet · prompt-pack-builder · spec-first-build · knowledge-sync-preflight · agent-platform-audit · orbit-roster-audit |
| Content | content-cascade · source-intel · video-teardown · youtube-growth-agent · tutorial-builder · edit-pipeline · corpus-ingest |
| Social | social-engine · hook-lab · trend-radar · outlier-remix · persona-engine · community-engine · reputation-engine |
| Coach Meta | coach-meta · coach-meta-weekly-calendar · becoming-meta-origin-story · becoming-meta-self-audit · youth-program-ops · voice-studio |
| Publishing | publish-pipeline · affiliate-disclosure · newsletter-ops · review-pipeline |
| Design | m3ta-design-cube · design-token-extract · visual-qa · brand-asset-pack · thumbnail-lab · brand-engine · grokbot-design · board-operating-kit |
| Reverse engineering | app-teardown · funnel-teardown · repo-teardown · rea-intake |
| Growth, sales & partners | revenue-swarm · leadgen-engine · lead-batch-processor · sales-engine · offer-ladder-router · followup-drafter · crm-stage-sync · partner-engine · partner-coached-content · decision-audit · affiliate-engine · research-engine |
| Business ops | weekly-ceo-review · weekly-rituals · ops-engine · analytics-engine · finance-flags · entity-admin · account-security-sweep · sovereign-stack · vault-index · client-install-engine |
| Skill building | skill-mining · skill-lint · skills-publisher |
| Engineering | repo-audit · fleet-health-check · docs-drift-check · release-gate |

## How they fit together

```
request ─► meta-way-gate ─► skill-router ─► the right skill (or chain)
                               │
                               ├─ outward action? ─► publish-gate-decision / autonomy-ladder
                               ├─ failure?        ─► self-heal-loop ─► (repeat) agent-postmortem
                               └─ every run       ─► run-receipts ─► skill-anneal (weekly) ─► better skills
```

- **run-receipts** is the backbone: every skill writes one, and `receipt.py summary` shows which skills fail or get corrected most.
- **skill-anneal** turns those receipts and your corrections into small, tested edits to the skills themselves.
- **meta-way-gate** wraps significant work: reuse first, EGM review (elephant-goldfish-review), action levels (action-card), approvals (approval-inbox), and banking results to the vault (keeper-sync).
- **autonomy-ladder** lets agents earn more freedom on a clean track record and drops them back after an incident.

## Scripts (Python 3, standard library)

| Skill | Script | Does |
| --- | --- | --- |
| run-receipts | `scripts/receipt.py` | create receipts; summarize runs, failures and corrections per skill |
| skill-lint | `scripts/skill_lint.py` | check SKILL.md frontmatter, names, referenced files, secrets, skills.sh.json |
| skills-publisher | `scripts/private_scan.py` | find private names, emails, phones, IPs, paths and keys before publishing |
| design-token-extract | `scripts/extract_tokens.py` | count colors, fonts, sizes, radii, shadows and CSS variables in stylesheets |
| visual-qa | `scripts/contrast_check.py` | WCAG contrast for color pairs or a whole palette |
| repo-audit | `scripts/repo_audit.py` | find uncommitted work and broken worktrees (read-only) |
| fleet-health-check | `scripts/fleet_health.py` | check ports, scheduled jobs and logs against a registry (read-only) |
| docs-drift-check | `scripts/docs_drift.py` | find broken wikilinks, conflicting ports and retired tools in a vault (read-only) |

`templates/skill-template.md` is the starting point `source-intel` uses when it turns a method into a new skill.

## Ground rules every skill follows

- **Drafts by default.** Publishing, sending, spending and deleting wait for a human yes, unless the owner wrote a specific standing rule.
- **Confirmed facts only.** Unsourced numbers are marked "not sourced", never estimated.
- **Verify by reading back.** A tool saying "success" isn't proof; skills re-read what they wrote.
- **Receipts.** Every run leaves a short record of what it did and what failed.

Many skills mention connectors (Descript, Handler, Canva, Postiz, Kit, Notion, Orbit and others). Use whichever you have; the steps still make sense without them.

## Contributing

Run `python3 skills/skill-lint/scripts/skill_lint.py .` before opening a pull request. It must report 0 errors.

## License

[MIT](LICENSE)
