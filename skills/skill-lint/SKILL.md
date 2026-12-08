---
name: skill-lint
description: Check skills before they ship — YAML frontmatter parses, name matches its folder, description says when to use it, referenced scripts and files exist, no secrets, and the skills.sh.json groups match real skills. Use before committing, publishing or annealing any skill.
---

# Skill lint

Two of our skills once vanished from installs because a colon in a description broke the YAML. This catches that class of problem.

## Run
`python3 scripts/skill_lint.py <repo-or-skills-folder>` (add `--json` for machine output). Exit code 1 if any error.

## What it checks
- **error** frontmatter missing or not valid YAML (needs PyYAML; falls back to a strict check that flags unquoted `: ` inside values)
- **error** `name` missing, or not equal to the folder name, or not lowercase-hyphen
- **error** `description` missing
- **warn** description over 1024 characters, or under 60, or with no "use when / use for / use to / use before / use on / use after / use as" style trigger
- **error** a `scripts/...` or `references/...` path mentioned in SKILL.md that does not exist
- **error** two skills with the same name
- **error** something that looks like a secret (API key, private key block, token)
- **error/warn** `skills.sh.json`: invalid JSON, a group with no title or skills, a listed skill that does not exist (warn), a skill in two groups (warn), skills not in any group (info)

## Fixing
- Quote descriptions that contain `: `, or use `description: >-` on its own line.
- Rename the folder or the `name` so they match; skills.sh slugs come from these.
- Re-run until clean, then install once with the skills CLI to confirm the count matches.
