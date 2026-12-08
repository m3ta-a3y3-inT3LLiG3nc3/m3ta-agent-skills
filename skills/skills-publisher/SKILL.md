---
name: skills-publisher
description: Take skills from a private repo or plugin and publish a clean public skills repo — pick skills, strip private details, convert other formats to SKILL.md, group them in skills.sh.json, lint, push and confirm they install and appear on skills.sh. Use when asked to share, open-source or list skills on skills.sh.
---

# Skills publisher

## 1. Pick
List candidate skills with a one-line verdict each: publish as is · publish after cleaning · keep private (built around one client, partner, deal or internal system). Get the owner's picks and the repo name. A public repo is visible to anyone: confirm before creating it.

## 2. Clean (every file, by reading it — not just by search)
Remove or generalize:
- people's names (partners, clients, family), private deal terms, prices that are not public, ban or account-status details
- internal doc IDs, local paths, machine names, port maps, IPs, emails, phone numbers
- internal agent names and aliases that mean nothing outside; private repo names
- campaign targets and metrics; legal entity lines unless the owner wants them
Keep: methods, checklists, decision trees, public brand names the owner chose to show.
Then scan: `python3 scripts/private_scan.py <repo> --terms private-terms.txt` (one term per line: names, brands, project codes; keep that file outside the repo). Every hit is reviewed by hand.

## 3. Convert
Other formats (JSON skill files, playbooks, decision trees) → `skills/<name>/SKILL.md` with `name` (= folder) and a `description` that says what it does and when to use it. Scripts go inside the skill folder (`scripts/`) so they install with it. Template files that are not skills must not be named SKILL.md.

## 4. Package
- `skills.sh.json` at the root: groups of related skills (short titles, one-line descriptions), `"notGrouped": "bottom"`.
- README: what it is, install command (`npx skills add <owner>/<repo>`), group table, ground rules, license.
- LICENSE chosen by the owner (MIT is common). `.gitignore` for caches and local config.

## 5. Check
- `python3 ../skill-lint/scripts/skill_lint.py <repo>` → zero errors.
- Run every script once (`--help` at least).

## 6. Publish and verify
1. Create the repo (owner, name, public, no auto README) and push.
2. Read back the repo page: files, description text (typed text can drop characters — check it).
3. `npx skills add <owner>/<repo> --list` → the count must equal your skill count. Fewer = a skill failed to parse; the CLI prints which.
4. Install once with telemetry on (from the owner's machine is most reliable), then check `https://skills.sh/<owner>/<repo>` later; pages are cached.
5. Receipt: repo URL, skill count, scan result, install check.
