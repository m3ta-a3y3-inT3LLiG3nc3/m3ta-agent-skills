---
name: skill-router
description: Pick the right skill (or chain of skills) for a request from the installed catalog, and say which skill is missing when none fits. Use as the front door for vague requests, voice commands, HUD buttons, or when several skills could apply.
---

# Skill router

## Steps
1. **Restate the request** as: outcome · input given · output wanted · audience.
2. **Search the catalog**: installed skills' names and descriptions (and `skills.sh.json` groups if present). Shortlist up to 3 whose description matches the outcome, not just a keyword.
3. **Pick by precedence**: an explicit skill name from the user > a skill whose description names this exact situation > the narrower skill > the broader engine skill.
4. **Chains** for multi-part requests, in order, each output feeding the next. Common chains:
   - source → video-teardown/source-intel → content-cascade → hook-lab → publish-pipeline
   - competitor → app-teardown or funnel-teardown → offer-ladder-router → brand-engine
   - repo → repo-teardown → skill-mining → skill-lint → skills-publisher
   - failure → self-heal-loop → (repeat) agent-postmortem → skill-anneal
5. **Tier it**: a rule or lookup (no AI needed) · a quick single skill · a multi-skill chain. Use the lightest tier that works.
6. **No fit**: say so, do the task directly, and log it as a skill-mining candidate (request, steps taken) so a new skill can be made after the third time.

## Output
One line before acting: `Using <skill> (then <skill>) because <reason>.` Then run it.
