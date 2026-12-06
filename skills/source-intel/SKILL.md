---
name: source-intel
description: Universal intel engine — turn any URL or file (YouTube or other video, web page, landing page, GitHub repo, podcast, PDF, social post) into a structured intel brief, extracted prompts and methods, and generated M3ta-OS assets (skills, workflows, agents, bots, content). Use when asked to break down, extract from, learn from, or build from a source that is not only a video.
---

# Source intel engine

One pipeline, many source types. `video-teardown` is the video-specialized version of this.

## 1. Detect source type → capture adapter
| Type | Capture |
|---|---|
| YouTube / video | transcript panel or Descript transcribe; chapter frames via player seek + screenshots |
| Web / landing page | page text, headings, hero + section screenshots, pricing, CTAs, forms, nav, tech hints |
| GitHub repo | README, tree, install steps, config files, license, stars/activity |
| Podcast / audio | Descript transcribe; speaker split |
| PDF / doc | text + tables + figures |
| Social post / thread | post text, media, top replies |

## 2. Extract with lenses (pick the ones that apply)
- **Architecture** (components, data flow, diagram)
- **UI/UX** (layout, components, states, type, color, motion, microcopy)
- **Setup** (prereqs, steps, config, costs, gotchas)
- **Methods & prompts** (verbatim, then adapted)
- **Sales/GTM** (hook, offer ladder, pricing, CTA, proof, funnel)
- **Content** (hooks, formats, structure, retention tactics)
- **Risks** (claims to verify, licensing, trust signals from comments)

Write the brief to `the vault/<Area>/research/intel/YYYY-MM-DD-<slug>.md` with frontmatter `source, type, date, brands, lenses, score`. Raw capture → `raw/`.

## 3. Generate (the "forge") — only what's asked, or propose a menu
- **Skill** → fill the repo's `templates/skill-template.md` per extracted method; one skill per repeatable task.
- **Workflow** → steps + trigger + schedule (scheduled task or n8n), each step naming the skill/connector.
- **Agent** → role, scope, tools, handoffs, approval rules (agents/*.md format).
- **Bot** → channel (Slack, Telegram, voice, web widget), commands it accepts, which skills/agents it calls via a request router.
- **Content** → hand to content-cascade / tutorial-builder.
- **Build spec** → for software ideas, a staged build prompt .

## 4. Close out
Update index.md, write a receipt, and list "next 3 actions" ranked by impact ÷ effort.
