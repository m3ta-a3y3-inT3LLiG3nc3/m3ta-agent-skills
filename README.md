# M3ta agent skills

62 agent skills from **M3ta-OS**, an agentic operating system for running several businesses with AI agents. Each folder in `skills/` is one skill with a `SKILL.md`. They work with Claude Code, Cursor, Codex and other agents that read skills.

## Install

```bash
# all skills
npx skills add m3ta-a3y3-inT3LLiG3nc3/m3ta-agent-skills

# one skill
npx skills add m3ta-a3y3-inT3LLiG3nc3/m3ta-agent-skills --skill self-heal-loop

# see what's inside first
npx skills add m3ta-a3y3-inT3LLiG3nc3/m3ta-agent-skills --list
```

## What's inside

| Group | Skills |
| --- | --- |
| Self-healing & autonomy | self-heal-loop · run-receipts · skill-anneal · agent-postmortem · autonomy-ladder · connector-doctor · resume-check · routine-builder · skill-router |
| Content | content-cascade · source-intel · video-teardown · tutorial-builder · edit-pipeline |
| Social | social-engine · hook-lab · trend-radar · outlier-remix · persona-engine · community-engine · reputation-engine |
| Publishing | publish-pipeline · affiliate-disclosure · newsletter-ops · review-pipeline |
| Design | m3ta-design-cube · design-token-extract · visual-qa · brand-asset-pack · thumbnail-lab · brand-engine · grokbot-design · board-operating-kit |
| Reverse engineering | app-teardown · funnel-teardown · repo-teardown · rea-intake |
| Growth & sales | research-engine · leadgen-engine · sales-engine · offer-ladder-router · followup-drafter · crm-stage-sync · affiliate-engine |
| Business ops | weekly-ceo-review · ops-engine · analytics-engine · finance-flags · vault-index · client-install-engine |
| Agent governance | claim-evidence-check · publish-gate-decision · memory-write-router · agent-handoff-note |
| Skill building | skill-mining · skill-lint · skills-publisher |
| Engineering | repo-audit · fleet-health-check · docs-drift-check · release-gate · orbit-roster-audit |

## How they fit together

```
request ─► skill-router ─► the right skill (or chain)
                               │
                               ├─ outward action? ─► publish-gate-decision / autonomy-ladder
                               ├─ failure?        ─► self-heal-loop ─► (repeat) agent-postmortem
                               └─ every run       ─► run-receipts ─► skill-anneal (weekly) ─► better skills
```

- **run-receipts** is the backbone: every skill writes one, and `receipt.py summary` shows which skills fail or get corrected most.
- **skill-anneal** turns those receipts and your corrections into small, tested edits to the skills themselves.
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
