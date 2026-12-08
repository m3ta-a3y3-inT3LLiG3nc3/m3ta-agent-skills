---
name: app-teardown
description: Reverse-engineer a software product from public evidence — features, user flows, onboarding, pricing and packaging, UI patterns, tech signals, integrations and positioning — into an evidence-backed teardown and a clean-room spec of what to build differently. Use when studying a competitor, an app to "clone", or a tool before adopting it.
---

# App teardown

Copy what a product does and why, never its code, assets or text. Public evidence only (rea-intake rules).

## 1. Evidence log (`teardowns/<app>/evidence.md`)
Every fact gets: source (URL, screenshot, doc page), date, what it shows. Sources: homepage and pricing page, docs and changelog, signup and onboarding as a normal user, help center, public API docs, app store listings and reviews, job posts (tech stack), social posts and demos, G2/Capterra/Reddit reviews.

## 2. Teardown (`teardowns/<app>/teardown.md`)
- **Positioning**: who it's for, the promise, the main alternative it replaces
- **Pricing & packaging**: plans, limits, what's gated, free trial / freemium, upgrade triggers
- **Onboarding**: steps to first value, time to first value, what they ask for and when
- **Core flows**: the 3–5 jobs users do; each as numbered steps with screenshots
- **Feature map**: table of features × plan, with "evidence" links
- **UI patterns**: navigation, empty states, design tokens (design-token-extract)
- **Tech signals**: stack hints (headers, job posts, docs), integrations, API/MCP, mobile/desktop
- **What users love / hate**: top 5 each from reviews, with quotes paraphrased and linked
- **Gaps**: what's missing, slow or annoying — your opening

## 3. Clean-room spec (`teardowns/<app>/spec.md`)
Your product in your own words: the jobs, your flows, what you do better, what you deliberately leave out. No copied copy, names or layouts. Building happens only from this spec (rea-intake).

## Rules
No logins you were not given, no scraping behind paywalls, no bypassing bot checks, no decompiling. Mark guesses as guesses.
